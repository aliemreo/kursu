"""Study room search (Çalışma Salonu, ADR 0011). RESEARCH_PROVIDER selects the source:

- `mock`: the curated excerpts of app/speeches.py, so CI, staging and the frontend work
  without the index;
- `http`: the local retrieval service of rag/app/api.py at RESEARCH_BASE_URL. Its stack
  (torch, sentence-transformers) stays in rag/ (ADR 0010); the backend only speaks HTTP.

Nothing here is passed to the opponent or the judge: names and parties from the record appear
only in the study room (ADR 0011).
"""

import datetime as dt
from dataclasses import dataclass
from typing import Protocol

from app.config import settings
from app.research.schemas import ParliamentSide, ResearchHit, ResearchSpeech, ResearchTopic


class ResearchUnavailable(Exception):
    """The source could not answer (down, timed out, invalid answer)."""


class SpeechNotFound(Exception):
    """No speech with that id in the source."""


@dataclass(frozen=True)
class SearchQuery:
    text: str
    sides: tuple[ParliamentSide, ...]
    k: int  # passages per side
    topic: ResearchTopic | None = None
    date_from: dt.date | None = None
    date_to: dt.date | None = None


class ResearchSearch(Protocol):
    def search(self, query: SearchQuery) -> list[ResearchHit]:
        """Up to query.k hits per side, side by side in the order of query.sides, best first.
        Raises ResearchUnavailable."""
        ...

    def speech(self, speech_id: str) -> ResearchSpeech:
        """Raises SpeechNotFound or ResearchUnavailable."""
        ...


def get_research() -> ResearchSearch:
    provider = settings.research_provider
    if provider == "mock":
        from app.research.mock import MockResearch

        return MockResearch()
    if provider == "http":
        from app.research.http import HttpResearch

        return HttpResearch(settings.research_base_url, settings.research_timeout_seconds)
    raise ValueError(f"Unknown research provider: {provider!r}")


__all__ = [
    "ResearchSearch",
    "ResearchUnavailable",
    "SearchQuery",
    "SpeechNotFound",
    "get_research",
]
