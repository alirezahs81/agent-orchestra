from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass
class Tool:
    name: str
    description: str
    func: Callable[..., str]

    def run(self, **kwargs: Any) -> str:
        return self.func(**kwargs)


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool | None:
        return self._tools.get(name)

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": t.name, "description": t.description} for t in self._tools.values()]

    def run(self, name: str, **kwargs: Any) -> str:
        tool = self.get(name)
        if not tool:
            return f"Error: tool '{name}' not found"
        try:
            return tool.run(**kwargs)
        except Exception as e:
            return f"Error running tool '{name}': {e}"


def tool(name: str, description: str):
    """Decorator to create a Tool from a function."""

    def decorator(func: Callable[..., str]) -> Tool:
        return Tool(name=name, description=description, func=func)

    return decorator
