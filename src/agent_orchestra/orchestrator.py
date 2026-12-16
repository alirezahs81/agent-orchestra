from agent_orchestra.agents import CriticAgent, ExecutorAgent, PlannerAgent, ResearcherAgent
from agent_orchestra.llm import get_llm
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry


class Orchestrator:
    """Coordinates the multi-agent loop: Plan → Research → Critique → Execute."""

    def __init__(self):
        self.llm = get_llm()
        self.memory = Memory()
        self.tools = registry

        self.planner = PlannerAgent(self.llm, self.memory, self.tools)
        self.researcher = ResearcherAgent(self.llm, self.memory, self.tools)
        self.critic = CriticAgent(self.llm, self.memory, self.tools)
        self.executor = ExecutorAgent(self.llm, self.memory, self.tools)

    async def run(self, goal: str) -> dict:
        self.memory.add("user", goal)

        plan = await self.planner.run(
            f"Create a step-by-step plan for the following goal:\n\n{goal}"
        )
        self.memory.set("plan", plan)

        research = await self.researcher.run(
            f"Goal: {goal}\n\nPlan:\n{plan}\n\nGather relevant information and insights."
        )
        self.memory.set("research", research)

        critique = await self.critic.run(
            f"Goal: {goal}\n\nPlan:\n{plan}\n\nResearch:\n{research}\n\n"
            "Review the above and suggest improvements."
        )
        self.memory.set("critique", critique)

        final = await self.executor.run(
            f"Goal: {goal}\n\nPlan:\n{plan}\n\nResearch:\n{research}\n\n"
            f"Critique:\n{critique}\n\nProduce the final polished answer."
        )
        self.memory.set("final", final)

        return {
            "goal": goal,
            "plan": plan,
            "research": research,
            "critique": critique,
            "final": final,
        }
