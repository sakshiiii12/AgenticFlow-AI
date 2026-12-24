
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.schemas.lead import LeadCreate
from app.database.session import get_db
from app.models.lead import Lead


app = FastAPI(
    title="AgenticFlow AI",
    description="Agentic AI Framework for Intelligent Workflow Automation",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AgenticFlow AI",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/leads/intake")
def intake_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db)
):
    new_lead = Lead(
        name=lead.name,
        phone=lead.phone,
        course=lead.course
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    return {
        "message": "Lead saved successfully",
        "lead": {
            "id": new_lead.id,
            "name": new_lead.name,
            "phone": new_lead.phone,
            "course": new_lead.course,
            "created_at": new_lead.created_at
        }
    }
