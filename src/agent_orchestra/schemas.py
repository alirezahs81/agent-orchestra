from pydantic import BaseModel, Field


class RunRequest(BaseModel):
    goal: str = Field(
        ...,
        min_length=3,
        max_length=4000,
        examples=["Explain the benefits and trade-offs of multi-agent LLM systems"],
    )
    evaluate: bool = Field(
        default=True,
        description="Whether to attach a lightweight heuristic evaluation to the response",
    )


class EvaluationOut(BaseModel):
    score: float
    notes: list[str]


class RunResponse(BaseModel):
    goal: str
    plan: str
    research: str
    critique: str
    final: str
    evaluation: EvaluationOut | None = None


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str = "0.1.0"
