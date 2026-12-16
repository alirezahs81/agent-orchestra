from agent_orchestra.agents.base import BaseAgent


class CriticAgent(BaseAgent):
    name = "critic"
    system_prompt = """You are the Critic agent.
Your job is to review the current plan and research findings.
Point out weaknesses, missing information, and concrete improvements.
Be constructive and specific. Output a short review."""
