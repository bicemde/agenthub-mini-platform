from fastapi import FastAPI, HTTPException
from app.schemas.research import ResearchRequest, ResearchResponse

app = FastAPI(
    title="AgentHub Mini Platform",
    description="A modular AI agent platform built with FastAPI",
    version="0.1.0"
)

@app.get("/")

def root():
    return {
        "message": "Welcome to Agenthub",
        "status": "running"
    }



@app.post("/research", response_model=ResearchResponse)
def create_research_request(request:ResearchRequest):
    if request.topic.lower() == "error":
        raise HTTPException(
            status_code=400,
            detail="Invalid research topic"
        )
    return {
        "message": "Research request received.",
        "topic": request.topic
    }