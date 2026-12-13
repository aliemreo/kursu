"""Written answers in the study room (ADR 0013): a question, the passages retrieved for it, and
a short answer that a writer (a language model, or the mock) composes from those passages only.

The writer never has the last word. Before an answer is returned this module checks it:
- every source number exists (`invalid_source`; the number is removed),
- every sentence cites at least one source (`no_source`),
- every direct quote appears word for word in a passage the sentence cites (`unverified_quote`),
- when both sides were retrieved, both are cited (`one_side`; reported, not retried).
An answer with problems of the first three kinds is written once more with the problems as
feedback; whatever still fails is returned marked, never silently dropped or "fixed". If the
passages do not answer the question the writer refuses, and so does this module when nothing
was retrieved. Speakers are given to the writer exactly as the page shows them, so names and
parties are hidden from it too when RESEARCH_SHOW_SPEAKER_NAMES is off.
"""

import re
import threading
import time
from collections import OrderedDict, deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol

from app.config import settings
from app.research import ResearchSearch, SearchQuery
from app.research.schemas import AnswerProblem, AnswerSentence, ResearchAnswer, ResearchHit
from app.research.topics import BY_ID

PROMPT_VERSION = "3"
PER_SIDE = 8  # passages per side given to the writer (rag/README.md, step 5: 8-12)
MAX_SENTENCES = 6
REFUSAL = "Kaynaklarda bu konuda yeterli bilgi bulunamadı."
SIDE_TR = {"government": "İktidar", "opposition": "Muhalefet", "other": "Diğer"}
RETRY_ON: set[AnswerProblem] = {"no_source", "invalid_source", "unverified_quote"}
# Quotes in «», “” or "" of at least two words.
_QUOTE = re.compile(r"«([^»]+)»|“([^”]+)”|\"([^\"]+)\"")


class AnswerUnavailable(Exception):
    """The writer could not answer (down, timed out, rate-limited, no valid answer)."""


@dataclass(frozen=True)
class Draft:
    """A writer's answer before the checks: sentences with 1-based source numbers."""

    answerable: bool
    sentences: list[tuple[str, list[int]]] = field(default_factory=list)


class Writer(Protocol):
    name: str

    def write(self, question: str, sources: list[ResearchHit], feedback: list[str]) -> Draft:
        """`feedback` is empty on the first try and lists the problems on the retry. Raises
        AnswerUnavailable."""
        ...


# ---------------------------------------------------------------- what the writer sees


def speaker_line(hit: ResearchHit) -> str:
    """As the page shows the speaker: "Naci Ağbal (AKP), Bakan" or just the role."""
    if not hit.speaker_name:
        return hit.speaker
    party = f" ({hit.party.replace(';', '/')})" if hit.party else ""
    return f"{hit.speaker_name}{party}, {hit.speaker}"


def source_card(n: int, hit: ResearchHit) -> dict[str, object]:
    name = None
    if hit.speaker_name:
        name = hit.speaker_name + (f" ({hit.party.replace(';', '/')})" if hit.party else "")
    return {
        "n": n,
        "speaker": name,  # null when names are hidden: then only the role is known
        "role": hit.speaker,
        "side": SIDE_TR[hit.side],
        "date": hit.date.isoformat(),
        "topic": BY_ID[hit.topic].label if hit.topic else None,
        "text": hit.passage,
    }


# ---------------------------------------------------------------- checks


def comparable(text: str) -> str:
    """Text without differences that do not change a quote: case, spacing, quote style and
    surrounding punctuation."""
    text = text.translate(str.maketrans("“”„«»’‘", "\"\"\"\"\"''"))
    return " ".join(text.casefold().split()).strip(" .,;:…\"'")


def quotes(text: str) -> list[str]:
    found = [next(g for g in m.groups() if g is not None) for m in _QUOTE.finditer(text)]
    return [q for q in found if len(q.split()) >= 2]


@dataclass
class Checked:
    sentences: list[AnswerSentence]
    problems: list[AnswerProblem]
    feedback: list[str]

    @property
    def needs_retry(self) -> bool:
        return any(p in RETRY_ON for p in self.problems)


def check(draft: Draft, sources: list[ResearchHit]) -> Checked:
    sentences, problems, feedback = [], [], []
    for i, (text, numbers) in enumerate(draft.sentences, 1):
        sentence_problems: list[AnswerProblem] = []
        valid = [n for n in dict.fromkeys(numbers) if 1 <= n <= len(sources)]
        if len(valid) < len(numbers):
            sentence_problems.append("invalid_source")
            feedback.append(f"Sentence {i} cites a number that is not a passage.")
        if not valid:
            sentence_problems.append("no_source")
            feedback.append(f"Sentence {i} cites no passage.")
        cited = [comparable(sources[n - 1].passage) for n in valid]
        for quote in quotes(text):
            if not any(comparable(quote) in passage for passage in cited):
                sentence_problems.append("unverified_quote")
                feedback.append(
                    f"Sentence {i} quotes «{quote[:120]}», which is not word for word in the "
                    "passages it cites. Copy quotes exactly, or report without quoting."
                )
                break
        sentences.append(AnswerSentence(text=text, sources=valid, problems=sentence_problems))
        problems += [p for p in sentence_problems if p not in problems]
    retrieved = {hit.side for hit in sources} & {"government", "opposition"}
    cited_sides = {sources[n - 1].side for s in sentences for n in s.sources}
    if draft.answerable and len(retrieved) == 2 and len(cited_sides & retrieved) < 2:
        problems.append("one_side")
    return Checked(sentences, problems, feedback)


# ---------------------------------------------------------------- the pipeline


def answer(
    question: str,
    query: SearchQuery,
    research: ResearchSearch,
    writer: Writer,
) -> ResearchAnswer:
    """Retrieve, write, check, retry once. Raises ResearchUnavailable or AnswerUnavailable."""
    sources = research.search(query)
    if not settings.research_show_speaker_names:
        sources = [h.model_copy(update={"speaker_name": None, "party": None}) for h in sources]
    model = f"{writer.name} / answer prompt {PROMPT_VERSION}"
    if not sources:
        return ResearchAnswer(
            query=question, status="refused", sentences=[], sources=[], problems=[], model=model
        )
    draft = writer.write(question, sources, [])
    checked = check(draft, sources)
    if draft.answerable and (checked.needs_retry or not draft.sentences):
        retry = writer.write(question, sources, checked.feedback or ["The answer was empty."])
        retry_checked = check(retry, sources)
        if not retry.answerable or len(retry_checked.problems) <= len(checked.problems):
            draft, checked = retry, retry_checked
    if not draft.answerable or not checked.sentences:
        return ResearchAnswer(
            query=question, status="refused", sentences=[], sources=sources, problems=[],
            model=model,
        )
    return ResearchAnswer(
        query=question,
        status="answered",
        sentences=checked.sentences,
        sources=sources,
        problems=checked.problems,
        model=model,
    )


# ---------------------------------------------------------------- writers


class MockWriter:
    """Deterministic answers for development, CI and the frontend: for the best passage of
    each side, one sentence that reports it with a verbatim quote of its first words."""

    name = "mock"

    def write(self, question: str, sources: list[ResearchHit], feedback: list[str]) -> Draft:
        sentences: list[tuple[str, list[int]]] = []
        for side in ("government", "opposition", "other"):
            n = next((i for i, h in enumerate(sources, 1) if h.side == side), None)
            if n is None:
                continue
            hit = sources[n - 1]
            words = re.split(r"(?<=[.!?…])\s", hit.excerpt.strip())[0].split()
            quote = " ".join(words[:18])
            prefix = "Bulunan konuşmalara göre " if not sentences else ""
            sentences.append(
                (f"{prefix}{speaker_line(hit)} ({SIDE_TR[side]}) şunu söyledi: «{quote}»", [n])
            )
        return Draft(answerable=bool(sentences), sentences=sentences[:MAX_SENTENCES])


def get_writer() -> Writer | None:
    """The configured writer, or None when answers are off."""
    provider = settings.research_answer_provider
    if provider == "off":
        return None
    if provider == "mock":
        return MockWriter()
    if provider == "openai-compatible":
        # Imported here, so the mock starts without loading LangChain.
        from app.research.answer_llm import LLMWriter

        return LLMWriter.from_settings()
    raise ValueError(f"Unknown answer provider: {provider!r}")


# ---------------------------------------------------------------- quota protection


class AnswerCache:
    """Recent answers by question and filters, so a repeated question costs no model call."""

    def __init__(self, size: int = 256, ttl_seconds: float = 6 * 3600) -> None:
        self.size, self.ttl = size, ttl_seconds
        self._items: OrderedDict[tuple, tuple[float, ResearchAnswer]] = OrderedDict()
        self._lock = threading.Lock()

    def get(self, key: tuple) -> ResearchAnswer | None:
        with self._lock:
            item = self._items.get(key)
            if item is None or time.monotonic() - item[0] > self.ttl:
                self._items.pop(key, None)
                return None
            self._items.move_to_end(key)
            return item[1]

    def put(self, key: tuple, value: ResearchAnswer) -> None:
        with self._lock:
            self._items[key] = (time.monotonic(), value)
            self._items.move_to_end(key)
            while len(self._items) > self.size:
                self._items.popitem(last=False)

    def clear(self) -> None:
        with self._lock:
            self._items.clear()


class RateLimiter:
    """At most `limit()` model answers per user in any 60 seconds (in memory, per process)."""

    def __init__(self, limit: Callable[[], int], clock: Callable[[], float] = time.monotonic):
        self.limit, self.clock = limit, clock
        self._calls: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def acquire(self, user_id: str) -> float | None:
        """None if allowed (and counted), else the seconds until the next answer is allowed."""
        now = self.clock()
        with self._lock:
            calls = self._calls.setdefault(user_id, deque())
            while calls and now - calls[0] >= 60:
                calls.popleft()
            if len(calls) >= self.limit():
                return 60 - (now - calls[0])
            calls.append(now)
            return None

    def reset(self) -> None:
        with self._lock:
            self._calls.clear()


cache = AnswerCache()
limiter = RateLimiter(lambda: settings.research_answer_per_minute)
