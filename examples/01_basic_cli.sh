#!/usr/bin/env bash
# Example 1: Basic CLI run with MockLLM (no API key needed)
set -euo pipefail

echo "==> Running Agent Orchestra (Mock LLM)"
python -m agent_orchestra.cli "What are the main advantages and trade-offs of multi-agent LLM systems?"
