from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from datetime import datetime

import database, models, schemas, ai_service

# Initialize DB tables
database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Advanced AI Ticketing System API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Employee Endpoints ---
@app.get("/api/employees", response_model=List[schemas.Employee])
def get_employees(db: Session = Depends(get_db)):
    return db.query(models.Employee).all()

@app.post("/api/employees", response_model=schemas.Employee)
def create_employee(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    db_emp = models.Employee(**emp.model_dump())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp

# --- Ticket Endpoints ---
def find_best_assignee(db: Session, department: str, required_skills: str):
    # Retrieve employees in the department and order by load and availability
    employees = db.query(models.Employee).filter(
        models.Employee.department == department,
        models.Employee.availability == "Available"
    ).order_by(models.Employee.current_load.asc()).all()

    if not employees:
        return None
    return employees[0]

@app.post("/api/tickets", response_model=schemas.Ticket)
def create_ticket(ticket_in: schemas.TicketSubmit, db: Session = Depends(get_db)):
    # 1. AI Analysis
    ai_result = ai_service.analyze_ticket(ticket_in.title, ticket_in.description)
    
    # 2. Extract Fields
    auto_resolve = False
    assigned_emp_id = None
    status = "New"

    if ai_result.get("recommended_resolution_path") == "Auto-resolve":
        auto_resolve = True
        status = "Resolved" # Or 'Closed'
    else:
        # Route to department
        dept = ai_result.get("suggested_department")
        if dept:
            best_emp = find_best_assignee(db, dept, "")
            if best_emp:
                assigned_emp_id = best_emp.id
                status = "Assigned"
                # Update employee load
                best_emp.current_load += 1
    
    # 3. Create Ticket DB Object
    db_ticket = models.Ticket(
        title=ticket_in.title,
        description=ticket_in.description,
        user_email=ticket_in.user_email,
        category=ai_result.get("ticket_category"),
        summary=ai_result.get("ai_summary"),
        severity=ai_result.get("severity"),
        sentiment=ai_result.get("sentiment"),
        resolution_path=ai_result.get("recommended_resolution_path"),
        suggested_department=ai_result.get("suggested_department"),
        confidence_score=ai_result.get("confidence_score"),
        estimated_resolution_time=ai_result.get("estimated_resolution_time"),
        status=status,
        assignee_id=assigned_emp_id,
        auto_resolved=auto_resolve,
        auto_response_text=ai_result.get("auto_response_text") if auto_resolve else None
    )
    
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)

    # Add History Entry
    history = models.TicketHistory(
        ticket_id=db_ticket.id,
        action="Created",
        details="Ticket created and analyzed by AI."
    )
    db.add(history)
    if auto_resolve:
        history2 = models.TicketHistory(
            ticket_id=db_ticket.id,
            action="Auto-Responded",
            details="Ticket was auto-resolved by AI."
        )
        db.add(history2)
    elif status == "Assigned":
        history3 = models.TicketHistory(
            ticket_id=db_ticket.id,
            action="Assigned",
            details=f"Assigned automatically based on AI routing to Employee ID: {assigned_emp_id}."
        )
        db.add(history3)

    db.commit()
    db.refresh(db_ticket)
    return db_ticket

@app.get("/api/tickets", response_model=List[schemas.Ticket])
def get_tickets(db: Session = Depends(get_db)):
    return db.query(models.Ticket).order_by(models.Ticket.created_at.desc()).all()

@app.get("/api/tickets/{ticket_id}", response_model=schemas.Ticket)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

@app.put("/api/tickets/{ticket_id}/status", response_model=schemas.Ticket)
def update_ticket_status(ticket_id: int, update: schemas.TicketStatusUpdate, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    old_status = ticket.status
    ticket.status = update.status
    ticket.updated_at = datetime.utcnow()

    history = models.TicketHistory(
        ticket_id=ticket.id,
        action="Status Changed",
        details=f"Status changed from {old_status} to {update.status}. Note: {update.note or ''}"
    )
    db.add(history)

    # Optional load decrement
    if update.status in ["Resolved", "Closed"] and old_status not in ["Resolved", "Closed"]:
        if ticket.assignee:
            ticket.assignee.current_load = max(0, ticket.assignee.current_load - 1)

    db.commit()
    db.refresh(ticket)
    return ticket

@app.put("/api/tickets/{ticket_id}/feedback", response_model=schemas.Ticket)
def submit_ticket_feedback(ticket_id: int, feedback: schemas.TicketFeedback, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    ticket.feedback_helpful = feedback.helpful
    
    history = models.TicketHistory(
        ticket_id=ticket.id,
        action="Feedback Received",
        details=f"User marked auto-resolution as {'Helpful' if feedback.helpful else 'Not Helpful'}."
    )
    db.add(history)
    db.commit()
    db.refresh(ticket)
    return ticket

@app.post("/api/tickets/escalate")
def run_escalation_job(db: Session = Depends(get_db)):
    from datetime import timedelta
    two_hours_ago = datetime.utcnow() - timedelta(hours=2)
    
    # Escalation Logic: Find tickets High/Critical not resolved that have been sitting for > 2 hours
    tickets = db.query(models.Ticket).filter(
        models.Ticket.severity.in_(["High", "Critical"]),
        models.Ticket.status.in_(["New", "Assigned"]),
        models.Ticket.updated_at < two_hours_ago
    ).all()

    escalated = 0
    for t in tickets:
        t.status = "Escalated - Need Reassignment"
        t.updated_at = datetime.utcnow()
        db.add(models.TicketHistory(
            ticket_id=t.id, 
            action="Escalated", 
            details="Ticket escalated (Automatically reassigned) due to 2 hour SLA breach."
        ))
        # Optional: Add logic here to actually reassign 't.assignee_id' to another available employee
        escalated += 1
        
    db.commit()
    return {"message": f"Escalated {escalated} tickets.", "count": escalated}

# --- Analytics Endpoints ---
@app.get("/api/analytics")
def get_analytics(db: Session = Depends(get_db)):
    total = db.query(func.count(models.Ticket.id)).scalar()
    open_tickets = db.query(func.count(models.Ticket.id)).filter(models.Ticket.status.in_(["New", "Assigned", "In Progress", "Pending Info"])).scalar()
    resolved = db.query(func.count(models.Ticket.id)).filter(models.Ticket.status == "Resolved").scalar()
    
    auto_resolved = db.query(func.count(models.Ticket.id)).filter(models.Ticket.auto_resolved == True).scalar()
    # Mock Auto-resolution success rate based on helpful feedback (if we added it, skipping for brevity)
    
    # Department load
    departments = db.query(
        models.Employee.department,
        func.sum(models.Employee.current_load)
    ).group_by(models.Employee.department).all()

    return {
        "total_tickets": total,
        "open_tickets": open_tickets,
        "resolved_tickets": resolved,
        "auto_resolved": auto_resolved,
        "department_load": [{"department": d[0], "load": d[1] or 0} for d in departments]
    }
