"""The admin page's statistics (GET /admin/stats, contract 0.12.0, ADR 0026)."""

import uuid
from collections.abc import Callable, Iterator

import pytest
from fastapi.testclient import TestClient

from app import monitoring
from app.api import events
from app.config import settings

Headers = dict[str, str]
STATS = "/api/v1/admin/stats"
TURNS = "/games/{game_id}/sessions/{session_no}/turns"
STREAM = "/games/{game_id}/sessions/{session_no}/opponent-turn/stream"


@pytest.fixture(autouse=True)
def fresh_counters(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    for recorder in (monitoring.traffic, monitoring.models, monitoring.users):
        recorder.reset()
    events.limiter.reset()
    monkeypatch.setattr(settings, "admin_emails", " Yonetici@Example.com , other@example.com")
    yield
    for recorder in (monitoring.traffic, monitoring.models, monitoring.users):
        recorder.reset()


@pytest.fixture
def admin(register: Callable[[str], Headers]) -> Headers:
    return register("yonetici")


def play_a_turn(client: TestClient, headers: Headers, game_id: str, reply: str = "inline"):
    body = {"text": "Ulaşım ucuzlar.", "client_turn_id": str(uuid.uuid4()), "opponent_reply": reply}
    response = client.post(f"/api/v1/games/{game_id}/sessions/1/turns", json=body, headers=headers)
    assert response.status_code in (200, 201), response.text
    return response


def test_anyone_but_an_admin_gets_the_404_of_an_unknown_path(
    client: TestClient, player: Headers
) -> None:
    unknown = client.get("/api/v1/no-such-path")
    assert unknown.status_code == 404

    for headers in ({}, player, {"Authorization": "Bearer not-a-token"}):
        response = client.get(STATS, headers=headers)
        assert response.status_code == 404
        assert response.json() == unknown.json()


def test_is_admin_follows_the_setting_whatever_the_case(
    client: TestClient, admin: Headers, player: Headers
) -> None:
    assert client.get("/api/v1/auth/me", headers=admin).json()["is_admin"] is True
    assert client.get("/api/v1/auth/me", headers=player).json()["is_admin"] is False


def test_admin_sees_players_games_requests_and_the_server(
    client: TestClient, admin: Headers, player: Headers, start_game
) -> None:
    game = start_game()
    play_a_turn(client, player, game["id"])

    response = client.get(STATS, headers=admin)

    assert response.status_code == 200, response.text
    stats = response.json()
    assert stats["window_minutes"] == monitoring.WINDOW_MINUTES
    assert stats["users"]["online"] == 2  # the player and the admin
    assert stats["users"]["playing"] == 1
    assert stats["users"]["total"] == stats["users"]["verified"] == 2
    assert stats["games"]["started_24h"] == 1
    assert stats["games"]["active_1h"] == 1
    assert stats["games"]["top_topics"][0]["sessions"] == 1
    assert stats["funnel"] == {
        "registered": 2,
        "verified": 2,
        "started_game": 1,
        "got_verdict": 0,
        "finished_game": 0,
    }

    routes = {(r["method"], r["route"]): r for r in stats["requests"]["routes"]}
    turn = routes[("POST", TURNS)]
    assert turn["kind"] == "ordinary"
    assert turn["count"] == 1
    assert turn["p95_ms"] is not None
    assert stats["requests"]["ordinary"]["count"] >= 1
    assert stats["requests"]["per_minute"]
    # The opponent answered inline: one try, counted with its time.
    opponent = {m["kind"]: m for m in stats["models"]}["opponent"]
    assert (opponent["count"], opponent["failures"]) == (1, 0)

    assert {g["kind"] for g in stats["capacity"]} >= {"opponent", "judge", "answer", "password"}
    assert stats["database"]["dialect"] == "sqlite"
    assert stats["database"]["connections"] is None
    assert stats["server"]["cpu_count"] >= 1


def test_the_admin_page_does_not_count_its_own_requests_as_ordinary(
    client: TestClient, admin: Headers
) -> None:
    client.get(STATS, headers=admin)
    stats = client.get(STATS, headers=admin).json()

    routes = {(r["method"], r["route"]): r for r in stats["requests"]["routes"]}
    assert routes[("GET", "/admin/stats")]["kind"] == "admin"
    ordinary_routes = [r for r in stats["requests"]["routes"] if r["kind"] == "ordinary"]
    assert stats["requests"]["ordinary"]["count"] == sum(r["count"] for r in ordinary_routes)


def test_a_streamed_reply_is_timed_as_a_model_request(
    client: TestClient, player: Headers, start_game
) -> None:
    game = start_game()
    play_a_turn(client, player, game["id"], reply="deferred")

    response = client.post(
        f"/api/v1/games/{game['id']}/sessions/1/opponent-turn/stream", headers=player
    )
    assert response.status_code == 200
    assert "event: done" in response.text

    stream = monitoring.traffic.totals()[("model", "POST", STREAM)]
    assert (stream.count, stream.errors) == (1, 0)


def test_unknown_paths_are_counted_without_their_url(client: TestClient) -> None:
    client.get(f"/api/v1/games-{uuid.uuid4()}")
    assert monitoring.traffic.totals()[("ordinary", "GET", monitoring.UNMATCHED)].count == 1


def test_busy_answers_are_counted_per_gate(
    client: TestClient, admin: Headers, monkeypatch: pytest.MonkeyPatch
) -> None:
    from app import capacity

    gate = capacity.Gate("test", limit=1, max_waiting=0, wait_seconds=0)
    try:
        held = gate.enter()
        with pytest.raises(Exception):  # noqa: B017 - the ApiError of a full gate
            gate.enter()
        held.release()
        assert gate.busy == 1
        stats = client.get(STATS, headers=admin).json()
        assert {
            "kind": "test",
            "limit": 1,
            "max_waiting": 0,
            "in_use": 0,
            "waiting": 0,
            "busy": 1,
        } in stats["capacity"]
    finally:
        capacity.GATES.remove(gate)
