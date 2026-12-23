from fastapi import FastAPI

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