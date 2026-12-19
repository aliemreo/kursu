"""The study room (Çalışma Salonu, ADR 0012): read the parliamentary record before a debate.

The overview is public, so the cover page works without an account; search and the speech
view need a login. Results come from the configured source (app.research) and are shown only
here: nothing from them reaches the opponent or the judge.
"""

import datetime as dt
import logging
from functools import cache
from typing import Annotated

from fastapi import APIRouter, Path, Query, status
from fastapi.exceptions import RequestValidationError

from app import capacity
from app.api.deps import CurrentUser, DbSession
from app.config import settings
from app.errors import ApiError
from app.research import ResearchUnavailable, SearchQuery, SpeechNotFound, get_research
from app.research import answer as answers
from app.research.answer import AnswerUnavailable
from app.research.schemas import (
    AnswerRequest,
    ParliamentSide,
    ResearchAnswer,
    ResearchOverview,
    ResearchResults,
    ResearchSpeech,
    ResearchTopic,
)
from app.research.text import fold
from app.research.topics import overview as build_overview

router = APIRouter(prefix="/research", tags=["research"])
logger = logging.getLogger(__name__)

SPEECH_ID = r"^tbmm-[0-9]{4}-[0-9]{2}-[0-9]{2}sit[0-9]+spe[0-9]+$"
QUERY_MIN, QUERY_MAX = 3, 300
# Without a side, both sides of the debate are searched; "other" (independents and small
# parties) only on request.
DEFAULT_SIDES: tuple[ParliamentSide, ...] = ("government", "opposition")


def _unavailable(exc: ResearchUnavailable) -> ApiError:
    # The cause (connection, timeout, invalid answer) goes to the log, not to the client.
    logger.warning("Research unavailable: %s", exc)
    return ApiError(
        status.HTTP_503_SERVICE_UNAVAILABLE,
        "RESEARCH_UNAVAILABLE",
        "The research service is unavailable; try again later",
    )


def _invalid(field: str, message: str, value: object) -> RequestValidationError:
    return RequestValidationError(
        [{"type": "value_error", "loc": ["query", field], "msg": message, "input": value}]
    )


@cache
def _overview() -> ResearchOverview:
    return build_overview()


@router.get("/overview", response_model=ResearchOverview)
def get_overview() -> ResearchOverview:
    """Public: source, coverage, topics and what each catalog topic opens."""
    return _overview()


@router.get("/search", response_model=ResearchResults)
def search(
    _: CurrentUser,
    q: Annotated[str, Query(min_length=QUERY_MIN, max_length=QUERY_MAX)],
    topic: ResearchTopic | None = None,
    side: ParliamentSide | None = None,
    date_from: dt.date | None = None,
    date_to: dt.date | None = None,
    k: Annotated[int, Query(ge=1, le=10)] = 5,
) -> ResearchResults:
    text = q.strip()
    if len(text) < QUERY_MIN:
        raise _invalid("q", f"At least {QUERY_MIN} characters without surrounding spaces", q)
    if date_from and date_to and date_to < date_from:
        raise _invalid("date_to", "date_to is before date_from", date_to.isoformat())
    query = SearchQuery(
        text=text,
        sides=(side,) if side else DEFAULT_SIDES,
        k=k,
        topic=topic,
        date_from=date_from,
        date_to=date_to,
    )
    try:
        hits = get_research().search(query)
    except ResearchUnavailable as exc:
        raise _unavailable(exc) from exc
    if not settings.research_show_speaker_names:
        hits = [hit.model_copy(update={"speaker_name": None, "party": None}) for hit in hits]
    return ResearchResults(query=text, results=hits)


@router.get("/speeches/{speech_id}", response_model=ResearchSpeech)
def get_speech(
    _: CurrentUser, speech_id: Annotated[str, Path(pattern=SPEECH_ID)]
) -> ResearchSpeech:
    try:
        speech = get_research().speech(speech_id)
    except SpeechNotFound as exc:
        raise ApiError(
            status.HTTP_404_NOT_FOUND, "SPEECH_NOT_FOUND", "Speech not found"
        ) from exc
    except ResearchUnavailable as exc:
        raise _unavailable(exc) from exc
    if not settings.research_show_speaker_names:
        speech = speech.model_copy(update={"speaker_name": None, "party": None})
    return speech


@router.post("/answer", response_model=ResearchAnswer)
def answer(user: CurrentUser, request: AnswerRequest, db: DbSession) -> ResearchAnswer:
    """A short answer written only from the retrieved passages, checked before it is returned
    (ADR 0013). Answers are cached by question and filters; a player may ask
    RESEARCH_ANSWER_PER_MINUTE questions a minute that are not in the cache."""
    # Reading the user opened a transaction; end it, so no database connection is held while
    # the search and the model work (seconds; ADR 0025).
    db.commit()
    text = request.q.strip()
    if len(text) < QUERY_MIN:
        raise RequestValidationError(
            [{"type": "value_error", "loc": ["body", "q"], "msg": "Too short", "input": request.q}]
        )
    if request.date_from and request.date_to and request.date_to < request.date_from:
        raise RequestValidationError(
            [
                {
                    "type": "value_error",
                    "loc": ["body", "date_to"],
                    "msg": "date_to is before date_from",
                    "input": request.date_to.isoformat(),
                }
            ]
        )
    writer = answers.get_writer()
    if writer is None:
        raise ApiError(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "ANSWER_UNAVAILABLE",
            "Written answers are switched off on this server",
        )
    query = SearchQuery(
        text=text,
        sides=(request.side,) if request.side else DEFAULT_SIDES,
        k=answers.PER_SIDE,
        topic=request.topic,
        date_from=request.date_from,
        date_to=request.date_to,
    )
    key = (
        writer.name,
        answers.PROMPT_VERSION,
        settings.research_provider,
        settings.research_show_speaker_names,
        " ".join(fold(text).split()),  # Turkish case: "TAŞIMA" and "taşıma" are one question
        query.sides,
        query.topic,
        query.date_from,
        query.date_to,
    )
    cached = answers.cache.get(key)
    if cached is not None:
        return cached.model_copy(update={"query": text})
    wait = answers.limiter.acquire(str(user.id))
    if wait is not None:
        raise ApiError(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "ANSWER_RATE_LIMITED",
            "Too many answers in the last minute",
            headers={"Retry-After": str(max(1, round(wait)))},
        )
    try:
        with capacity.answer.enter():  # 503 SERVER_BUSY when too many answers are being written
            result = answers.answer(text, query, get_research(), writer)
    except ResearchUnavailable as exc:
        raise _unavailable(exc) from exc
    except AnswerUnavailable as exc:
        logger.warning("Answer unavailable: %s", exc)
        raise ApiError(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "ANSWER_UNAVAILABLE",
            "The answer could not be written; try again later",
        ) from exc
    answers.cache.put(key, result)
    return result
