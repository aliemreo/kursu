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
    MAIN_BENEFIT,
    MAIN_COST,
    MAX_LIMIT,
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


def test_no_metric_can_pass_its_bounds_in_the_longest_game() -> None:
    """The 0-100 range never cuts a change, so it takes nothing from a topic's stake (ADR 0010)."""
    for metric in METRICS:
        largest = sorted((config.max_delta.get(metric.id, 0) for config in CATALOG), reverse=True)
        reach = sum(largest[:SESSION_LIMIT])
        assert metric.min <= metric.initial - reach, metric.id
        assert metric.initial + reach <= metric.max, metric.id


def test_every_metric_is_at_stake_in_some_topic() -> None:
    named = {metric_id for config in CATALOG for metric_id in config.max_delta}

    assert named == {metric.id for metric in METRICS}


def test_every_topic_offers_its_metrics_as_benefit_and_cost_and_its_own_category() -> None:
    for config in CATALOG:
        by_id = {c.id: c for c in config.categories}
        assert list(by_id) == [MAIN_BENEFIT, MAIN_COST, "most_affected"], config.topic.id
        assert by_id[MAIN_BENEFIT].choices == tuple(config.max_delta), config.topic.id
        assert by_id[MAIN_COST].choices == tuple(config.max_delta), config.topic.id
        assert GENERAL_PUBLIC in by_id["most_affected"].choices, config.topic.id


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


UNUSED_BY_FIRST_TOPIC = next(m.id for m in METRICS if m.id not in CATALOG[0].max_delta)


def first_topic_changed(**changes) -> tuple:
    return (replace(CATALOG[0], **changes), *CATALOG[1:])


@pytest.mark.parametrize(
    ("catalog", "problem"),
    [
        pytest.param(CATALOG[:4], "5 are needed", id="too-few-topics"),
        pytest.param((*CATALOG, CATALOG[0]), "Topic ids repeat", id="repeated-topic"),
        pytest.param(first_topic_changed(max_delta={}), "names no metric", id="no-limit"),
        pytest.param(
            first_topic_changed(max_delta=CATALOG[0].max_delta | {"party_prestige": 0}),
            "unknown metrics ['party_prestige']",
            id="unknown-metric",
        ),
        pytest.param(
            first_topic_changed(max_delta={m.id: 0 for m in METRICS}),
            "positive",
            id="zero-limit",
        ),
        pytest.param(
            first_topic_changed(max_delta={METRICS[0].id: MAX_LIMIT + 1}),
            f"at most {MAX_LIMIT}",
            id="limit-above-the-largest",
        ),
        pytest.param(
            first_topic_changed(max_delta={METRICS[0].id: 10}),
            f"add up to {TOPIC_STAKE}",
            id="stake-too-small",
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
            first_topic_changed(neutral_deltas={UNUSED_BY_FIRST_TOPIC: 0}),
            "not in max_delta",
            id="neutral-delta-of-another-metric",
        ),
        pytest.param(
            first_topic_changed(
                neutral_deltas={m: limit + 1 for m, limit in CATALOG[0].max_delta.items()}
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
    picked = pick_topics(count, rng=random.Random(count))

    assert len(picked) == len(set(picked)) == count
    assert set(picked) <= set(content.TOPICS)


def test_the_same_seed_picks_the_same_topics() -> None:
    played = {topic_id: 1 for topic_id in list(content.TOPICS)[:4]}

    assert pick_topics(3, played, rng=random.Random(7)) == pick_topics(
        3, played, rng=random.Random(7)
    )


@pytest.mark.parametrize("seed", range(20))
def test_the_least_played_topics_come_first(seed: int) -> None:
    topic_ids = list(content.TOPICS)
    # Every topic played twice, except three played once and two never played.
    played = {topic_id: 2 for topic_id in topic_ids[5:]} | dict.fromkeys(topic_ids[2:5], 1)

    picked = pick_topics(4, played, rng=random.Random(seed))

    assert set(topic_ids[:2]) <= set(picked)
    assert len(set(picked) & set(topic_ids[2:5])) == 2


def test_topics_played_equally_often_come_in_random_order() -> None:
    picks = {tuple(pick_topics(2, rng=random.Random(seed))) for seed in range(30)}

    assert len(picks) > 10


def test_every_topic_comes_before_any_topic_comes_again() -> None:
    played = dict.fromkeys(content.TOPICS, 0)
    rng = random.Random(3)

    for _ in range(2 * len(content.TOPICS)):  # games of three sessions
        for topic_id in pick_topics(3, played, rng=rng):
            played[topic_id] += 1
        assert max(played.values()) - min(played.values()) <= 1


def test_session_range_follows_the_catalog(monkeypatch: pytest.MonkeyPatch) -> None:
    assert content.game_config().max_sessions == min(SESSION_LIMIT, len(content.TOPICS))

    monkeypatch.setattr(content, "TOPICS", dict(list(content.TOPICS.items())[:2]))

    assert content.game_config().max_sessions == 2


# Effects of each side (ADR 0023)


@pytest.mark.parametrize(
    ("effects", "problem"),
    [
        pytest.param({"for": {}}, "name the sides 'for' and 'against'", id="one-side"),
        pytest.param(
            {"for": {UNUSED_BY_FIRST_TOPIC: 1}, "against": {}},
            "for effects name a metric that is not in max_delta",
            id="metric-outside-the-topic",
        ),
        pytest.param(
            {"for": {}, "against": {"budget": -11}},
            "every against effect must be within max_delta",
            id="beyond-the-limit",
        ),
    ],
)
def test_effects_name_both_sides_and_stay_within_the_topics_limits(
    effects: dict, problem: str
) -> None:
    problems = validate_catalog(first_topic_changed(effects=effects), METRICS)

    assert any(problem in found for found in problems), problems


def test_every_motion_has_a_cost() -> None:
    for config in CATALOG:
        assert min(config.effects["for"].values()) < 0, config.topic.id


def test_every_metric_has_a_side_that_raises_it() -> None:
    """A metric that has fallen can be repaired by choosing sides."""
    for metric in METRICS:
        raised_by = [
            f"{config.topic.id}/{side}"
            for config in CATALOG
            for side in ("for", "against")
            if config.effect(side, metric.id) >= 2
        ]
        assert raised_by, metric.id


def test_neither_side_is_worth_more_to_the_country_on_average() -> None:
    """Rejecting a motion is not free, and adopting one is not either."""
    net = {
        side: sum(sum(config.effects[side].values()) for config in CATALOG) / len(CATALOG)
        for side in ("for", "against")
    }

    assert abs(net["for"] - net["against"]) <= 0.5, net
