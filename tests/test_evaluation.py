import pytest

from agent_orchestra.evaluation import evaluate_heuristic, evaluate_pipeline_result
from agent_orchestra.llm.mock import MockLLM


def test_evaluation_good_result():
    result = {
        "goal": "Explain multi-agent systems",
        "plan": "1. Define agents\n2. List benefits\n3. List trade-offs\n4. Conclude",
        "research": "Multi-agent systems improve specialization and modularity while adding latency and cost.",
        "critique": "Add success criteria and consider failure modes.",
        "final": (
            "Multi-agent systems allow specialized roles, better modularity, and higher quality outputs, "
            "at the cost of latency, coordination complexity, and higher token usage."
        ),
        "summary": "Multi-agent systems trade cost and latency for specialization and quality.",
    }
    ev = evaluate_heuristic(result)
    assert ev.score >= 0.8
    assert isinstance(ev.notes, list)
    assert ev.method == "heuristic"


def test_evaluation_missing_sections():
    result = {"goal": "x", "plan": "", "research": "", "critique": "", "final": ""}
    ev = evaluate_heuristic(result)
    assert ev.score < 0.5
    assert any("Missing" in n or "empty" in n for n in ev.notes)


@pytest.mark.asyncio
async def test_llm_judge_with_mock():
    result = {
        "goal": "Explain multi-agent systems",
        "plan": "1. Research\n2. Analyze\n3. Conclude",
        "research": "Agents specialize and coordinate to solve complex tasks more reliably.",
        "critique": "Add metrics and failure modes.",
        "final": (
            "Multi-agent designs improve modularity and quality when roles are clear, "
            "though they increase latency and operational cost."
        ),
        "summary": "Clear roles improve quality; expect higher latency and cost.",
    }
    llm = MockLLM()
    ev = await evaluate_pipeline_result(result, llm=llm, use_llm_judge=True)
    assert 0.0 <= ev.score <= 1.0
    assert ev.method in {"hybrid", "llm_judge", "heuristic"}
    assert isinstance(ev.notes, list)
