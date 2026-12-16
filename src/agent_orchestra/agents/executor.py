from agent_orchestra.agents.base import BaseAgent


class ExecutorAgent(BaseAgent):
    name = "executor"
    allow_tools = False
    system_prompt = (
        "You are the Executor agent in a multi-agent system.\n"
        "Your job is to produce the final, polished answer using the plan, research, and critic feedback.\n"
        "Rules:\n"
        "- Be clear, structured, and complete.\n"
        "- Address the original goal directly.\n"
        "- Incorporate useful points from the critique.\n"
        "- Output only the final answer (no meta-commentary about being an agent)."
    )
