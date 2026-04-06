from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from datetime import datetime

# --- Employee Schemas ---
class EmployeeBase(BaseModel):
    name: str
    email: str
    department: str
    role: str
    skills: str
    availability: Optional[str] = "Available"

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    avg_resolution_time: float
    current_load: int
    model_config = ConfigDict(from_attributes=True)

# --- AI Analysis Schemas ---
class AIAnalysisOutput(BaseModel):
    ticket_category: str = Field(description="Billing, Bug, Access, HR, Server, DB, Feature, Other")
    ai_summary: str = Field(description="2 3 sentences summary of the issue")
    severity: str = Field(description="Critical, High, Medium, Low")
    recommended_resolution_path: str = Field(description="'Auto-resolve' OR 'Assign to department'")
    sentiment: str = Field(description="Frustrated, Neutral, Polite")
    suggested_department: Optional[str] = Field(None, description="E.g., Engineering, HR, IT, Legal")
    confidence_score: float = Field(description="Confidence percentage, e.g. 92.0")
    estimated_resolution_time: str = Field(description="E.g., '2 hours', '1 day'")
    auto_response_text: Optional[str] = Field(None, description="If auto-resolve, the helpful response text to send back to the user")

# --- Ticket Schemas ---
class TicketSubmit(BaseModel):
    title: str
    description: str
    user_email: str

class TicketHistory(BaseModel):
    id: int
    timestamp: datetime
    action: str
    details: str
    model_config = ConfigDict(from_attributes=True)

class Ticket(BaseModel):
    id: int
    created_at: datetime
    title: str
    description: str
    user_email: str
    category: Optional[str] = None
    summary: Optional[str] = None
    severity: Optional[str] = None
    sentiment: Optional[str] = None
    resolution_path: Optional[str] = None
    suggested_department: Optional[str] = None
    status: str
    assignee_id: Optional[int] = None
    assignee: Optional[Employee] = None
    auto_resolved: bool
    auto_response_text: Optional[str] = None
    history: List[TicketHistory] = []
    
    model_config = ConfigDict(from_attributes=True)

class TicketStatusUpdate(BaseModel):
    status: str
    note: Optional[str] = None

class TicketFeedback(BaseModel):
    helpful: bool
