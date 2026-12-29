from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    topic: str = Field(
        min_length=3,
        max_length=200,
        description="A business or technology research query"
    )


class ResearchResponse(BaseModel):
    topic: str
    answer: str
