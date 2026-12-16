from pydantic import BaseModel, Field


class RunRequest(BaseModel):
    goal: str = Field(
        ...,
        min_length=3,
        max_length=4000,
        examples=["Explain the benefits and trade-offs of multi-agent LLM systems"],
    )


class RunResponse(BaseModel):
    goal: str
    plan: str
    research: str
    critique: str
    final: str


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str = "0.1.0"
