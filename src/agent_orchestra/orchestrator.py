import logging

from agent_orchestra.agents import (
    CriticAgent,
    ExecutorAgent,
    PlannerAgent,
    ResearcherAgent,
    SummarizerAgent,
)
from agent_orchestra.evaluation import evaluate_pipeline_result
from agent_orchestra.llm import get_llm
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry

logger = logging.getLogger(__name__)


class Orchestrator:
    """Coordinates the multi-agent pipeline:

    Plan → Research → Critique → Execute → Summarize → Evaluate
    """

    def __init__(self) -> None:
        self.llm = get_llm()
        self.memory = Memory()
        self.tools = registry

        self.planner = PlannerAgent(self.llm, self.memory, self.tools)
        self.researcher = ResearcherAgent(self.llm, self.memory, self.tools)
        self.critic = CriticAgent(self.llm, self.memory, self.tools)
        self.executor = ExecutorAgent(self.llm, self.memory, self.tools)
        self.summarizer = SummarizerAgent(self.llm, self.memory, self.tools)

    async def run(
        self,
        goal: str,
        evaluate: bool = True,
        use_llm_judge: bool = False,
    ) -> dict:
        logger.info("Starting orchestration for goal: %s", goal[:80])

        self.memory.add("user", goal)

        plan = await self.planner.run(
            f"Create a clear, numbered step-by-step plan for the following goal.\n"
            f"Keep it between 3 and 6 concrete steps.\n\nGoal:\n{goal}"
        )
        self.memory.set("plan", plan)
        logger.debug("Plan produced")

        research = await self.researcher.run(
            f"Goal:\n{goal}\n\nPlan:\n{plan}\n\n"
            f"Gather relevant information, facts, and insights that will help achieve the goal. "
            f"Be structured and factual. You may use tools (especially web_search) if helpful."
        )
        self.memory.set("research", research)
        logger.debug("Research produced")

        critique = await self.critic.run(
            f"Goal:\n{goal}\n\nPlan:\n{plan}\n\nResearch:\n{research}\n\n"
            f"Review the plan and research. Point out weaknesses, missing pieces, "
            f"and concrete improvements. Be constructive."
        )
        self.memory.set("critique", critique)
        logger.debug("Critique produced")

        final = await self.executor.run(
            f"Goal:\n{goal}\n\nPlan:\n{plan}\n\nResearch:\n{research}\n\n"
            f"Critique:\n{critique}\n\n"
            f"Using all of the above, produce the final polished, complete answer."
        )
        self.memory.set("final", final)
        logger.debug("Final answer produced")

        summary = await self.summarizer.run(
            f"Goal:\n{goal}\n\nFinal answer:\n{final}\n\n"
            f"Also consider these research notes:\n{research}\n\n"
            f"Produce a concise executive summary."
        )
        self.memory.set("summary", summary)
        logger.info("Orchestration finished")

        result: dict = {
            "goal": goal,
            "plan": plan,
            "research": research,
            "critique": critique,
            "final": final,
            "summary": summary,
        }

        if evaluate:
            eval_result = await evaluate_pipeline_result(
                result,
                llm=self.llm,
                use_llm_judge=use_llm_judge,
            )
            result["evaluation"] = {
                "score": eval_result.score,
                "notes": eval_result.notes,
                "method": eval_result.method,
            }
            logger.info("Evaluation score: %s (%s)", eval_result.score, eval_result.method)

        return result
