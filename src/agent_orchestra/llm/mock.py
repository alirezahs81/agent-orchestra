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
        user_l = last_user.lower()

        # LLM-as-judge path
        if "evaluation judge" in system_l or "score the pipeline" in user_l or '"score"' in user_l:
            return '{"score": 0.88, "notes": ["Plan is structured", "Final answer is relevant", "Summary is concise"]}'

        if "planner" in system_l:
            return (
                "1. Clarify the goal, constraints, and success criteria\n"
                "2. Gather relevant background information and context\n"
                "3. Analyze key trade-offs and options\n"
                "4. Synthesize findings into a clear structured answer\n"
                "5. Review for completeness and accuracy"
            )

        if "researcher" in system_l:
            # Occasionally demonstrate a tool call on first turn
            if "tool result" not in user_l and "web_search" in system_l:
                # Keep deterministic: only emit tool call if the user text asks for research
                if "gather" in user_l or "research" in user_l:
                    return "TOOL: web_search | query=multi-agent LLM systems advantages trade-offs"
            return (
                "Research summary related to the goal:\n\n"
                "- Multi-agent systems improve specialization, modularity, and reliability.\n"
                "- Main trade-offs: higher latency, coordination overhead, and increased cost.\n"
                "- Best suited for tasks that can be cleanly decomposed into roles.\n"
                "- Shared memory and tool use are critical for effective collaboration.\n"
                "- Evaluation and guardrails help keep agent behavior predictable."
            )

        if "critic" in system_l:
            return (
                "Review notes:\n\n"
                "- The plan is clear and sequential.\n"
                "- Add explicit success criteria for the final answer.\n"
                "- Consider edge cases, failure modes, and cost/latency constraints.\n"
                "- Ensure the final answer is actionable and well-structured."
            )

        if "summarizer" in system_l:
            return (
                "Executive summary:\n\n"
                "Multi-agent LLM systems improve quality through specialization and modular design, "
                "at the cost of higher latency and coordination complexity. They work best when tasks "
                "are decomposable, tools and memory are shared, and lightweight evaluation is applied "
                "to intermediate outputs."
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
