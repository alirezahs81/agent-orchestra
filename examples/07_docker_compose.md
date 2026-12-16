# Example 7: Docker Compose (API + Ollama)

Run the full stack locally with containers: **Ollama** (local LLM) + **Agent Orchestra API**.

## Prerequisites

- Docker + Docker Compose v2
- ~4–8 GB RAM free (depending on the model)

## Option A — Full stack (API + Ollama)

```bash
# from repo root

# optional: choose model
export OLLAMA_MODEL=llama3.2   # or mistral, qwen2.5, phi3, ...

docker compose up --build
```

What happens:

1. `ollama` starts and becomes healthy
2. `ollama-pull` downloads `$OLLAMA_MODEL` once
3. `api` starts and talks to Ollama at `http://ollama:11434/v1`

### Test the API

```bash
curl -s http://localhost:8000/health | python -m json.tool

curl -s -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "Explain tool calling in multi-agent systems",
    "evaluate": true,
    "use_llm_judge": false
  }' | python -m json.tool
```

### Stop

```bash
docker compose down
# keep downloaded models:
# docker compose down   (volume ollama_data is preserved)
# remove models too:
# docker compose down -v
```

## Option B — Mock only (fast, no model download)

```bash
docker compose -f docker-compose.mock.yml up --build
```

Uses MockLLM — instant responses, ideal for demos and CI-style checks.

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_MODEL` | `llama3.2` | Model pulled and used by the API |
| `TEMPERATURE` | `0.3` | Sampling temperature |

Example:

```bash
OLLAMA_MODEL=mistral TEMPERATURE=0.2 docker compose up --build
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Pull takes long | First run downloads the model; later runs reuse `ollama_data` volume |
| API can't reach Ollama | Wait until `ollama-pull` finishes; check `docker compose logs ollama` |
| Out of memory | Use a smaller model: `OLLAMA_MODEL=llama3.2:1b` or `phi3` |
| Port 11434 / 8000 busy | Stop local Ollama/API or change ports in `docker-compose.yml` |

## Development tip

For faster iteration without rebuilding the API image every time, run Ollama in Compose and the API on the host:

```bash
docker compose up ollama ollama-pull

# host .env
# LLM_PROVIDER=ollama
# OPENAI_BASE_URL=http://localhost:11434/v1
# LLM_MODEL=llama3.2

uvicorn agent_orchestra.api:app --reload
```
