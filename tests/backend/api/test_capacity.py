"""Admission control for requests that wait for a model (WBS-6.1, ADR 0025, NFR-11).

A full gate answers 503 SERVER_BUSY with Retry-After at once, changes no game state, and leaves
requests that call no model alone; every permit comes back, also after an error or a stream
that never started.
"""

import gc
import threading
import time
import uuid
from collections.abc import Callable, Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app import capacity
from app.errors import ApiError

Headers = dict[str, str]


@pytest.fixture
def small_gates(monkeypatch: pytest.MonkeyPatch) -> dict[str, capacity.Gate]:
    """Gates of one place with no queue, so a test can fill them by holding one permit."""
    gates = {kind: capacity.Gate(kind, 1, 0, 0) for kind in ("opponent", "judge", "answer")}
    for kind, gate in gates.items():
        monkeypatch.setattr(capacity, kind, gate)
    return gates


def session_of(client: TestClient, headers: Headers, game_id: str) -> dict[str, Any]:
    return client.get(f"/api/v1/games/{game_id}", headers=headers).json()["sessions"][0]


def play_to_the_end(client: TestClient, headers: Headers, game_id: str) -> None:
    path = f"/api/v1/games/{game_id}/sessions/1"
    while (status := session_of(client, headers, game_id)["status"]) in (
        "awaiting_player",
        "awaiting_opponent",
    ):
        if status == "awaiting_player":
            body = {"text": "Erişim herkes için kolaylaşır.", "client_turn_id": str(uuid.uuid4())}
            response = client.post(f"{path}/turns", json=body, headers=headers)
        else:
            response = client.post(f"{path}/opponent-turn", headers=headers)
        assert response.status_code == 201, response.text


def assert_busy(response) -> None:
    assert response.status_code == 503, response.text
    assert response.json()["code"] == "SERVER_BUSY"
    assert int(response.headers["Retry-After"]) >= 1


# The gate itself


def test_a_gate_admits_its_limit_queues_a_few_and_turns_the_rest_away() -> None:
    gate = capacity.Gate("test", limit=2, max_waiting=1, wait_seconds=2)
    first, second = gate.enter(), gate.enter()
    assert (gate.in_use, gate.waiting) == (2, 0)

    admitted: list[capacity.Permit] = []
    waiter = threading.Thread(target=lambda: admitted.append(gate.enter()))
    waiter.start()
    while gate.waiting == 0:
        time.sleep(0.01)
    # The queue holds one: the next request is turned away at once, not after the wait.
    started = time.monotonic()
    with pytest.raises(ApiError) as busy:
        gate.enter()
    assert time.monotonic() - started < 0.5
    assert busy.value.code == "SERVER_BUSY"
    assert busy.value.headers["Retry-After"] == "2"

    first.release()
    waiter.join(timeout=2)
    assert len(admitted) == 1 and gate.in_use == 2
    second.release()
    admitted[0].release()
    assert (gate.in_use, gate.waiting) == (0, 0)


def test_a_waiting_request_is_turned_away_when_no_place_frees_up() -> None:
    gate = capacity.Gate("test", limit=1, max_waiting=1, wait_seconds=0.1)
    held = gate.enter()
    with pytest.raises(ApiError):
        gate.enter()
    assert (gate.in_use, gate.waiting) == (1, 0)
    held.release()


def test_a_permit_is_released_once_and_after_an_error() -> None:
    gate = capacity.Gate("test", limit=1, max_waiting=0, wait_seconds=0)
    with pytest.raises(RuntimeError), gate.enter():
        raise RuntimeError("the model failed")
    assert gate.in_use == 0
    permit = gate.enter()
    permit.release()
    permit.release()  # a second release does not free a place that is not held
    assert gate.in_use == 0
    gate.enter().release()


def test_a_stream_dropped_before_it_started_gives_its_permit_back() -> None:
    gate = capacity.Gate("test", limit=1, max_waiting=0, wait_seconds=0)
    permit = gate.enter()

    def stream() -> Iterator[str]:
        try:
            yield "never sent"
        finally:
            permit.release()

    generator = stream()
    permit.release_with(generator)
    del generator  # never iterated, so its finally never runs
    gc.collect()
    assert gate.in_use == 0


# Through the API


def test_a_full_judge_gate_answers_busy_and_leaves_the_session_to_be_evaluated(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
    small_gates: dict[str, capacity.Gate],
) -> None:
    game = start_game()
    play_to_the_end(client, player, game["id"])
    path = f"/api/v1/games/{game['id']}/sessions/1/evaluation"

    held = small_gates["judge"].enter()
    assert_busy(client.post(path, headers=player))
    assert session_of(client, player, game["id"])["status"] == "awaiting_evaluation"
    # Requests that call no model are not held up by a full gate.
    assert client.get("/api/v1/games", headers=player).status_code == 200
    assert client.get("/api/v1/leaderboard", headers=player).status_code == 200

    held.release()
    assert client.post(path, headers=player).status_code == 200
    assert small_gates["judge"].in_use == 0


def test_a_full_opponent_gate_answers_busy_and_keeps_the_player_turn(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
    small_gates: dict[str, capacity.Gate],
) -> None:
    game = start_game()
    path = f"/api/v1/games/{game['id']}/sessions/1"
    held = small_gates["opponent"].enter()
    body = {"text": "Ulaşım ucuzlar.", "client_turn_id": str(uuid.uuid4())}
    turn = client.post(f"{path}/turns", json=body, headers=player)
    assert_busy(turn)
    # The player's turn was committed before the gate: it is kept, the reply is pending.
    session = session_of(client, player, game["id"])
    assert session["status"] == "awaiting_opponent"
    assert [t["speaker"] for t in session["turns"]] == ["player"]

    assert_busy(client.post(f"{path}/opponent-turn", headers=player))
    assert_busy(client.post(f"{path}/opponent-turn/stream", headers=player))

    held.release()
    assert client.post(f"{path}/opponent-turn", headers=player).status_code == 201
    assert small_gates["opponent"].in_use == 0


def test_a_stream_gives_its_permit_back_when_it_ends(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
    small_gates: dict[str, capacity.Gate],
) -> None:
    game = start_game()
    path = f"/api/v1/games/{game['id']}/sessions/1"
    body = {
        "text": "Ulaşım ucuzlar.",
        "client_turn_id": str(uuid.uuid4()),
        "opponent_reply": "deferred",
    }
    assert client.post(f"{path}/turns", json=body, headers=player).status_code == 201
    response = client.post(f"{path}/opponent-turn/stream", headers=player)
    assert response.status_code == 200
    assert "event: done" in response.text
    assert small_gates["opponent"].in_use == 0
