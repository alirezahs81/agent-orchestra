"""Ollama LLM provider (OpenAI-compatible local endpoint)."""

from __future__ import annotations

import logging

import httpx

from agent_orchestra.llm.base import BaseLLM

logger = logging.getLogger(__name__)


class OllamaLLM(BaseLLM):
    """Talk to a local Ollama server via its OpenAI-compatible API.

    Default endpoint: http://localhost:11434/v1
    No API key required (Ollama ignores/accepts a dummy key).
    """

    def __init(
        self,
        model: str = "llama3.2",
        base_url: str = "http://localhost:11434/v1",
        timeout: float = 120.0,
    ) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def __init__(
        self,
        model: str = "llama3.2",
        base_url: str = "http://localhost:11434/v1",
        timeout: float = 120.0,
    ) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.3,
        max_tokens: int = 1024,
    ) -> str:
        headers = {
            "Authorization": "Bearer ollama",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False,
        }

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                resp = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                )
                resp.raise_for_status()
                data = resp.json()
                content = data["choices"][0]["message"]["content"]
                logger.debug("Ollama response received (%d chars)", len(content))
                return content
            except httpx.ConnectError as e:
                raise ConnectionError(
                    f"Cannot connect to Ollama at {self.base_url}. "
                    f"Is Ollama running? Try: ollama serve && ollama pull {self.model}"
                ) from e
            except httpx.HTTPStatusError as e:
                detail = e.response.text[:300]
                raise RuntimeError(
                    f"Ollama HTTP {e.response.status_code}: {detail}. "
                    f"Make sure the model is pulled: ollama pull {self.model}"
                ) from e
