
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
    # Step 1: Check for an existing phone number
    existing_lead = db.query(Lead).filter(
        Lead.phone == lead.phone
    ).first()

    # Step 2: Stop if duplicate is found
    if existing_lead:
        return {
            "message": "Duplicate lead detected",
            "existing_lead_id": existing_lead.id
        }

    # Step 3: Create a new lead
    new_lead = Lead(
        name=lead.name,
        phone=lead.phone,
        course=lead.course
    )

    # Step 4: Save lead in database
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


@app.get("/leads")
def get_leads(db: Session = Depends(get_db)):

    leads = db.query(Lead).order_by(Lead.id).all()

    return {
        "total_leads": len(leads),
        "leads": [
            {
                "id": lead.id,
                "name": lead.name,
                "phone": lead.phone,
                "course": lead.course,
                "created_at": lead.created_at
            }
            for lead in leads
        ]
    }

@app.get("/leads/{lead_id}")
def get_lead_by_id(
    lead_id: int,
    db: Session = Depends(get_db)
):
    lead = db.query(Lead).filter(
        Lead.id == lead_id
    ).first()

    if not lead:
        return {
            "message": "Lead not found"
        }

    return {
        "id": lead.id,
        "name": lead.name,
        "phone": lead.phone,
        "course": lead.course,
        "created_at": lead.created_at
    }