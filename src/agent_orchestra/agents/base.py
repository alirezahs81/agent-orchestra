from abc import ABC
import logging

from agent_orchestra.llm.base import BaseLLM
from agent_orchestra.memory.base import Memory
from agent_orchestra.tools.base import ToolRegistry

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base class for all agents."""

    name: str = "base"
    system_prompt: str = "You are a helpful assistant."

    def __init__(self, llm: BaseLLM, memory: Memory, tools: ToolRegistry) -> None:
        self.llm = llm
        self.memory = memory
        self.tools = tools

    async def run(self, user_input: str) -> str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.memory.get_messages(),
            {"role": "user", "content": user_input},
        ]

        logger.debug("[%s] calling LLM", self.name)
        reply = await self.llm.chat(messages)
        self.memory.add("assistant", f"[{self.name}] {reply}")
        return reply
