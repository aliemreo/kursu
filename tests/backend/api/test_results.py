"""Game results and the global leaderboard (WBS-3.3; FR-14, FR-15, UC-07, UC-08)."""

import uuid
from collections.abc import Callable

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models
from app.content import GAME_METRICS

Headers = dict[str, str]


def play_to_the_end(client: TestClient, headers: Headers, game_id: str, sessions: int) -> None:
    """Debate and evaluate every session, choosing the `for` side."""
    for session_no in range(1, sessions + 1):
        path = f"/api/v1/games/{game_id}/sessions/{session_no}"
        game = client.get(f"/api/v1/games/{game_id}", headers=headers).json()
        if game["sessions"][session_no - 1]["status"] == "choosing_side":
            client.post(f"{path}/side", json={"side": "for"}, headers=headers)
        for _ in range(game["sessions"][session_no - 1]["max_rounds"]):
            body = {"text": "Eğitime erişim artar.", "client_turn_id": str(uuid.uuid4())}
            assert client.post(f"{path}/turns", json=body, headers=headers).status_code == 201
        assert client.post(f"{path}/evaluation", headers=headers).status_code == 200


def results(client: TestClient, headers: Headers, game_id: str):
    return client.get(f"/api/v1/games/{game_id}/results", headers=headers)


def leaderboard(client: TestClient, headers: Headers | None = None, **params):
    return client.get("/api/v1/leaderboard", headers=headers or {}, params=params)


@pytest.fixture
def finished_game(db_session: Session) -> Callable[[str, float], None]:
    """Stores a finished game with the given final score for a registered username."""

    def finished_game(username: str, score: float | None, status: str = "finished") -> None:
        owner = db_session.scalar(select(models.User).where(models.User.username == username))
        db_session.add(
            models.Game(
                owner_id=owner.id,
                status=status,
                current_session=1,
                catalog_version="test",
                metrics={m.id: m.initial for m in GAME_METRICS},
                final_score=score,
            )
        )
        db_session.commit()

    return finished_game


# Results of a game (FR-14, UC-07)


def test_results_summarise_every_session_of_a_finished_game(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(2, side="for")["id"]
    play_to_the_end(client, player, game_id, 2)

    response = results(client, player, game_id)

    assert response.status_code == 200
    body = response.json()
    game = client.get(f"/api/v1/games/{game_id}", headers=player).json()
    assert body["game_id"] == game_id
    assert body["final_score"] == game["final_score"]
    assert body["final_metrics"] == game["metrics"]
    assert body["finished_at"] == game["finished_at"]
    assert [s["session_no"] for s in body["sessions"]] == [1, 2]
    for result, session in zip(body["sessions"], game["sessions"], strict=True):
        verdict = client.get(
            f"/api/v1/games/{game_id}/sessions/{session['session_no']}/verdict", headers=player
        ).json()
        assert result == {
            "session_no": session["session_no"],
            "topic_title": session["topic"]["title"],
            "player_side": "for",
            "winner": verdict["qualitative"]["winner"],
            "victory_strength": verdict["qualitative"]["victory_strength"],
            "result_kind": verdict["result_kind"],
            "adopted_side": verdict["adopted_side"],
            "metric_changes": verdict["metric_changes"],
        }


def test_an_unfinished_game_has_no_results_yet(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="for")["id"]

    response = results(client, player, game_id)

    assert (response.status_code, response.json()["code"]) == (409, "GAME_NOT_FINISHED")


def test_only_the_owner_sees_the_results(
    client: TestClient,
    player: Headers,
    register: Callable[[str], Headers],
    start_game: Callable[..., dict],
) -> None:
    game_id = start_game(side="for")["id"]
    play_to_the_end(client, player, game_id, 1)
    stranger = register("yabanci")

    assert results(client, stranger, game_id).json()["code"] == "GAME_NOT_FOUND"
    assert results(client, {}, game_id).status_code == 401


# Leaderboard (FR-15, UC-08)


def test_the_leaderboard_is_public_and_empty_without_finished_games(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    start_game(side="for")

    anonymous = leaderboard(client)
    own = leaderboard(client, player)

    assert anonymous.status_code == own.status_code == 200
    assert anonymous.json() == own.json() == {"entries": [], "me": None}


def test_a_finished_game_puts_its_player_on_the_leaderboard(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="for")["id"]
    play_to_the_end(client, player, game_id, 1)
    score = client.get(f"/api/v1/games/{game_id}", headers=player).json()["final_score"]

    body = leaderboard(client, player).json()

    entry = {"rank": 1, "username": "oyuncu", "best_score": score}
    assert body == {"entries": [entry], "me": entry}


def test_each_player_is_ranked_by_their_best_finished_game(
    client: TestClient,
    register: Callable[[str], Headers],
    finished_game: Callable[..., None],
) -> None:
    for username in ("ayse", "burak"):
        register(username)
    finished_game("ayse", 40)
    finished_game("burak", 55)
    # A better game raises the score, a worse one leaves it; unfinished games do not count.
    finished_game("ayse", 70)
    finished_game("ayse", 60)
    finished_game("burak", None, status="active")

    entries = leaderboard(client).json()["entries"]

    assert entries == [
        {"rank": 1, "username": "ayse", "best_score": 70},
        {"rank": 2, "username": "burak", "best_score": 55},
    ]


def test_equal_scores_share_a_rank_and_are_listed_by_username(
    client: TestClient,
    register: Callable[[str], Headers],
    finished_game: Callable[..., None],
) -> None:
    for username, score in (("zeynep", 80), ("ali", 80), ("can", 50)):
        register(username)
        finished_game(username, score)

    entries = leaderboard(client).json()["entries"]

    assert [(e["rank"], e["username"]) for e in entries] == [(1, "ali"), (1, "zeynep"), (3, "can")]


def test_the_own_entry_is_shown_even_outside_the_limit(
    client: TestClient,
    register: Callable[[str], Headers],
    finished_game: Callable[..., None],
) -> None:
    headers = {}
    for username, score in (("ayse", 90), ("burak", 80), ("cem", 70)):
        headers[username] = register(username)
        finished_game(username, score)

    body = leaderboard(client, headers["cem"], limit=2).json()

    assert [e["username"] for e in body["entries"]] == ["ayse", "burak"]
    assert body["me"] == {"rank": 3, "username": "cem", "best_score": 70}


def test_entries_show_only_rank_username_and_score(
    client: TestClient, register: Callable[[str], Headers], finished_game: Callable[..., None]
) -> None:
    register("ayse")
    finished_game("ayse", 50)

    (entry,) = leaderboard(client).json()["entries"]

    assert set(entry) == {"rank", "username", "best_score"}


def test_a_player_without_a_finished_game_has_no_own_entry(
    client: TestClient,
    player: Headers,
    register: Callable[[str], Headers],
    finished_game: Callable[..., None],
) -> None:
    register("ayse")
    finished_game("ayse", 50)

    body = leaderboard(client, player).json()

    assert (len(body["entries"]), body["me"]) == (1, None)


def test_an_invalid_or_outdated_token_still_shows_the_public_leaderboard(
    client: TestClient,
    player: Headers,
    register: Callable[[str], Headers],
    finished_game: Callable[..., None],
) -> None:
    register("ayse")
    finished_game("ayse", 50)
    assert client.post("/api/v1/auth/logout", headers=player).status_code == 204

    for headers in (player, {"Authorization": "Bearer not-a-token"}):
        response = leaderboard(client, headers)
        assert response.status_code == 200
        assert (len(response.json()["entries"]), response.json()["me"]) == (1, None)


@pytest.mark.parametrize("limit", [0, 101, "many"])
def test_the_limit_must_be_between_1_and_100(client: TestClient, limit) -> None:
    assert leaderboard(client, limit=limit).status_code == 422
