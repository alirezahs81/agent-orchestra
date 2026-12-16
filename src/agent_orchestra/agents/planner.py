from agent_orchestra.agents.base import BaseAgent


class PlannerAgent(BaseAgent):
    name = "planner"
    system_prompt = """You are the Planner agent.
Your job is to break the user's goal into a clear, numbered sequence of steps.
Keep the plan concise (3-6 steps). Do not execute the steps yourself.
Output only the plan."""
