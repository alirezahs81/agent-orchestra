from abc import ABC
import logging
import re

from agent_orchestra.llm.base import BaseLLM
from agent_orchestra.memory.base import Memory
from agent_orchestra.tools.base import ToolRegistry

logger = logging.getLogger(__name__)

# Pattern the LLM can use to request a tool:
# TOOL: tool_name | arg1=value1 | arg2=value2
TOOL_CALL_RE = re.compile(
    r"TOOL:\s*([a-zA-Z0-9_]+)\s*(?:\|\s*(.+))?$",
    re.IGNORECASE | re.MULTILINE,
)


class BaseAgent(ABC):
    """Base class for all agents. Supports optional tool calls via a simple text protocol."""

    name: str = "base"
    system_prompt: str = "You are a helpful assistant."
    allow_tools: bool = False

    def __init__(self, llm: BaseLLM, memory: Memory, tools: ToolRegistry) -> None:
        self.llm = llm
        self.memory = memory
        self.tools = tools

    def _tool_instructions(self) -> str:
        if not self.allow_tools:
            return ""
        tool_list = self.tools.list_tools()
        if not tool_list:
            return ""
        lines = ["\nYou may call tools using this exact format on its own line:"]
        lines.append("TOOL: tool_name | arg_name=value | arg_name2=value2")
        lines.append("Available tools:")
        for t in tool_list:
            lines.append(f"- {t['name']}: {t['description']}")
        lines.append("After seeing a tool result, continue reasoning and produce your final output.")
        return "\n".join(lines)

    def _parse_tool_call(self, text: str) -> tuple[str, dict[str, str]] | None:
        match = TOOL_CALL_RE.search(text.strip())
        if not match:
            return None
        name = match.group(1).strip()
        args_raw = match.group(2) or ""
        args: dict[str, str] = {}
        if args_raw.strip():
            for part in args_raw.split("|"):
                part = part.strip()
                if "=" in part:
                    k, v = part.split("=", 1)
                    args[k.strip()] = v.strip()
        return name, args

    async def run(self, user_input: str, max_tool_rounds: int = 2) -> str:
        system = self.system_prompt + self._tool_instructions()
        messages: list[dict[str, str]] = [
            {"role": "system", "content": system},
            *self.memory.get_messages(),
            {"role": "user", "content": user_input},
        ]

        final_reply = ""
        for round_i in range(max_tool_rounds + 1):
            logger.debug("[%s] LLM call (round %d)", self.name, round_i)
            reply = await self.llm.chat(messages)
            final_reply = reply

            if not self.allow_tools:
                break

            parsed = self._parse_tool_call(reply)
            if not parsed:
                break

            tool_name, tool_args = parsed
            logger.info("[%s] calling tool %s with %s", self.name, tool_name, tool_args)
            tool_result = self.tools.run(tool_name, **tool_args)

            # Feed tool result back into the conversation
            messages.append({"role": "assistant", "content": reply})
            messages.append(
                {
                    "role": "user",
                    "content": f"Tool result for {tool_name}:\n{tool_result}\n\nContinue and produce your final answer.",
                }
            )

        self.memory.add("assistant", f"[{self.name}] {final_reply}")
        return final_reply
