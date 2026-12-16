from fastapi import FastAPI
from pydantic import BaseModel, Field

from agent_orchestra.orchestrator import Orchestrator

app = FastAPI(
    title="Agent Orchestra",
    description="Multi-agent LLM orchestration API",
    version="0.1.0",
)


class RunRequest(BaseModel):
    goal: str = Field(..., min_length=3, examples=["Explain the benefits of multi-agent systems"])


class RunResponse(BaseModel):
    goal: str
    plan: str
    research: str
    critique: str
    final: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/run", response_model=RunResponse)
async def run_agents(req: RunRequest):
    orch = Orchestrator()
    result = await orch.run(req.goal)
    return result
