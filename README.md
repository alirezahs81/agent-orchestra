# Agent Orchestra

**A clean, production-oriented multi-agent LLM orchestration system.**

Agent Orchestra coordinates five specialized agents — **Planner**, **Researcher**, **Critic**, **Executor**, and **Summarizer** — to solve complex goals through structured collaboration. It includes shared memory, tool use (including real web search), an LLM abstraction layer, heuristic + LLM-as-judge evaluation, a FastAPI service, a CLI, a Streamlit demo, and **Docker Compose** (API + Ollama).

Works fully offline via **MockLLM**, with **cloud OpenAI-compatible APIs**, or with **local models via Ollama**.

---

## Features

| Feature | Description |
|---------|-------------|
| **5 Specialized Agents** | Planner → Researcher → Critic → Executor → Summarizer |
| **Tool Use** | Researcher can call tools via a simple text protocol |
| **Web Search** | Real web search tool (DuckDuckGo, no API key required) |
| **Local LLMs (Ollama)** | First-class support for `localhost:11434` |
| **Docker Compose** | One command: API + Ollama (or Mock-only stack) |
| **Built-in Tools** | web_search, calc, extract_keywords, current_time, summarize_local, ... |
| **Shared Memory** | Conversation history + working memory across agents |
| **LLM Abstraction** | OpenAI-compatible + Ollama + MockLLM |
| **Evaluation** | Heuristic checks + optional LLM-as-judge (hybrid) |
| **FastAPI** | REST API with `/run` and `/health` |
| **CLI** | Rich terminal UI |
| **Streamlit Demo** | Interactive web UI |
| **Examples** | Scripts + Ollama + Compose guides under `examples/` |
| **Tests + CI** | pytest + GitHub Actions (Python 3.10–3.12) |

---

## Quick Start

### Python (MockLLM — no keys)

```bash
git clone https://github.com/alirezahs81/agent-orchestra.git
cd agent-orchestra
pip install -e ".[dev]"

python -m agent_orchestra.cli "What are the trade-offs of multi-agent LLM systems?"
```

### Docker Compose (API + Ollama)

```bash
# downloads model on first run (cached afterwards)
export OLLAMA_MODEL=llama3.2
docker compose up --build

# then:
curl -s http://localhost:8000/health
curl -s -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"goal": "Explain multi-agent systems", "evaluate": true}'
```

### Docker Compose (Mock only — instant)

```bash
docker compose -f docker-compose.mock.yml up --build
```

---

## LLM Providers

### 1. MockLLM (default)
No setup. Used when no API key / provider is configured.

### 2. OpenAI-compatible cloud
```bash
cp .env.example .env
# OPENAI_API_KEY=sk-...
# LLM_MODEL=gpt-4o-mini
```

### 3. Ollama (local)
```bash
ollama serve && ollama pull llama3.2

# .env
LLM_PROVIDER=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
LLM_MODEL=llama3.2
```

Guides: [examples/03_ollama_setup.md](examples/03_ollama_setup.md) · [examples/07_docker_compose.md](examples/07_docker_compose.md)

---

## Architecture

```
Planner → Researcher (tools/web_search) → Critic → Executor → Summarizer → Evaluation
```

---

## Examples

| Example | Description |
|---------|-------------|
| `01_basic_cli.sh` | CLI with MockLLM |
| `02_api_request.sh` | curl against FastAPI |
| `03_ollama_setup.md` | Local Ollama setup |
| `04_python_sdk.py` | Library usage |
| `05_custom_tool_and_agent.py` | Custom tool + agent |
| `06_batch_goals.py` | Batch goals + scores |
| `07_docker_compose.md` | Compose: API + Ollama / Mock |

---

## API

```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"goal": "Explain multi-agent systems", "evaluate": true, "use_llm_judge": false}'
```

---

## Tool Calling

```text
TOOL: web_search | query=multi-agent systems trade-offs
TOOL: calc | expression=(2+3)*4
```

Built-in: `web_search`, `calc`, `extract_keywords`, `current_time`, `summarize_local`, `word_count`, `list_tools`, `echo`.

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | auto | `ollama` / `openai` / empty |
| `OPENAI_API_KEY` | `None` | Cloud key |
| `OPENAI_BASE_URL` | OpenAI URL | Use `http://localhost:11434/v1` for Ollama |
| `LLM_MODEL` | `gpt-4o-mini` | Model name |
| `OLLAMA_MODEL` | `llama3.2` | Compose model pull/name |
| `TEMPERATURE` | `0.3` | Sampling temperature |

---

## Testing

```bash
pip install -e ".[dev]"
pytest -q
```

---

## License

MIT © 2026 Alireza Hasheminasab
