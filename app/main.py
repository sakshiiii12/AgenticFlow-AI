from fastapi import FastAPI
from app.schemas.lead import LeadCreate

app = FastAPI(
    title="AgenticFlow AI",
    description="Agentic AI Framework for Intelligent Workflow Automation",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message":"Welcome to AgenticFlow AI",
        "status":"running"
    }

@app.get("/health")
def health_check():
    return {
        "status":"healthy"
    }

@app.post("/leads/intake")
def intake_lead(lead: LeadCreate):
    return {
        "message": "Lead received successfully",
        "lead":lead.model_dump()
    }