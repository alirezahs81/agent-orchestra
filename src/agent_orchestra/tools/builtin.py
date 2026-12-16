from agent_orchestra.tools.base import ToolRegistry, tool

registry = ToolRegistry()


@tool(name="echo", description="Echo back the given text. Useful for testing.")
def echo(text: str) -> str:
    return text


@tool(name="word_count", description="Count the number of words in the given text.")
def word_count(text: str) -> str:
    count = len(text.split())
    return f"Word count: {count}"


@tool(
    name="summarize_local",
    description="Produce a short extractive summary of the input text (first 2–3 sentences).",
)
def summarize_local(text: str) -> str:
    cleaned = text.replace("!", ".").replace("?", ".")
    sentences = [s.strip() for s in cleaned.split(".") if s.strip()]
    summary = ". ".join(sentences[:3])
    if summary and not summary.endswith("."):
        summary += "."
    return summary or text[:240]


@tool(
    name="list_tools",
    description="List all currently registered tools and their descriptions.",
)
def list_tools() -> str:
    tools = registry.list_tools()
    if not tools:
        return "No tools registered."
    lines = [f"- {t['name']}: {t['description']}" for t in tools]
    return "Available tools:\n" + "\n".join(lines)


registry.register(echo)
registry.register(word_count)
registry.register(summarize_local)
registry.register(list_tools)
