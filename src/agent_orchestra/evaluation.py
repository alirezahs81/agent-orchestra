"""Lightweight heuristic evaluation of agent outputs."""

from dataclasses import dataclass


@dataclass
class EvalResult:
    score: float  # 0.0 – 1.0
    notes: list[str]


def evaluate_pipeline_result(result: dict[str, str]) -> EvalResult:
    """Simple quality checks on the orchestrator output.

    This is intentionally lightweight and deterministic so it works offline
    with the MockLLM and can later be replaced by a stronger LLM-as-judge.
    """
    notes: list[str] = []
    score = 1.0

    required = ["plan", "research", "critique", "final"]
    for key in required:
        value = (result.get(key) or "").strip()
        if not value:
            notes.append(f"Missing or empty section: {key}")
            score -= 0.25
        elif len(value) < 20:
            notes.append(f"Section '{key}' is very short")
            score -= 0.1

    final = (result.get("final") or "").strip()
    plan = (result.get("plan") or "").strip()

    if plan and not any(ch.isdigit() for ch in plan):
        notes.append("Plan does not appear to contain numbered steps")
        score -= 0.1

    if final and len(final.split()) < 15:
        notes.append("Final answer is quite short")
        score -= 0.1

    score = max(0.0, min(1.0, score))
    if not notes:
        notes.append("All basic quality checks passed")

    return EvalResult(score=round(score, 2), notes=notes)
