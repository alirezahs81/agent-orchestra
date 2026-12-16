# Examples

Practical examples for **Agent Orchestra**.

| File | Description |
|------|-------------|
| `01_basic_cli.sh` | Run the CLI with MockLLM (no API key) |
| `02_api_request.sh` | Call FastAPI `/health` and `/run` |
| `03_ollama_setup.md` | Full guide to run with **local Ollama** models |
| `04_python_sdk.py` | Use the library from Python (pipeline, agents, tools) |
| `05_custom_tool_and_agent.py` | Register a custom tool + custom agent |
| `06_batch_goals.py` | Batch-run multiple goals and print scores |

## Quick commands

```bash
# from repo root
pip install -e ".[dev]"

bash examples/01_basic_cli.sh

# start API in another terminal:
# uvicorn agent_orchestra.api:app --reload
bash examples/02_api_request.sh

python examples/04_python_sdk.py
python examples/05_custom_tool_and_agent.py
python examples/06_batch_goals.py
```

## Ollama (local)

See **[03_ollama_setup.md](03_ollama_setup.md)** for install, model pull, `.env` config, and troubleshooting.

Minimal `.env` for Ollama:

```env
LLM_PROVIDER=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
LLM_MODEL=llama3.2
```
