"""Web search tool using DuckDuckGo Instant Answer / HTML fallback (no API key required)."""

from __future__ import annotations

import logging
import re
from urllib.parse import quote_plus

import httpx

logger = logging.getLogger(__name__)


def _clean_text(text: str, limit: int = 500) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit] + ("..." if len(text) > limit else "")


def web_search(query: str, max_results: int = 5) -> str:
    """Search the web and return a short textual summary of results.

    Uses DuckDuckGo's free endpoints. No API key required.
    Falls back gracefully on network errors.
    """
    query = (query or "").strip()
    if not query:
        return "Error: empty search query."

    max_results = max(1, min(int(max_results or 5), 8))

    # 1) Try DuckDuckGo Instant Answer API
    try:
        with httpx.Client(timeout=12.0, follow_redirects=True) as client:
            ia = client.get(
                "https://api.duckduckgo.com/",
                params={
                    "q": query,
                    "format": "json",
                    "no_html": 1,
                    "skip_disambig": 1,
                },
                headers={"User-Agent": "agent-orchestra/0.1"},
            )
            if ia.status_code == 200:
                data = ia.json()
                parts: list[str] = []

                abstract = (data.get("AbstractText") or "").strip()
                if abstract:
                    source = data.get("AbstractSource") or "DuckDuckGo"
                    parts.append(f"Summary ({source}): {abstract}")

                related = data.get("RelatedTopics") or []
                bullets: list[str] = []
                for item in related:
                    if isinstance(item, dict) and item.get("Text"):
                        bullets.append(f"- {_clean_text(item['Text'], 180)}")
                    elif isinstance(item, dict) and "Topics" in item:
                        for sub in item.get("Topics") or []:
                            if isinstance(sub, dict) and sub.get("Text"):
                                bullets.append(f"- {_clean_text(sub['Text'], 180)}")
                    if len(bullets) >= max_results:
                        break

                if bullets:
                    parts.append("Related:\n" + "\n".join(bullets[:max_results]))

                if parts:
                    return f"Web search results for '{query}':\n\n" + "\n\n".join(parts)
    except Exception as e:
        logger.warning("DuckDuckGo Instant Answer failed: %s", e)

    # 2) Lightweight HTML fallback (DuckDuckGo lite)
    try:
        with httpx.Client(timeout=12.0, follow_redirects=True) as client:
            resp = client.get(
                f"https://lite.duckduckgo.com/lite/?q={quote_plus(query)}",
                headers={"User-Agent": "agent-orchestra/0.1"},
            )
            if resp.status_code == 200:
                # Extract simple result snippets from lite HTML
                texts = re.findall(
                    r"class=\"result-link\"[^>]*>(.*?)</a>.*?class=\"result-snippet\"[^>]*>(.*?)</td>",
                    resp.text,
                    flags=re.IGNORECASE | re.DOTALL,
                )
                if not texts:
                    # broader fallback: just pull some link texts
                    texts = [
                        (t, "")
                        for t in re.findall(r"<a[^>]+class=\"result-link\"[^>]*>(.*?)</a>", resp.text, flags=re.I)
                    ]

                lines: list[str] = []
                for title, snippet in texts[:max_results]:
                    title_c = _clean_text(re.sub("<[^>]+>", "", title), 120)
                    snip_c = _clean_text(re.sub("<[^>]+>", "", snippet), 200)
                    if title_c:
                        lines.append(f"- {title_c}" + (f": {snip_c}" if snip_c else ""))

                if lines:
                    return f"Web search results for '{query}':\n\n" + "\n".join(lines)
    except Exception as e:
        logger.warning("DuckDuckGo HTML fallback failed: %s", e)

    return (
        f"Web search for '{query}' returned no results "
        "(network issue or empty response). Proceed with general knowledge."
    )
