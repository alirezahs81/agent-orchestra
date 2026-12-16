from agent_orchestra.config import settings
from agent_orchestra.llm.base import BaseLLM
from agent_orchestra.llm.mock import MockLLM
from agent_orchestra.llm.ollama import OllamaLLM
from agent_orchestra.llm.openai_compatible import OpenAICompatibleLLM


def get_llm() -> BaseLLM:
    """Select LLM provider from settings.

    Priority:
    1. If LLM_PROVIDER=ollama (or base URL looks like Ollama) → OllamaLLM
    2. If OPENAI_API_KEY is set → OpenAICompatibleLLM
    3. Otherwise → MockLLM
    """
    provider = (settings.llm_provider or "").strip().lower()

    if provider == "ollama" or "11434" in (settings.openai_base_url or ""):
        return OllamaLLM(
            model=settings.llm_model or "llama3.2",
            base_url=settings.openai_base_url or "http://localhost:11434/v1",
        )

    if settings.openai_api_key:
        return OpenAICompatibleLLM()

    return MockLLM()


__all__ = [
    "BaseLLM",
    "MockLLM",
    "OpenAICompatibleLLM",
    "OllamaLLM",
    "get_llm",
]
