from agent_orchestra.agents.base import BaseAgent


class ExecutorAgent(BaseAgent):
    name = "executor"
    system_prompt = """You are the Executor agent.
Your job is to produce the final, polished answer based on the plan, research, and critic feedback.
Be clear, structured, and complete. Output only the final answer."""
