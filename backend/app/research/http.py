"""Study room search through the local retrieval service (rag/app/api.py).

The service returns passages with the speaker's name, party and minister flag as the record
has them; this adapter turns them into the contract's shape and picks each excerpt. Whether
names are shown is decided by the API layer (RESEARCH_SHOW_SPEAKER_NAMES).
"""

import logging
import time
from typing import Any

import httpx

from app.research import ResearchUnavailable, SearchQuery, SpeechNotFound
from app.research.schemas import Paragraph, ResearchHit, ResearchSpeech
from app.research.text import excerpt
from app.research.topics import BY_ID, BY_INDEX_NAME

logger = logging.getLogger(__name__)


def _topic(index_name: str | None):
    topic = BY_INDEX_NAME.get(index_name or "")
    return topic.id if topic else None  # Mix and Other are no research topic


def _speaker(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "speaker": "Bakan" if item.get("minister") else "Milletvekili",
        "speaker_name": item.get("speaker_name") or None,
        "party": item.get("party") or None,
    }


class HttpResearch:
    def __init__(self, base_url: str, timeout_seconds: float) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = httpx.Timeout(timeout_seconds, connect=min(3.0, timeout_seconds))

    def _call(self, method: str, path: str, **kwargs: Any) -> httpx.Response:
        started = time.monotonic()
        try:
            response = httpx.request(
                method, f"{self.base_url}{path}", timeout=self.timeout, **kwargs
            )
        except httpx.HTTPError as exc:
            logger.warning("Research service %s failed: %s", path.split("/")[1], type(exc).__name__)
            raise ResearchUnavailable(str(exc)) from exc
        logger.info(
            "Research service %s: HTTP %s after %.2f s",
            path.split("/")[1],
            response.status_code,
            time.monotonic() - started,
        )
        return response

    def search(self, query: SearchQuery) -> list[ResearchHit]:
        body = {
            "query": query.text,
            "k": query.k,
            "sides": list(query.sides),
            "topic": BY_ID[query.topic].index_name if query.topic else None,
            "date_from": query.date_from.isoformat() if query.date_from else None,
            "date_to": query.date_to.isoformat() if query.date_to else None,
        }
        response = self._call("POST", "/search", json=body)
        if response.status_code != 200:
            raise ResearchUnavailable(f"search answered HTTP {response.status_code}")
        try:
            return [
                ResearchHit(
                    speech_id=item["speech_id"],
                    passage_id=item["passage_id"],
                    date=item["date"],
                    side=item["side"],
                    topic=_topic(item.get("topic")),
                    excerpt=excerpt(item["text"], query.text),
                    passage=item["text"],
                    para_ids=item["para_ids"],
                    **_speaker(item),
                )
                for item in response.json()["results"]
            ]
        except (KeyError, TypeError, ValueError) as exc:
            raise ResearchUnavailable(f"invalid search answer: {exc}") from exc

    def speech(self, speech_id: str) -> ResearchSpeech:
        response = self._call("GET", f"/speeches/{speech_id}")
        if response.status_code == 404:
            raise SpeechNotFound(speech_id)
        if response.status_code != 200:
            raise ResearchUnavailable(f"speech answered HTTP {response.status_code}")
        try:
            item = response.json()
            return ResearchSpeech(
                speech_id=item["speech_id"],
                date=item["date"],
                side=item["side"],
                topic=_topic(item.get("topic")),
                paragraphs=[Paragraph(**p) for p in item["paragraphs"]],
                **_speaker(item),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise ResearchUnavailable(f"invalid speech answer: {exc}") from exc
