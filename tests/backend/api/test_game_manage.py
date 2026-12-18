"""Naming a game and deleting an unfinished one (WBS-3.3, ADR 0024)."""

import uuid
from collections.abc import Callable
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app import models

Headers = dict[str, str]


def rename(client: TestClient, headers: Headers, game_id: str, name: str | None):
    return client.patch(f"/api/v1/games/{game_id}", json={"name": name}, headers=headers)


def delete(client: TestClient, headers: Headers, game_id: str):
    return client.delete(f"/api/v1/games/{game_id}", headers=headers)


def finish(client: TestClient, headers: Headers, game: dict[str, Any]) -> None:
    """Debate and evaluate the only session of a one-session game whose side is chosen."""
    path = f"/api/v1/games/{game['id']}/sessions/1"
    for _ in range(game["sessions"][0]["max_rounds"]):
        body = {"text": "Eğitime erişim artar.", "client_turn_id": str(uuid.uuid4())}
        assert client.post(f"{path}/turns", json=body, headers=headers).status_code == 201
    assert client.post(f"{path}/evaluation", headers=headers).status_code == 200


def count(db_session: Session, model: type) -> int:
    return db_session.scalar(select(func.count()).select_from(model))


# Naming a game


def test_a_new_game_has_no_name(start_game: Callable[..., dict[str, Any]]) -> None:
    assert start_game()["name"] is None


def test_name_a_game(
    client: TestClient, player: Headers, start_game: Callable[..., dict[str, Any]]
) -> None:
    game = start_game()

    response = rename(client, player, game["id"], "  Eğitim gecesi  ")

    assert response.status_code == 200, response.text
    assert response.json()["name"] == "Eğitim gecesi"
    assert client.get(f"/api/v1/games/{game['id']}", headers=player).json()["name"] == (
        "Eğitim gecesi"
    )
    [summary] = client.get("/api/v1/games", headers=player).json()
    assert summary["name"] == "Eğitim gecesi"


def test_name_a_finished_game(
    client: TestClient, player: Headers, start_game: Callable[..., dict[str, Any]]
) -> None:
    game = start_game()
    finish(client, player, game)

    response = rename(client, player, game["id"], "İlk zafer")

    assert response.status_code == 200
    assert response.json()["status"] == "finished"
    assert response.json()["name"] == "İlk zafer"


@pytest.mark.parametrize("empty", [None, "", "   "])
def test_an_empty_name_removes_the_name(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
    empty: str | None,
) -> None:
    game = start_game()
    rename(client, player, game["id"], "Bir ad")

    response = rename(client, player, game["id"], empty)

    assert response.status_code == 200
    assert response.json()["name"] is None


def test_a_name_is_at_most_60_characters(
    client: TestClient, player: Headers, start_game: Callable[..., dict[str, Any]]
) -> None:
    game = start_game()

    assert rename(client, player, game["id"], "a" * 60).status_code == 200
    assert rename(client, player, game["id"], "a" * 61).status_code == 422
    # Counted after the whitespace around it is removed.
    assert rename(client, player, game["id"], f" {'b' * 60} ").status_code == 200


def test_another_players_game_cannot_be_named(
    client: TestClient,
    register: Callable[[str], Headers],
    start_game: Callable[..., dict[str, Any]],
) -> None:
    game = start_game()
    other = register("baskasi")

    response = rename(client, other, game["id"], "Benim")

    assert response.status_code == 404
    assert response.json()["code"] == "GAME_NOT_FOUND"


# Deleting a game


def test_delete_an_unfinished_game(
    client: TestClient,
    db_session: Session,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
) -> None:
    game = start_game(session_count=2)
    path = f"/api/v1/games/{game['id']}/sessions/1/turns"
    body = {"text": "Eğitime erişim artar.", "client_turn_id": str(uuid.uuid4())}
    assert client.post(path, json=body, headers=player).status_code == 201

    response = delete(client, player, game["id"])

    assert response.status_code == 204
    assert client.get(f"/api/v1/games/{game['id']}", headers=player).status_code == 404
    assert client.get("/api/v1/games", headers=player).json() == []
    assert count(db_session, models.Game) == 0
    assert count(db_session, models.DebateSession) == 0
    assert count(db_session, models.Turn) == 0


def test_a_finished_game_cannot_be_deleted(
    client: TestClient,
    db_session: Session,
    player: Headers,
    start_game: Callable[..., dict[str, Any]],
) -> None:
    game = start_game()
    finish(client, player, game)

    response = delete(client, player, game["id"])

    assert response.status_code == 409
    assert response.json()["code"] == "GAME_FINISHED"
    assert count(db_session, models.Game) == 1
    assert count(db_session, models.Verdict) == 1


def test_another_players_game_cannot_be_deleted(
    client: TestClient,
    db_session: Session,
    register: Callable[[str], Headers],
    start_game: Callable[..., dict[str, Any]],
) -> None:
    game = start_game()
    other = register("baskasi")

    response = delete(client, other, game["id"])

    assert response.status_code == 404
    assert count(db_session, models.Game) == 1


def test_a_deleted_game_answers_404_to_a_late_turn(
    client: TestClient, player: Headers, start_game: Callable[..., dict[str, Any]]
) -> None:
    game = start_game()
    assert delete(client, player, game["id"]).status_code == 204

    body = {"text": "Geç gelen tur.", "client_turn_id": str(uuid.uuid4())}
    response = client.post(
        f"/api/v1/games/{game['id']}/sessions/1/turns", json=body, headers=player
    )

    assert response.status_code == 404


def test_naming_and_deleting_need_a_login(
    client: TestClient, start_game: Callable[..., dict[str, Any]]
) -> None:
    game = start_game()

    assert rename(client, {}, game["id"], "Ad").status_code == 401
    assert delete(client, {}, game["id"]).status_code == 401
