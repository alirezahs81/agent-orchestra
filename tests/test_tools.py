from agent_orchestra.tools import registry


def test_echo_tool():
    result = registry.run("echo", text="hello world")
    assert result == "hello world"


def test_word_count():
    result = registry.run("word_count", text="one two three four")
    assert "4" in result


def test_summarize_local():
    text = "First sentence. Second sentence. Third sentence. Fourth."
    result = registry.run("summarize_local", text=text)
    assert "First sentence" in result


def test_list_tools():
    result = registry.run("list_tools")
    assert "echo" in result
    assert "word_count" in result


def test_unknown_tool():
    result = registry.run("nonexistent_tool_xyz")
    assert "not found" in result.lower()
