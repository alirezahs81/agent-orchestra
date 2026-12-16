# Agent Orchestra

**A clean, production-oriented multi-agent LLM orchestration system.**

Agent Orchestra coordinates five specialized agents — **Planner**, **Researcher**, **Critic**, **Executor**, and **Summarizer** — to solve complex goals through structured collaboration. It includes shared memory, tool use (including real web search), an LLM abstraction layer, heuristic + LLM-as-judge evaluation, a FastAPI service, a CLI, and a Streamlit demo.

Works fully offline via **MockLLM**, with **cloud OpenAI-compatible APIs**, or with **local models via Ollama**.

---

## Features

| Feature | Description |
|---------|-------------|
| **5 Specialized Agents** | Planner → Researcher → Critic → Executor → Summarizer |
| **Tool Use** | Researcher can call tools via a simple text protocol |
| **Web Search** | Real web search tool (DuckDuckGo, no API key required) |
| **Local LLMs (Ollama)** | First-class support for `localhost:11434` |
| **Built-in Tools** | web_search, calc, extract_keywords, current_time, summarize_local, ... |
| **Shared Memory** | Conversation history + working memory across agents |
| **LLM Abstraction** | OpenAI-compatible + Ollama + MockLLM |
| **Evaluation** | Heuristic checks + optional LLM-as-judge (hybrid) |
| **FastAPI** | REST API with `/run` and `/health` |
| **CLI** | Rich terminal UI |
| **Streamlit Demo** | Interactive web UI |
| **Examples** | Scripts + Ollama guide under `examples/` |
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

# Offline demo (Mock LLM) — no keys required
python -m agent_orchestra.cli "What are the trade-offs of multi-agent LLM systems?"

# With LLM-as-judge
python -m agent_orchestra.cli "Your goal" --llm-judge

# FastAPI
uvicorn agent_orchestra.api:app --reload

# Streamlit
pip install streamlit
streamlit run demo/app.py
```

---

## LLM Providers

### 1. MockLLM (default)

No setup. Used automatically when no API key / provider is configured. Great for tests and demos.

### 2. OpenAI-compatible cloud

```bash
cp .env.example .env
# OPENAI_API_KEY=sk-...
# OPENAI_BASE_URL=https://api.openai.com/v1
# LLM_MODEL=gpt-4o-mini
```

Works with OpenAI, Groq, Together, Azure, Fireworks, etc.

### 3. Ollama (local)

```bash
# Install Ollama, then:
ollama serve
ollama pull llama3.2

# .env
LLM_PROVIDER=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
LLM_MODEL=llama3.2
```

```bash
python -m agent_orchestra.cli "Explain tool calling" --llm-judge
```

Full walkthrough: **[examples/03_ollama_setup.md](examples/03_ollama_setup.md)**

---

## Examples

See the **[examples/](examples/)** folder:

| Example | Description |
|---------|-------------|
| `01_basic_cli.sh` | CLI with MockLLM |
| `02_api_request.sh` | curl against FastAPI |
| `03_ollama_setup.md` | Local Ollama setup guide |
| `04_python_sdk.py` | Library usage (pipeline, agents, tools) |
| `05_custom_tool_and_agent.py` | Custom tool + custom agent |
| `06_batch_goals.py` | Batch goals + evaluation scores |

```bash
python examples/04_python_sdk.py
python examples/05_custom_tool_and_agent.py
python examples/06_batch_goals.py
```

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
- **LLM-as-judge** (`--llm-judge` / `use_llm_judge: true`): model scores the pipeline; blended with heuristic
- Works with MockLLM, cloud APIs, and Ollama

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

### Use Ollama explicitly in code

```python
from agent_orchestra.llm import OllamaLLM
from agent_orchestra.agents import PlannerAgent
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry

llm = OllamaLLM(model="llama3.2")
agent = PlannerAgent(llm, Memory(), registry)
```

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | auto | `ollama` / `openai` / empty (auto) |
| `OPENAI_API_KEY` | `None` | Cloud provider key |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | API base (use `http://localhost:11434/v1` for Ollama) |
| `LLM_MODEL` | `gpt-4o-mini` | Model name (`llama3.2`, `mistral`, ...) |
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

To reach Ollama on the host from Docker, use `http://host.docker.internal:11434/v1` as `OPENAI_BASE_URL` (Docker Desktop) and set `LLM_PROVIDER=ollama`.

---

## License

MIT © 2026 Alireza Hasheminasab
