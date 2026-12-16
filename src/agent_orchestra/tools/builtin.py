from agent_orchestra.tools.base import ToolRegistry, tool

registry = ToolRegistry()


@tool(name="echo", description="Echo back the given text. Useful for testing.")
def echo(text: str) -> str:
    return text


@tool(
    name="word_count",
    description="Count the number of words in the given text.",
)
def word_count(text: str) -> str:
    count = len(text.split())
    return f"Word count: {count}"


@tool(
    name="summarize_local",
    description="Produce a very short extractive summary of the input text (first 2 sentences).",
)
def summarize_local(text: str) -> str:
    sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    summary = ". ".join(sentences[:2])
    if summary and not summary.endswith("."):
        summary += "."
    return summary or text[:200]


registry.register(echo)
registry.register(word_count)
registry.register(summarize_local)
