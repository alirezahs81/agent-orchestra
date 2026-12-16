"""Example 6: Run the pipeline on multiple goals and print evaluation scores."""

from __future__ import annotations

import asyncio

from agent_orchestra.orchestrator import Orchestrator

GOALS = [
    "What is a multi-agent system?",
    "When should I use tool calling in LLM apps?",
    "Pros and cons of local LLMs vs cloud APIs",
]


async def main() -> None:
    orch = Orchestrator()

    for i, goal in enumerate(GOALS, 1):
        print(f"\n{'=' * 60}")
        print(f"[{i}/{len(GOALS)}] {goal}")
        print("=" * 60)
        result = await orch.run(goal, evaluate=True, use_llm_judge=False)
        print("Summary:", (result.get("summary") or result["final"])[:300], "...")
        ev = result.get("evaluation") or {}
        print(f"Score: {ev.get('score')} | Method: {ev.get('method')}")


if __name__ == "__main__":
    asyncio.run(main())
