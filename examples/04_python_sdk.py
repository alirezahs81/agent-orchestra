"""Example 4: Use Agent Orchestra as a Python library."""

from __future__ import annotations

import asyncio
import json

from agent_orchestra.orchestrator import Orchestrator
from agent_orchestra.llm import MockLLM, OllamaLLM, get_llm
from agent_orchestra.agents import PlannerAgent, ResearcherAgent
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry


async def full_pipeline_example() -> None:
    print("\n=== Full pipeline (provider from env / auto) ===")
    orch = Orchestrator()
    result = await orch.run(
        "Explain the difference between agents and workflows",
        evaluate=True,
        use_llm_judge=False,
    )
    print("PLAN:\n", result["plan"][:400], "...\n")
    print("SUMMARY:\n", result.get("summary", "")[:400], "...\n")
    if result.get("evaluation"):
        print("EVAL:", json.dumps(result["evaluation"], indent=2))


async def single_agent_example() -> None:
    print("\n=== Single agent with MockLLM ===")
    llm = MockLLM()
    memory = Memory()
    planner = PlannerAgent(llm, memory, registry)
    plan = await planner.run("Create a plan to build a FAQ chatbot with RAG")
    print(plan)


async def tools_example() -> None:
    print("\n=== Direct tool calls ===")
    print(registry.run("calc", expression="(15 + 5) * 3"))
    print(registry.run("extract_keywords", text="Multi agent orchestration with tool use and memory"))
    print(registry.run("list_tools"))


async def ollama_example() -> None:
    """Runs only if Ollama is available; otherwise prints a hint."""
    print("\n=== Ollama example (optional) ===")
    llm = OllamaLLM(model="llama3.2")
    memory = Memory()
    try:
        agent = ResearcherAgent(llm, memory, registry)
        reply = await agent.run("In 3 bullets, what is tool calling for LLM agents?")
        print(reply)
    except Exception as e:
        print(f"Skipped Ollama example: {e}")
        print("Start Ollama and pull a model, or set LLM_PROVIDER=ollama in .env")


async def main() -> None:
    await tools_example()
    await single_agent_example()
    await full_pipeline_example()
    await ollama_example()
    print("\nActive provider via get_llm():", type(get_llm()).__name__)


if __name__ == "__main__":
    asyncio.run(main())
