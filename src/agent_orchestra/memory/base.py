from dataclasses import dataclass, field
from typing import Any


@dataclass
class Memory:
    """Simple shared memory for agents."""

    conversation: list[dict[str, str]] = field(default_factory=list)
    working: dict[str, Any] = field(default_factory=dict)

    def add(self, role: str, content: str) -> None:
        self.conversation.append({"role": role, "content": content})

    def get_messages(self) -> list[dict[str, str]]:
        return list(self.conversation)

    def set(self, key: str, value: Any) -> None:
        self.working[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self.working.get(key, default)
