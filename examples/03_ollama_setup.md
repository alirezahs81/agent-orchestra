# Example 3: Run Agent Orchestra with Ollama (local LLM)

This guide shows how to run the full multi-agent pipeline against a **local** model via [Ollama](https://ollama.com). No cloud API key required.

## 1. Install Ollama

- macOS / Windows / Linux: https://ollama.com/download

## 2. Start Ollama and pull a model

```bash
# Start the server (if not already running as a service)
ollama serve

# Pull a model (pick one)
ollama pull llama3.2
# or: ollama pull mistral
# or: ollama pull qwen2.5
# or: ollama pull phi3
```

## 3. Configure Agent Orchestra

```bash
cp .env.example .env
```

Edit `.env`:

```env
LLM_PROVIDER=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
LLM_MODEL=llama3.2
TEMPERATURE=0.3
```

## 4. Run

```bash
pip install -e ".[dev]"

# CLI
python -m agent_orchestra.cli "Compare multi-agent orchestration patterns"

# With LLM-as-judge (uses the same local model)
python -m agent_orchestra.cli "Compare multi-agent orchestration patterns" --llm-judge

# API
uvicorn agent_orchestra.api:app --reload
```

## 5. Python usage

```python
import asyncio
from agent_orchestra.llm import OllamaLLM
from agent_orchestra.orchestrator import Orchestrator
from agent_orchestra.agents import PlannerAgent
from agent_orchestra.memory import Memory
from agent_orchestra.tools import registry

async def main():
    llm = OllamaLLM(model="llama3.2", base_url="http://localhost:11434/v1")

    # Option A: full pipeline (uses get_llm() from env — set LLM_PROVIDER=ollama)
    orch = Orchestrator()
    result = await orch.run("What is tool calling in LLM agents?")
    print(result["summary"])

    # Option B: single agent with explicit Ollama LLM
    memory = Memory()
    planner = PlannerAgent(llm, memory, registry)
    plan = await planner.run("Create a plan to evaluate RAG systems")
    print(plan)

asyncio.run(main())
```

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `Cannot connect to Ollama` | Run `ollama serve` and check `http://localhost:11434` |
| HTTP 404 / model not found | `ollama pull <model>` and set `LLM_MODEL` to the same name |
| Slow responses | Use a smaller model (`phi3`, `llama3.2:1b`) or reduce goal complexity |
| Tool calls look odd | Some small models need clearer prompts; try `mistral` or `qwen2.5` |
