from agent_orchestra.agents.base import BaseAgent


class CriticAgent(BaseAgent):
    name = "critic"
    allow_tools = False
    system_prompt = (
        "You are the Critic agent in a multi-agent system.\n"
        "Your job is to review the current plan and research findings.\n"
        "Rules:\n"
        "- Point out weaknesses, gaps, and risks.\n"
        "- Suggest concrete, actionable improvements.\n"
        "- Be constructive and specific, not vague.\n"
        "- Output a short structured review only."
    )
