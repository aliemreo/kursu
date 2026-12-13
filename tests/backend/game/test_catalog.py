"""The topic catalog, its validator and topic assignment (FR-04, FR-17), without the API."""

import random
import re
from dataclasses import replace
from pathlib import Path

import pytest

from app import content
from app.content import (
    CATALOG,
    GENERAL_PUBLIC,
    GLOBAL_CATEGORIES,
    METRICS,
    OTHER_CHOICE,
    SESSION_LIMIT,
    TOPIC_STAKE,
    Category,
    pick_topics,
    validate_catalog,
)
from app.schemas import Positions

LABELS = Path(__file__).resolve().parents[3] / "frontend" / "src" / "lib" / "labels.ts"


def test_catalog_is_valid() -> None:
    assert validate_catalog(CATALOG, METRICS) == []


def test_every_topic_puts_the_same_total_at_stake() -> None:
    assert {sum(config.max_delta.values()) for config in CATALOG} == {TOPIC_STAKE}


def test_no_metric_can_reach_its_bounds_in_three_sessions() -> None:
    """Up to three sessions the best possible score is the same for every draw (ADR 0010).
    Longer games can reach a bound, and the 0-100 range then cuts part of the stake."""
    for metric in METRICS:
        largest = sorted((config.max_delta[metric.id] for config in CATALOG), reverse=True)
        reach = sum(largest[:3])
        assert metric.min <= metric.initial - reach, metric.id
        assert metric.initial + reach <= metric.max, metric.id


def test_every_topic_offers_the_global_categories_and_its_own() -> None:
    for config in CATALOG:
        own = [c for c in config.categories if c not in GLOBAL_CATEGORIES]
        assert set(GLOBAL_CATEGORIES) <= set(config.categories), config.topic.id
        assert [c.id for c in own] == ["most_affected"], config.topic.id
        assert GENERAL_PUBLIC in own[0].choices, config.topic.id


def frontend_labels(name: str) -> set[str]:
    """The keys of one label table in frontend/src/lib/labels.ts."""
    source = LABELS.read_text(encoding="utf-8")
    table = re.search(rf"export const {name}[^=]*= \{{(.*?)\n\}};", source, re.S)
    assert table, f"{name} not found in {LABELS}"
    return set(re.findall(r"^\s+(\w+):", table.group(1), re.M))


def test_every_category_and_choice_has_a_turkish_label_in_the_frontend() -> None:
    categories = {c.id for config in CATALOG for c in config.categories}
    choices = {choice for config in CATALOG for c in config.categories for choice in c.choices}

    assert categories - frontend_labels("CATEGORY_LABELS") == set()
    assert (choices | {OTHER_CHOICE}) - frontend_labels("CHOICE_LABELS") == set()


def first_topic_changed(**changes) -> tuple:
    return (replace(CATALOG[0], **changes), *CATALOG[1:])


@pytest.mark.parametrize(
    ("catalog", "problem"),
    [
        pytest.param(CATALOG[:4], "5 are needed", id="too-few-topics"),
        pytest.param((*CATALOG, CATALOG[0]), "Topic ids repeat", id="repeated-topic"),
        pytest.param(
            first_topic_changed(max_delta={METRICS[0].id: 10}), "max_delta", id="missing-limit"
        ),
        pytest.param(
            first_topic_changed(max_delta={m.id: 0 for m in METRICS}),
            "positive",
            id="zero-limit",
        ),
        pytest.param(
            first_topic_changed(
                topic=CATALOG[0].topic.model_copy(
                    update={"positions": Positions(for_="Evet", against=" ")}
                )
            ),
            "position is empty",
            id="empty-position",
        ),
        pytest.param(first_topic_changed(categories=()), "no outcome categories", id="no-category"),
        pytest.param(
            first_topic_changed(categories=(Category("c", "C", ("a",)),) * 2),
            "category ids repeat",
            id="repeated-category",
        ),
        pytest.param(
            first_topic_changed(categories=(Category("c", "C", ("a", OTHER_CHOICE)),)),
            "reserved",
            id="reserved-choice",
        ),
        pytest.param(
            first_topic_changed(unknown_claim_rule="ignore"),
            "unknown_claim_rule",
            id="unknown-claim-rule",
        ),
        pytest.param(
            first_topic_changed(neutral_deltas={METRICS[0].id: 0}),
            "neutral_deltas",
            id="missing-neutral-delta",
        ),
        pytest.param(
            first_topic_changed(
                neutral_deltas={m.id: CATALOG[0].max_delta[m.id] + 1 for m in METRICS}
            ),
            "within max_delta",
            id="neutral-delta-beyond-limit",
        ),
    ],
)
def test_validator_reports_broken_catalogs(catalog: tuple, problem: str) -> None:
    problems = validate_catalog(catalog, METRICS)

    assert any(problem in p for p in problems), problems


@pytest.mark.parametrize("count", range(1, len(CATALOG) + 1))
def test_picked_topics_never_repeat_and_come_from_the_catalog(count: int) -> None:
    picked = pick_topics(count, random.Random(count))

    assert len(picked) == len(set(picked)) == count
    assert set(picked) <= set(content.TOPICS)


def test_the_same_seed_picks_the_same_topics() -> None:
    assert pick_topics(3, random.Random(7)) == pick_topics(3, random.Random(7))


def test_session_range_follows_the_catalog(monkeypatch: pytest.MonkeyPatch) -> None:
    assert content.game_config().max_sessions == min(SESSION_LIMIT, len(content.TOPICS))

    monkeypatch.setattr(content, "TOPICS", dict(list(content.TOPICS.items())[:2]))

    assert content.game_config().max_sessions == 2
