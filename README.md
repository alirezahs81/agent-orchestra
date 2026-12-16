# Agent Orchestra

**Multi-agent LLM orchestration system** with specialized agents (Planner, Researcher, Critic, Executor), tool use, shared memory, evaluation hooks, FastAPI serving, and a Streamlit demo.

Designed to be production-oriented, fully typed, testable, and easy to extend.

## Features

- **Specialized Agents**
  - `PlannerAgent` — breaks goals into steps
  - `ResearcherAgent` — gathers information using tools
  - `CriticAgent` — reviews and improves outputs
  - `ExecutorAgent` — performs final actions
- **Shared Memory** (conversation + working memory)
- **Tool Registry** with easy extension
- **LLM Abstraction** (OpenAI-compatible + mock provider for local testing)
- **Orchestrator** that coordinates the agent loop
- **FastAPI** service
- **Streamlit** interactive demo
- **Tests + CI**
- **Docker** support

## Quick Start

```bash
# Clone
git clone https://github.com/alirezahs81/agent-orchestra.git
cd agent-orchestra

# Install
pip install -e ".[dev]"

# Run the CLI demo (uses mock LLM by default)
python -m agent_orchestra.cli "Research the pros and cons of using multi-agent systems"

# Or start the FastAPI server
uvicorn agent_orchestra.api:app --reload

# Or launch the Streamlit demo
streamlit run demo/app.py
```

## Project Structure

```
agent-orchestra/
├── src/agent_orchestra/
│   ├── agents/          # Planner, Researcher, Critic, Executor
│   ├── tools/           # Tool registry & built-in tools
│   ├── memory/          # Shared memory
│   ├── llm/             # LLM providers (OpenAI-compatible + Mock)
│   ├── orchestrator.py  # Main coordination loop
│   ├── api.py           # FastAPI app
│   └── cli.py           # Simple CLI
├── demo/
│   └── app.py           # Streamlit UI
├── tests/
├── .github/workflows/
├── Dockerfile
├── pyproject.toml
└── README.md
```

## Configuration

Set environment variables (optional):

```bash
export OPENAI_API_KEY="sk-..."
export OPENAI_BASE_URL="https://api.openai.com/v1"   # or any compatible endpoint
export LLM_MODEL="gpt-4o-mini"
```

If no API key is provided, the system automatically falls back to the **MockLLM** (useful for testing and demos).

## Example Flow

1. User gives a goal
2. **Planner** creates a step-by-step plan
3. **Researcher** gathers information using tools
4. **Critic** reviews intermediate results
5. **Executor** produces the final answer
6. All agents share memory and can call tools

## Extending

### Add a new tool

```python
from agent_orchestra.tools import tool, registry

@tool(name="my_tool", description="Does something useful")
def my_tool(query: str) -> str:
    return f"Result for {query}"

registry.register(my_tool)
```

### Add a new agent

Inherit from `BaseAgent` and implement the `run` method.

## License

MIT
