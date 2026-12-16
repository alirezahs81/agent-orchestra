"""Evaluation of agent pipeline outputs: heuristic + optional LLM-as-judge."""

from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass, field

from agent_orchestra.llm.base import BaseLLM

logger = logging.getLogger(__name__)


@dataclass
class EvalResult:
    score: float  # 0.0 – 1.0
    notes: list[str] = field(default_factory=list)
    method: str = "heuristic"  # "heuristic" | "llm_judge" | "hybrid"


def evaluate_heuristic(result: dict[str, str]) -> EvalResult:
    """Deterministic quality checks (works offline with MockLLM)."""
    notes: list[str] = []
    score = 1.0

    required = ["plan", "research", "critique", "final"]
    for key in required:
        value = (result.get(key) or "").strip()
        if not value:
            notes.append(f"Missing or empty section: {key}")
            score -= 0.2
        elif len(value) < 20:
            notes.append(f"Section '{key}' is very short")
            score -= 0.08

    plan = (result.get("plan") or "").strip()
    final = (result.get("final") or "").strip()
    summary = (result.get("summary") or "").strip()

    if plan and not any(ch.isdigit() for ch in plan):
        notes.append("Plan does not appear to contain numbered steps")
        score -= 0.08

    if final and len(final.split()) < 15:
        notes.append("Final answer is quite short")
        score -= 0.08

    if summary and len(summary.split()) < 8:
        notes.append("Summary is very short")
        score -= 0.05

    score = max(0.0, min(1.0, score))
    if not notes:
        notes.append("All basic quality checks passed")

    return EvalResult(score=round(score, 2), notes=notes, method="heuristic")


_JUDGE_PROMPT = """You are a strict but fair evaluator of multi-agent LLM outputs.

Score the pipeline result from 0.0 to 1.0 based on:
- Relevance to the original goal
- Completeness and structure of the plan
- Usefulness of research
- Constructiveness of the critique
- Quality and clarity of the final answer
- Quality of the summary (if present)

Respond with ONLY valid JSON in this exact shape:
{{"score": 0.0, "notes": ["short note 1", "short note 2"]}}

Goal:
{goal}

Plan:
{plan}

Research:
{research}

Critique:
{critique}

Final:
{final}

Summary:
{summary}
"""


def _parse_judge_json(text: str) -> EvalResult | None:
    text = text.strip()
    # Try direct JSON
    try:
        data = json.loads(text)
        score = float(data.get("score", 0))
        notes = data.get("notes") or []
        if not isinstance(notes, list):
            notes = [str(notes)]
        notes = [str(n) for n in notes][:8]
        score = max(0.0, min(1.0, score))
        return EvalResult(score=round(score, 2), notes=notes, method="llm_judge")
    except Exception:
        pass

    # Try fenced or embedded JSON
    match = re.search(r"\{[^{}]*\"score\"[^{}]*\}", text, flags=re.DOTALL)
    if match:
        try:
            data = json.loads(match.group(0))
            score = float(data.get("score", 0))
            notes = data.get("notes") or ["LLM judge response parsed with fallback"]
            if not isinstance(notes, list):
                notes = [str(notes)]
            return EvalResult(
                score=round(max(0.0, min(1.0, score)), 2),
                notes=[str(n) for n in notes][:8],
                method="llm_judge",
            )
        except Exception:
            return None
    return None


async def evaluate_llm_judge(result: dict[str, str], llm: BaseLLM) -> EvalResult:
    """LLM-as-judge evaluation. Falls back to heuristic on failure."""
    prompt = _JUDGE_PROMPT.format(
        goal=result.get("goal", ""),
        plan=result.get("plan", ""),
        research=result.get("research", ""),
        critique=result.get("critique", ""),
        final=result.get("final", ""),
        summary=result.get("summary", "(none)"),
    )
    try:
        raw = await llm.chat(
            [
                {"role": "system", "content": "You are an evaluation judge. Reply with JSON only."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.0,
            max_tokens=400,
        )
        parsed = _parse_judge_json(raw)
        if parsed:
            return parsed
        logger.warning("LLM judge returned unparseable output; falling back to heuristic")
    except Exception as e:
        logger.warning("LLM judge failed: %s; falling back to heuristic", e)

    h = evaluate_heuristic(result)
    h.notes = ["LLM judge failed; used heuristic fallback"] + h.notes
    h.method = "heuristic"
    return h


async def evaluate_pipeline_result(
    result: dict[str, str],
    llm: BaseLLM | None = None,
    use_llm_judge: bool = False,
) -> EvalResult:
    """Evaluate pipeline output.

    - use_llm_judge=False → heuristic only
    - use_llm_judge=True  → LLM judge (with heuristic fallback)
    """
    if use_llm_judge and llm is not None:
        judge = await evaluate_llm_judge(result, llm)
        # Blend lightly with heuristic for stability
        heur = evaluate_heuristic(result)
        blended = round(0.7 * judge.score + 0.3 * heur.score, 2)
        notes = list(judge.notes)
        if heur.score < 0.7:
            notes.append(f"Heuristic score was {heur.score}")
        return EvalResult(score=blended, notes=notes, method="hybrid")

    return evaluate_heuristic(result)
