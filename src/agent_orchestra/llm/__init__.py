from agent_orchestra.config import settings
from agent_orchestra.llm.base import BaseLLM
from agent_orchestra.llm.mock import MockLLM
from agent_orchestra.llm.openai_compatible import OpenAICompatibleLLM


def get_llm() -> BaseLLM:
    """Return a real LLM if an API key is configured, otherwise MockLLM."""
    if settings.openai_api_key:
        return OpenAICompatibleLLM()
    return MockLLM()


__all__ = ["BaseLLM", "MockLLM", "OpenAICompatibleLLM", "get_llm"]
