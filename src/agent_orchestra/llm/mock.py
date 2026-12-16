from agent_orchestra.llm.base import BaseLLM


class MockLLM(BaseLLM):
    """Deterministic mock LLM for local testing and demos."""

    async def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.3,
        max_tokens: int = 1024,
    ) -> str:
        last_user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
        system = next((m["content"] for m in messages if m["role"] == "system"), "")

        if "planner" in system.lower() or "plan" in system.lower():
            return (
                "1. Clarify the goal and constraints\n"
                "2. Gather relevant information\n"
                "3. Analyze findings\n"
                "4. Produce a structured final answer"
            )

        if "researcher" in system.lower() or "research" in system.lower():
            return (
                f"Research summary for: {last_user[:120]}...\n\n"
                "- Multi-agent systems improve specialization and reliability.\n"
                "- Main trade-offs: higher latency, coordination complexity, and cost.\n"
                "- Best used when tasks can be cleanly decomposed."
            )

        if "critic" in system.lower() or "review" in system.lower():
            return (
                "Review notes:\n"
                "- The plan is clear and sequential.\n"
                "- Add explicit success criteria for the final answer.\n"
                "- Consider edge cases and failure modes."
            )

        # Default / Executor
        return (
            f"Final answer based on the goal:\n\n"
            f"{last_user}\n\n"
            "Multi-agent architectures shine when roles are well-defined. "
            "They trade some latency and cost for better quality and modularity."
        )
