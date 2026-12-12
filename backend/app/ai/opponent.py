import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Protocol

from app.schemas import Citation, Side, Speaker, Topic


class OpponentUnavailable(Exception):
    """The model could not produce a reply (down, timed out, invalid output).

    Adapters raise it instead of their own errors, and give up after
    settings.ai_timeout_seconds; the game engine then retries or reports the failure.
    """


@dataclass(frozen=True)
class TranscriptLine:
    speaker: Speaker
    text: str


@dataclass(frozen=True)
class OpponentRequest:
    topic: Topic
    side: Side  # the side the opponent defends
    # Every turn so far, oldest first; empty for the opening when the opponent speaks first.
    transcript: list[TranscriptLine]
    round_no: int  # the opponent's turn number in this session, from 1
    max_rounds: int


@dataclass(frozen=True)
class OpponentReply:
    text: str
    citations: list[Citation] = field(default_factory=list)


class Opponent(Protocol):
    def reply(self, request: OpponentRequest) -> OpponentReply: ...


class StreamingOpponent(Opponent, Protocol):
    """An opponent that can also send its reply as it is written (ADR 0009)."""

    def stream(self, request: OpponentRequest) -> Iterator[str | OpponentReply]:
        """Pieces of the reply's text, then the final reply, whose text counts (it may differ
        from the pieces). Raises OpponentUnavailable like reply()."""
        ...


class MockOpponent:
    """Deterministic replies for development and tests; no model needed."""

    def stream(self, request: OpponentRequest) -> Iterator[str | OpponentReply]:
        """The mock reply word by word, so streaming works without a model."""
        reply = self.reply(request)
        yield from re.findall(r"\S+\s*", reply.text)
        yield reply

    def reply(self, request: OpponentRequest) -> OpponentReply:
        position = getattr(request.topic.positions, "for_" if request.side == "for" else "against")
        closing = " Son sözüm budur." if request.round_no == request.max_rounds else ""
        if not request.transcript:
            return OpponentReply(text=f"Açılış konuşmamda şunu savunuyorum: {position}{closing}")
        player_words = request.transcript[-1].text.split()
        quoted = " ".join(player_words[:8]) + ("…" if len(player_words) > 8 else "")
        return OpponentReply(
            text=(
                f"Sayın konuşmacı \"{quoted}\" diyor, ancak bu görüşe katılmıyorum. "
                f"{position} {request.round_no}. turda bu nedenle karşı görüşümü koruyorum."
                f"{closing}"
            )
        )
