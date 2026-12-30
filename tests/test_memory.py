"""Unit tests for shared Memory."""

from agent_orchestra.memory.base import Memory


def test_memory_conversation():
    mem = Memory()
    mem.add("user", "hello")
    mem.add("assistant", "hi")
    messages = mem.get_messages()
    assert len(messages) == 2
    assert messages[0] == {"role": "user", "content": "hello"}
    assert messages[1]["role"] == "assistant"


def test_memory_working():
    mem = Memory()
    mem.set("plan", {"steps": 3})
    assert mem.get("plan") == {"steps": 3}
    assert mem.get("missing") is None
    assert mem.get("missing", "default") == "default"


def test_memory_get_messages_is_copy():
    mem = Memory()
    mem.add("user", "x")
    msgs = mem.get_messages()
    msgs.append({"role": "user", "content": "y"})
    assert len(mem.get_messages()) == 1
