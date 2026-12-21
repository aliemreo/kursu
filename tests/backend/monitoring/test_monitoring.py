"""The in-memory counters behind the admin page (app/monitoring.py, ADR 0026)."""

import uuid

from app import monitoring
from app.monitoring import (
    SAMPLES_PER_MINUTE,
    WINDOW_MINUTES,
    Recorder,
    SeenUsers,
    percentile_ms,
    request_kind,
)


class Clock:
    def __init__(self, now: float = 1_000_000.0) -> None:
        self.now = now

    def __call__(self) -> float:
        return self.now


def test_percentiles_use_the_nearest_rank_in_milliseconds() -> None:
    times = [n / 1000 for n in range(1, 101)]  # 1 ms ... 100 ms
    assert percentile_ms(times, 50) == 50
    assert percentile_ms(times, 95) == 95
    assert percentile_ms(times, 99) == 99
    assert percentile_ms([0.2], 95) == 200
    assert percentile_ms([], 95) is None


def test_recorder_counts_outcomes_per_key() -> None:
    recorder = Recorder(Clock())
    recorder.record(("ordinary", "GET", "/games"), 0.01)
    recorder.record(("ordinary", "GET", "/games"), 0.03, "error")
    recorder.record(("ordinary", "GET", "/games"), 0.02, "client_error")
    recorder.record(("model", "POST", "/research/answer"), 2.0)

    totals = recorder.totals()

    games = totals[("ordinary", "GET", "/games")]
    assert (games.count, games.errors, games.client_errors) == (3, 1, 1)
    assert games.percentile_ms(50) == 20
    assert totals[("model", "POST", "/research/answer")].count == 1


def test_recorder_forgets_minutes_older_than_the_window() -> None:
    clock = Clock()
    recorder = Recorder(clock)
    recorder.record(("ordinary", "GET", "/old"), 0.01)
    clock.now += 60 * (WINDOW_MINUTES - 1)
    recorder.record(("ordinary", "GET", "/new"), 0.01)
    assert set(recorder.totals()) == {("ordinary", "GET", "/old"), ("ordinary", "GET", "/new")}

    clock.now += 60
    assert set(recorder.totals()) == {("ordinary", "GET", "/new")}


def test_recorder_keeps_exact_counts_but_bounded_samples() -> None:
    recorder = Recorder(Clock())
    for _ in range(SAMPLES_PER_MINUTE * 3):
        recorder.record(("ordinary", "GET", "/games"), 0.01)

    stats = recorder.totals()[("ordinary", "GET", "/games")]
    assert stats.count == SAMPLES_PER_MINUTE * 3
    assert len(stats.samples) == SAMPLES_PER_MINUTE


def test_per_minute_adds_up_the_selected_keys_oldest_first() -> None:
    clock = Clock(60 * 1000)
    recorder = Recorder(clock)
    recorder.record(("ordinary", "GET", "/games"), 0.01)
    recorder.record(("model", "POST", "/x"), 5.0, "error")
    clock.now += 120
    recorder.record(("ordinary", "GET", "/games"), 0.02)

    everything = recorder.per_minute()
    ordinary = recorder.per_minute(lambda key: key[0] == "ordinary")

    assert [stats.count for _, stats in everything] == [2, 1]
    assert [stats.errors for _, stats in everything] == [1, 0]
    assert everything[0][0] < everything[1][0]
    assert [stats.percentile_ms(95) for _, stats in ordinary] == [10, 20]


def test_online_counts_players_seen_in_the_last_minutes() -> None:
    clock = Clock()
    users = SeenUsers(clock)
    first, second = uuid.uuid4(), uuid.uuid4()
    users.seen(first)
    clock.now += 4 * 60
    users.seen(second)
    users.seen(second)
    assert users.online(5) == 2

    clock.now += 2 * 60
    assert users.online(5) == 1


def test_requests_are_grouped_by_kind() -> None:
    assert request_kind("/games") == "ordinary"
    assert request_kind("/auth/login") == "ordinary"
    assert request_kind("/games/{game_id}/sessions/{session_no}/opponent-turn/stream") == "model"
    assert request_kind("/games/{game_id}/sessions/{session_no}/evaluation") == "model"
    assert request_kind("/research/answer") == "model"
    assert request_kind("/research/search") == "search"
    assert request_kind("/admin/stats") == "admin"


def test_server_stats_never_fail_and_have_every_field() -> None:
    stats = monitoring.server_stats()
    assert stats["cpu_count"] >= 1
    assert stats["disk_total_gb"] > 0
    # Only Linux has /proc; elsewhere the fields are there and None.
    assert {"load_1m", "memory_available_mb", "cpu_percent", "process_memory_mb"} <= set(stats)
