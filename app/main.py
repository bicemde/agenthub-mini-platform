
from fastapi import FastAPI, HTTPException

from app.schemas.research import ResearchRequest, ResearchResponse
from app.services.llm_service import generate_response


app = FastAPI(
    title="AI Research Assistant",
    description="An AI-powered research assistant for business and technology insights.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to AI Research Assistant",
        "status": "running"
    }


@app.post("/research", response_model=ResearchResponse)
def create_research(request: ResearchRequest):

    if request.topic.strip().lower() == "error":
        raise HTTPException(
            status_code=400,
            detail="Invalid research topic"
        )

    prompt = f"""
    You are an AI research assistant.

    Analyze the following business or technology topic:
    {request.topic}

    Provide a clear, structured and evidence-aware response.
    Distinguish established facts from assumptions.
    If information is uncertain or unavailable, state this clearly.
    """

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
