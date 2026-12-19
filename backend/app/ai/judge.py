import time
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Protocol

from app.ai.opponent import TranscriptLine
from app.config import settings
from app.schemas import (
    CategoryChoice,
    Evidence,
    JudgeQualitative,
    JudgeQuantitative,
    MetricDelta,
    Side,
    Topic,
)


class JudgeUnavailable(Exception):
    """The model could not produce a report (down, timed out, unparseable output)."""


@dataclass(frozen=True)
class JudgeRequest:
    topic: Topic
    player_side: Side
    transcript: list[tuple[str, TranscriptLine]]  # (turn id, line)
    category_options: dict[str, tuple[str, ...]]  # category id -> allowed choice ids
    max_delta: dict[str, float]  # metric id -> largest allowed absolute change
    # Side -> metric id -> typical change when that side is adopted (content.TopicConfig.effects):
    # its sign is the only direction the metric may move in, and 0 means it must not move.
    effects: Mapping[Side, Mapping[str, float]] = field(default_factory=dict)
    # On a retry: why the game engine rejected the previous report of the same stage, so the
    # adapter can send a more constrained prompt. None on a first try.
    feedback: str | None = None

    @property
    def metric_ids(self) -> list[str]:
        return list(self.max_delta)

    def adopted_side(self, winner: str) -> Side:
        """The side whose policy is adopted when `winner` ("player" or "opponent") wins."""
        other: Side = "against" if self.player_side == "for" else "for"
        return self.player_side if winner == "player" else other

    def effect(self, side: Side, metric_id: str) -> float:
        return self.effects.get(side, {}).get(metric_id, 0)


class Judge(Protocol):
    model_name: str

    def qualitative(self, request: JudgeRequest) -> JudgeQualitative: ...

    def quantitative(
        self, request: JudgeRequest, qualitative: JudgeQualitative
    ) -> JudgeQuantitative: ...


class MockJudge:
    """Deterministic two-stage verdict: the side that wrote more words wins, and the opponent
    wins a tie narrowly. The adopted side's policy changes every metric by its typical effect,
    and the main benefit and cost are its largest rise and fall."""

    model_name = "mock-judge"

    def decide(self, request: JudgeRequest) -> tuple[str, str]:
        """The winner and the victory strength, from the words each side wrote."""
        words = {"player": 0, "opponent": 0}
        for _, line in request.transcript:
            words[line.speaker] += len(line.text.split())
        player, opponent = words["player"], words["opponent"]
        winner = "player" if player > opponent else "opponent"
        ratio = max(player, opponent) / max(1, min(player, opponent))
        return winner, "decisive" if ratio >= 2 else "clear" if ratio >= 1.3 else "narrow"

    def qualitative(self, request: JudgeRequest) -> JudgeQualitative:
        time.sleep(settings.mock_judge_stage_seconds)  # load tests: as long as a model stage
        winner, strength = self.decide(request)
        turn_id, line = max(
            ((tid, ln) for tid, ln in request.transcript if ln.speaker == "player"),
            key=lambda item: len(item[1].text),
        )
        adopted = request.adopted_side(winner)
        return JudgeQualitative(
            winner=winner,
            victory_strength=strength,
            narrative=f"Mock verdict on '{request.topic.title}': {winner} ({strength}).",
            categories=[
                CategoryChoice(
                    category_id=category_id,
                    choice_id=_mock_choice(request, adopted, category_id, choices),
                )
                for category_id, choices in request.category_options.items()
            ],
            evidence=[Evidence(turn_id=turn_id, quote=line.text[:120])],
        )

    def quantitative(
        self, request: JudgeRequest, qualitative: JudgeQualitative
    ) -> JudgeQuantitative:
        time.sleep(settings.mock_judge_stage_seconds)
        adopted = request.adopted_side(qualitative.winner)
        return JudgeQuantitative(
            metric_deltas=[
                MetricDelta(
                    metric_id=metric_id, delta=request.effect(adopted, metric_id), reason="mock"
                )
                for metric_id in request.metric_ids
            ]
        )


def _mock_choice(
    request: JudgeRequest, adopted: Side, category_id: str, choices: tuple[str, ...]
) -> str:
    """The main benefit is the adopted side's largest rise and the main cost its largest fall;
    any other category, and a side without such a metric, takes the first choice."""
    effect = {metric_id: request.effect(adopted, metric_id) for metric_id in choices}
    if category_id == "main_benefit" and max(effect.values(), default=0) > 0:
        return max(effect, key=effect.__getitem__)
    if category_id == "main_cost" and min(effect.values(), default=0) < 0:
        return min(effect, key=effect.__getitem__)
    return choices[0]
