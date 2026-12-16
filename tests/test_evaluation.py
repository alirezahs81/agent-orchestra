from agent_orchestra.evaluation import evaluate_pipeline_result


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
    }
    ev = evaluate_pipeline_result(result)
    assert ev.score >= 0.8
    assert isinstance(ev.notes, list)


def test_evaluation_missing_sections():
    result = {"goal": "x", "plan": "", "research": "", "critique": "", "final": ""}
    ev = evaluate_pipeline_result(result)
    assert ev.score < 0.5
    assert any("Missing" in n or "empty" in n for n in ev.notes)
