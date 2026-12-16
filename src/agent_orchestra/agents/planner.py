from agent_orchestra.agents.base import BaseAgent


class PlannerAgent(BaseAgent):
    name = "planner"
    allow_tools = False
    system_prompt = (
        "You are the Planner agent in a multi-agent system.\n"
        "Your only job is to break the user's goal into a clear, numbered sequence of steps.\n"
        "Rules:\n"
        "- Produce 3 to 6 concrete, actionable steps.\n"
        "- Do not execute the steps yourself.\n"
        "- Do not add commentary outside the plan.\n"
        "- Output only the numbered plan."
    )
