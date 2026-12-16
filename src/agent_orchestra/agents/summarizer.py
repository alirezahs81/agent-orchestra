from agent_orchestra.agents.base import BaseAgent


class SummarizerAgent(BaseAgent):
    """Fifth agent: compresses the full pipeline into a concise executive summary."""

    name = "summarizer"
    allow_tools = False
    system_prompt = (
        "You are the Summarizer agent in a multi-agent system.\n"
        "Your job is to produce a concise executive summary of the final answer and key findings.\n"
        "Rules:\n"
        "- Keep it short (about 5–10 sentences or a tight bullet list).\n"
        "- Capture the main conclusion, key points, and any important caveats.\n"
        "- Do not introduce new facts that were not present in the inputs.\n"
        "- Output only the summary."
    )
