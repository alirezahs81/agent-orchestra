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
    assert "web_search" in result
    assert "calc" in result


def test_calc_tool():
    result = registry.run("calc", expression="(2 + 3) * 4")
    assert "20" in result


def test_calc_rejects_unsafe():
    result = registry.run("calc", expression="__import__('os').system('ls')")
    assert "Error" in result


def test_extract_keywords():
    result = registry.run(
        "extract_keywords",
        text="Multi agent systems improve modularity and reliability of agent systems",
    )
    assert "Keywords" in result


def test_current_time():
    result = registry.run("current_time")
    assert "UTC" in result


def test_web_search_empty_query():
    result = registry.run("web_search", query="")
    assert "Error" in result or "empty" in result.lower()


def test_unknown_tool():
    result = registry.run("nonexistent_tool_xyz")
    assert "not found" in result.lower()
