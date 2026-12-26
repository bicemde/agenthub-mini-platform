from fastapi import FastAPI, HTTPException
from app.schemas.research import ResearchRequest, ResearchResponse
from app.services.llm_service import generate_response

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
def create_research(request: ResearchRequest):

    if request.topic.strip().lower() == "error":
        raise HTTPException(
            status_code=400,
            detail="Invalid research topic"
        )

    prompt = (
        f"Explain the following research topic clearly: {request.topic}"
    )

    try:
        answer = generate_response(prompt)
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The AI service could not process the request."
        )

    return ResearchResponse(
        topic=request.topic,
        answer=answer
    )