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
        description="Whether to attach evaluation to the response",
    )
    use_llm_judge: bool = Field(
        default=False,
        description="Use LLM-as-judge evaluation (hybrid with heuristic). Requires a real LLM for best results.",
    )


class EvaluationOut(BaseModel):
    score: float
    notes: list[str]
    method: str = "heuristic"


class RunResponse(BaseModel):
    goal: str
    plan: str
    research: str
    critique: str
    final: str
    summary: str | None = None
    evaluation: EvaluationOut | None = None


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str = "0.1.0"
