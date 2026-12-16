#!/usr/bin/env bash
# Example 2: Call the FastAPI /run endpoint
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"

echo "==> Health check"
curl -s "$BASE_URL/health" | python -m json.tool

echo
echo "==> Running pipeline via API"
curl -s -X POST "$BASE_URL/run" \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "Explain when to use multi-agent systems vs a single LLM call",
    "evaluate": true,
    "use_llm_judge": false
  }' | python -m json.tool
