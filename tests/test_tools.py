from agent_orchestra.tools import registry


def test_echo_tool():
    result = registry.run("echo", text="hello world")
    assert result == "hello world"


def test_word_count():
    result = registry.run("word_count", text="one two three")
    assert "3" in result


def test_unknown_tool():
    result = registry.run("nonexistent_tool")
    assert "not found" in result.lower()
