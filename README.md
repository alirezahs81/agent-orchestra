# Agent Orchestra

**A clean, production-oriented multi-agent LLM orchestration system.**

Agent Orchestra coordinates five specialized agents — **Planner**, **Researcher**, **Critic**, **Executor**, and **Summarizer** — to solve complex goals through structured collaboration. It includes shared memory, tool use (including real web search), an LLM abstraction layer, heuristic + LLM-as-judge evaluation, a FastAPI service, a CLI, and a Streamlit demo.

Works fully offline via MockLLM, or with any OpenAI-compatible provider.

---

## Features

| Feature | Description |
|---------|-------------|
| **5 Specialized Agents** | Planner → Researcher → Critic → Executor → Summarizer |
| **Tool Use** | Researcher can call tools via a simple text protocol |
| **Web Search** | Real web search tool (DuckDuckGo, no API key required) |
| **Built-in Tools** | web_search, calc, extract_keywords, current_time, summarize_local, ... |
| **Shared Memory** | Conversation history + working memory across agents |
| **LLM Abstraction** | OpenAI-compatible API + automatic MockLLM fallback |
| **Evaluation** | Heuristic checks + optional LLM-as-judge (hybrid) |
| **FastAPI** | REST API with `/run` and `/health` |
| **CLI** | Rich terminal UI |
| **Streamlit Demo** | Interactive web UI |
| **Tests + CI** | pytest + GitHub Actions (Python 3.10–3.12) |
| **Docker** | Ready-to-run container |

---

## Architecture

```
User Goal
    │
    ▼
┌─────────────┐
│   Planner   │  → numbered plan
└──────┬──────┘
       ▼
┌─────────────┐
│ Researcher  │  → facts & insights (tools + web_search)
└──────┬──────┘
       ▼
┌─────────────┐
│   Critic    │  → review & improvements
└──────┬──────┘
       ▼
┌─────────────┐
│  Executor   │  → final polished answer
└──────┬──────┘
       ▼
┌─────────────┐
│ Summarizer  │  → executive summary
└──────┬──────┘
       ▼
┌─────────────┐
│ Evaluation  │  → heuristic and/or LLM-as-judge score
└─────────────┘
```

---

## Quick Start

```bash
git clone https://github.com/alirezahs81/agent-orchestra.git
cd agent-orchestra
pip install -e ".[dev]"

# Offline demo (Mock LLM)
python -m agent_orchestra.cli "What are the trade-offs of multi-agent LLM systems?"

# With LLM-as-judge
python -m agent_orchestra.cli "Your goal" --llm-judge

# FastAPI
uvicorn agent_orchestra.api:app --reload

# Streamlit
pip install streamlit
streamlit run demo/app.py
```

### Real LLM

```bash
cp .env.example .env
# set OPENAI_API_KEY=...
# optional: OPENAI_BASE_URL, LLM_MODEL

python -m agent_orchestra.cli "Your goal" --llm-judge
```

Any OpenAI-compatible endpoint works (OpenAI, Groq, Together, Azure, vLLM, Ollama, ...).

---

## API

```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"goal": "Explain multi-agent systems", "evaluate": true, "use_llm_judge": false}'
```

Response includes: `plan`, `research`, `critique`, `final`, `summary`, `evaluation`.

---

## Tool Calling Protocol

Agents with `allow_tools = True` (Researcher) can request tools:

```text
TOOL: web_search | query=multi-agent systems trade-offs
TOOL: calc | expression=(2+3)*4
TOOL: extract_keywords | text=some long text here
```

### Built-in tools

| Tool | Description |
|------|-------------|
| `web_search` | Real web search (DuckDuckGo, no API key) |
| `calc` | Safe arithmetic |
| `extract_keywords` | Simple keyword extraction |
| `current_time` | UTC timestamp |
| `summarize_local` | Extractive summary |
| `word_count` | Word counter |
| `list_tools` | List registered tools |
| `echo` | Echo text |

---

## Evaluation

- **Heuristic** (default): deterministic checks on length, structure, completeness
- **LLM-as-judge** (`--llm-judge` / `use_llm_judge: true`): model scores the pipeline; blended with heuristic for stability
- Offline-safe: MockLLM returns a valid judge JSON for tests

---

## Extending

### Add a tool

```python
from agent_orchestra.tools import tool, registry

@tool(name="my_tool", description="Does something useful")
def my_tool(query: str) -> str:
    return f"Result for {query}"

registry.register(my_tool)
```

### Add an agent

```python
from agent_orchestra.agents.base import BaseAgent

class MyAgent(BaseAgent):
    name = "my_agent"
    allow_tools = False
    system_prompt = "You are ..."
```

Wire it into `Orchestrator`.

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | `None` | If missing → MockLLM |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | OpenAI-compatible base URL |
| `LLM_MODEL` | `gpt-4o-mini` | Model name |
| `TEMPERATURE` | `0.3` | Sampling temperature |

---

## Testing

```bash
pip install -e ".[dev]"
pytest -q
```

---

## Docker

```bash
docker build -t agent-orchestra .
docker run -p 8000:8000 -e OPENAI_API_KEY=sk-... agent-orchestra
```

---

## License

MIT © 2026 Alireza Hasheminasab
