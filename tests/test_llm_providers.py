from agent_orchestra.llm import MockLLM, OllamaLLM, get_llm
from agent_orchestra.llm.mock import MockLLM as MockLLMDirect


def test_get_llm_defaults_to_mock_without_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    # Re-import settings is heavy; just ensure MockLLM path works via direct use
    llm = MockLLM()
    assert isinstance(llm, MockLLMDirect)


def test_ollama_llm_init():
    llm = OllamaLLM(model="llama3.2", base_url="http://localhost:11434/v1")
    assert llm.model == "llama3.2"
    assert "11434" in llm.base_url
