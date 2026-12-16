from fastapi import FastAPI

from agent_orchestra.orchestrator import Orchestrator
from agent_orchestra.schemas import HealthResponse, RunRequest, RunResponse

app = FastAPI(
    title="Agent Orchestra",
    description=(
        "Multi-agent LLM orchestration API. "
        "Runs Planner → Researcher → Critic → Executor → Summarizer on a user goal."
    ),
    version="0.1.0",
)


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse()


@app.post("/run", response_model=RunResponse)
async def run_agents(req: RunRequest) -> RunResponse:
    """Execute the full multi-agent pipeline on the given goal."""
    orch = Orchestrator()
    result = await orch.run(
        req.goal,
        evaluate=req.evaluate,
        use_llm_judge=req.use_llm_judge,
    )
    return RunResponse(**result)
