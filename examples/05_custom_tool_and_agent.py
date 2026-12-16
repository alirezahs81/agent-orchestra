"""Example 5: Register a custom tool and a custom agent."""

from __future__ import annotations

import asyncio

from agent_orchestra.agents.base import BaseAgent
from agent_orchestra.llm import MockLLM
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry, tool


@tool(
    name="reverse_text",
    description="Reverse the given text string.",
)
def reverse_text(text: str) -> str:
    return text[::-1]


registry.register(reverse_text)


class KeywordAgent(BaseAgent):
    name = "keyword_agent"
    allow_tools = True
    system_prompt = (
        "You extract keywords from user text. "
        "You may call tools. Prefer extract_keywords or reverse_text when useful. "
        "End with a short bullet list of keywords."
    )


async def main() -> None:
    llm = MockLLM()
    memory = Memory()
    agent = KeywordAgent(llm, memory, registry)

    print("Registered tools:")
    print(registry.run("list_tools"))

    print("\nDirect custom tool:")
    print(registry.run("reverse_text", text="Agent Orchestra"))

    print("\nAgent run:")
    reply = await agent.run(
        "Extract keywords from: Multi-agent orchestration with memory and tool use"
    )
    print(reply)


if __name__ == "__main__":
    asyncio.run(main())
