import pytest

from agent_orchestra.orchestrator import Orchestrator
from agent_orchestra.llm.mock import MockLLM
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry
from agent_orchestra.agents import PlannerAgent, ResearcherAgent, CriticAgent, ExecutorAgent


@pytest.mark.asyncio
async def test_full_pipeline():
    orch = Orchestrator()
    result = await orch.run("Explain multi-agent systems briefly")

    assert "goal" in result
    assert "plan" in result
    assert "research" in result
    assert "critique" in result
    assert "final" in result
    assert len(result["final"]) > 10


@pytest.mark.asyncio
async def test_planner_agent():
    llm = MockLLM()
    memory = Memory()
    agent = PlannerAgent(llm, memory, registry)
    reply = await agent.run("Create a plan for writing a blog post")
    assert isinstance(reply, str)
    assert len(reply) > 5


@pytest.mark.asyncio
async def test_memory():
    mem = Memory()
    mem.add("user", "hello")
    mem.set("key", "value")
    assert mem.get("key") == "value"
    assert len(mem.get_messages()) == 1
