from agent_orchestra.llm.base import BaseLLM


class MockLLM(BaseLLM):
    """Deterministic mock LLM for local testing and demos (no API key required)."""

    async def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.3,
        max_tokens: int = 1024,
    ) -> str:
        last_user = next(
            (m["content"] for m in reversed(messages) if m["role"] == "user"),
            "",
        )
        system = next((m["content"] for m in messages if m["role"] == "system"), "")
        system_l = system.lower()

        if "planner" in system_l:
            return (
                "1. Clarify the goal, constraints, and success criteria\n"
                "2. Gather relevant background information and context\n"
                "3. Analyze key trade-offs and options\n"
                "4. Synthesize findings into a clear structured answer\n"
                "5. Review for completeness and accuracy"
            )

        if "researcher" in system_l:
            return (
                f"Research summary related to the goal:\n\n"
                f"- Multi-agent systems improve specialization, modularity, and reliability.\n"
                f"- Main trade-offs: higher latency, coordination overhead, and increased cost.\n"
                f"- Best suited for tasks that can be cleanly decomposed into roles.\n"
                f"- Shared memory and tool use are critical for effective collaboration.\n"
                f"- Evaluation and guardrails help keep agent behavior predictable."
            )

        if "critic" in system_l:
            return (
                "Review notes:\n\n"
                "- The plan is clear and sequential.\n"
                "- Add explicit success criteria for the final answer.\n"
                "- Consider edge cases, failure modes, and cost/latency constraints.\n"
                "- Ensure the final answer is actionable and well-structured."
            )

        # Executor / default
        return (
            "Final answer:\n\n"
            "Multi-agent LLM architectures shine when roles are well-defined and tasks "
            "can be decomposed. They trade some latency and cost for better quality, "
            "modularity, and the ability to apply specialized reasoning at each stage. "
            "Success depends on clear interfaces, shared memory, reliable tools, and "
            "lightweight evaluation of intermediate outputs."
        )
