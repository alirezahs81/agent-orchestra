import pytest

from agent_orchestra.agents import (
    CriticAgent,
    ExecutorAgent,
    PlannerAgent,
    ResearcherAgent,
    SummarizerAgent,
)
from agent_orchestra.llm.mock import MockLLM
from agent_orchestra.memory import Memory
from agent_orchestra.orchestrator import Orchestrator
from agent_orchestra.tools import registry


@pytest.mark.asyncio
async def test_full_pipeline():
    orch = Orchestrator()
    result = await orch.run("Explain multi-agent systems briefly")

    assert result["goal"]
    assert result["plan"]
    assert result["research"]
    assert result["critique"]
    assert result["final"]
    assert result["summary"]
    assert len(result["final"]) > 20
    assert "evaluation" in result
    assert "score" in result["evaluation"]
    assert "method" in result["evaluation"]


@pytest.mark.asyncio
async def test_pipeline_without_evaluation():
    orch = Orchestrator()
    result = await orch.run("Explain multi-agent systems briefly", evaluate=False)
    assert "evaluation" not in result
    assert "summary" in result


@pytest.mark.asyncio
async def test_pipeline_with_llm_judge():
    orch = Orchestrator()
    result = await orch.run(
        "Explain multi-agent systems briefly",
        evaluate=True,
        use_llm_judge=True,
    )
    assert "evaluation" in result
    assert result["evaluation"]["method"] in {"hybrid", "llm_judge", "heuristic"}


@pytest.mark.asyncio
async def test_planner_agent():
    llm = MockLLM()
    memory = Memory()
    agent = PlannerAgent(llm, memory, registry)
    reply = await agent.run("Create a plan for writing a technical blog post")
    assert isinstance(reply, str)
    assert len(reply) > 10


@pytest.mark.asyncio
async def test_researcher_agent():
    llm = MockLLM()
    memory = Memory()
    agent = ResearcherAgent(llm, memory, registry)
    reply = await agent.run("Research the benefits of multi-agent systems")
    assert isinstance(reply, str)
    assert len(reply) > 10


@pytest.mark.asyncio
async def test_summarizer_agent():
    llm = MockLLM()
    memory = Memory()
    agent = SummarizerAgent(llm, memory, registry)
    reply = await agent.run("Summarize: multi-agent systems improve modularity but add latency.")
    assert isinstance(reply, str)
    assert len(reply) > 10


@pytest.mark.asyncio
async def test_critic_and_executor():
    llm = MockLLM()
    memory = Memory()

    critic = CriticAgent(llm, memory, registry)
    critique = await critic.run("Review this plan: 1. Research 2. Write")
    assert len(critique) > 5

    executor = ExecutorAgent(llm, memory, registry)
    final = await executor.run("Produce the final answer")
    assert len(final) > 5


@pytest.mark.asyncio
async def test_memory():
    mem = Memory()
    mem.add("user", "hello")
    mem.set("key", "value")
    assert mem.get("key") == "value"
    assert len(mem.get_messages()) == 1
    assert mem.get("missing", "default") == "default"
