"""Built-in tools available to all agents."""

from datetime import datetime, timezone
import re

from agent_orchestra.tools.base import ToolRegistry, tool
from agent_orchestra.tools.web_search import web_search as _web_search_impl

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


@tool(
    name="current_time",
    description="Return the current UTC date and time in ISO format.",
)
def current_time() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


@tool(
    name="extract_keywords",
    description="Extract simple keywords from text (alphanumeric tokens longer than 3 characters).",
)
def extract_keywords(text: str) -> str:
    tokens = re.findall(r"[A-Za-z\u0600-\u06FF]{4,}", text.lower())
    freq: dict[str, int] = {}
    for t in tokens:
        freq[t] = freq.get(t, 0) + 1
    ranked = sorted(freq.items(), key=lambda x: (-x[1], x[0]))[:12]
    if not ranked:
        return "No keywords found."
    return "Keywords: " + ", ".join(f"{w}({c})" for w, c in ranked)


@tool(
    name="calc",
    description="Evaluate a simple arithmetic expression (numbers and + - * / ( ) only).",
)
def calc(expression: str) -> str:
    expr = expression.strip()
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expr):
        return "Error: only numbers and + - * / ( ) are allowed."
    try:
        result = eval(expr, {"__builtins__": {}}, {})  # noqa: S307
        return f"Result: {result}"
    except Exception as e:
        return f"Error evaluating expression: {e}"


@tool(
    name="web_search",
    description=(
        "Search the public web for a query and return a short summary of results. "
        "No API key required. Use for factual/up-to-date information."
    ),
)
def web_search(query: str, max_results: str = "5") -> str:
    try:
        n = int(max_results)
    except Exception:
        n = 5
    return _web_search_impl(query=query, max_results=n)


registry.register(echo)
registry.register(word_count)
registry.register(summarize_local)
registry.register(list_tools)
registry.register(current_time)
registry.register(extract_keywords)
registry.register(calc)
registry.register(web_search)
