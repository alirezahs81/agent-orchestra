# Agent Orchestra

**A clean, production-oriented multi-agent LLM orchestration system.**

Agent Orchestra coordinates four specialized agents — **Planner**, **Researcher**, **Critic**, and **Executor** — to solve complex goals through structured collaboration. It includes shared memory, a tool registry, an LLM abstraction layer (OpenAI-compatible + mock provider), a FastAPI service, a CLI, and a Streamlit demo.

Designed to be fully typed, testable, easy to extend, and usable both locally (without an API key) and with real LLM providers.

---

## Features

| Feature | Description |
|---------|-------------|
| **Specialized Agents** | Planner, Researcher, Critic, Executor with clear responsibilities |
| **Shared Memory** | Conversation history + working memory across agents |
| **Tool Registry** | Simple decorator-based tools, easy to extend |
| **LLM Abstraction** | OpenAI-compatible API + automatic MockLLM fallback |
| **Orchestrator** | Deterministic pipeline: Plan → Research → Critique → Execute |
| **FastAPI** | REST API with `/run` and `/health` endpoints |
| **CLI** | Beautiful terminal output powered by Rich |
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
│   Planner   │  → breaks the goal into clear steps
└──────┬──────┘
       ▼
┌─────────────┐
│ Researcher  │  → gathers information & insights
└──────┬──────┘
       ▼
┌─────────────┐
│   Critic    │  → reviews plan & research, suggests improvements
└──────┬──────┘
       ▼
┌─────────────┐
│  Executor   │  → produces the final polished answer
└─────────────┘
```

All agents share the same memory and can access the tool registry.

---

## Project Structure

```
agent-orchestra/
├── src/agent_orchestra/
│   ├── agents/              # Planner, Researcher, Critic, Executor
│   ├── tools/               # Tool base + built-in tools
│   ├── memory/              # Shared memory
│   ├── llm/                 # LLM providers (OpenAI-compatible + Mock)
│   ├── schemas.py           # Pydantic models
│   ├── orchestrator.py      # Main coordination loop
│   ├── api.py               # FastAPI application
│   ├── cli.py               # Command-line interface
│   └── config.py            # Settings
├── demo/
│   └── app.py               # Streamlit demo
├── tests/
├── .github/workflows/ci.yml
├── Dockerfile
├── .env.example
├── pyproject.toml
└── README.md
```

---

## Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/alirezahs81/agent-orchestra.git
cd agent-orchestra

pip install -e ".[dev]"
```

### 2. Run without an API key (Mock LLM)

```bash
# CLI
python -m agent_orchestra.cli "What are the trade-offs of multi-agent LLM systems?"

# FastAPI
uvicorn agent_orchestra.api:app --reload
# Then: POST http://localhost:8000/run  {"goal": "..."}

# Streamlit demo
pip install streamlit
streamlit run demo/app.py
```

### 3. Run with a real LLM

```bash
cp .env.example .env
# Edit .env and set OPENAI_API_KEY

export OPENAI_API_KEY="sk-..."
# Optional:
# export OPENAI_BASE_URL="https://api.openai.com/v1"
# export LLM_MODEL="gpt-4o-mini"

python -m agent_orchestra.cli "Your goal here"
```

Any OpenAI-compatible endpoint works (OpenAI, Azure, Groq, Together, local vLLM, Ollama with OpenAI compatibility, etc.).

---

## API Usage

```bash
# Health check
curl http://localhost:8000/health

# Run the full pipeline
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"goal": "Explain the benefits of multi-agent systems"}'
```

**Response shape:**

```json
{
  "goal": "...",
  "plan": "...",
  "research": "...",
  "critique": "...",
  "final": "..."
}
```

---

## Extending the System

### Add a new tool

```python
from agent_orchestra.tools import tool, registry

@tool(name="web_search", description="Search the web for a query")
def web_search(query: str) -> str:
    # your implementation
    return f"Results for: {query}"

registry.register(web_search)
```

### Add a new agent

```python
from agent_orchestra.agents.base import BaseAgent

class SummarizerAgent(BaseAgent):
    name = "summarizer"
    system_prompt = "You are a concise summarizer..."
```

Then wire it into the `Orchestrator`.

### Swap the LLM

```python
from agent_orchestra.llm import OpenAICompatibleLLM, MockLLM

llm = OpenAICompatibleLLM(
    api_key="...",
    base_url="https://api.groq.com/openai/v1",
    model="llama-3.1-70b-versatile",
)
```

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | `None` | If missing, MockLLM is used |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | Any OpenAI-compatible endpoint |
| `LLM_MODEL` | `gpt-4o-mini` | Model name |
| `MAX_STEPS` | `8` | Reserved for future iterative loops |
| `TEMPERATURE` | `0.3` | Sampling temperature |

---

## Testing

```bash
pip install -e ".[dev]"
pytest -q
```

CI runs on every push/PR for Python 3.10, 3.11, and 3.12.

---

## Docker

```bash
docker build -t agent-orchestra .
docker run -p 8000:8000 -e OPENAI_API_KEY=sk-... agent-orchestra
```

---

## Design Principles

- **Clear separation of concerns** — agents, tools, memory, and LLM are independent
- **Local-first** — works fully offline via MockLLM
- **Typed & validated** — Pydantic models throughout
- **Testable** — pure async interfaces, no hidden global state beyond settings
- **Extensible** — add agents/tools without touching the core loop

---

## License

MIT © 2026 Alireza Hasheminasab
