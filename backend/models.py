from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float, Text, DateTime
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    department = Column(String, index=True)
    role = Column(String)
    skills = Column(String) # Comma separated
    avg_resolution_time = Column(Float, default=0.0) # In hours
    current_load = Column(Integer, default=0)
    availability = Column(String, default="Available") # Available, Busy, On Leave

    assigned_tickets = relationship("Ticket", back_populates="assignee")


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    
    # User Input
    title = Column(String, index=True)
    description = Column(Text)
    user_email = Column(String)

    # AI Analysis
    category = Column(String)
    summary = Column(Text)
    severity = Column(String)
    sentiment = Column(String)
    confidence_score = Column(Float)
    resolution_path = Column(String) # Auto-resolve OR Assign to department
    estimated_resolution_time = Column(String)
    suggested_department = Column(String)
    
    # State
    status = Column(String, default="New") # New, Assigned, In Progress, Pending Info, Resolved, Closed
    assignee_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    
    # Auto-Resolution Feedback
    auto_resolved = Column(Boolean, default=False)
    auto_response_text = Column(Text, nullable=True)
    feedback_helpful = Column(Boolean, nullable=True) # True (Yes), False (No), None (no feedback yet)

    assignee = relationship("Employee", back_populates="assigned_tickets")
    history = relationship("TicketHistory", back_populates="ticket", cascade="all, delete-orphan")


class TicketHistory(Base):
    __tablename__ = "ticket_history"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, ForeignKey("tickets.id"))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    action = Column(String) # e.g., "Created", "Status Changed", "Note Added", "Auto-Responded"
    details = Column(Text)
    
    ticket = relationship("Ticket", back_populates="history")
