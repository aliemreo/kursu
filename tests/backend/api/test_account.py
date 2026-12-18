"""Account management from the profile: change the username, delete the account (WBS-2.2,
ADR 0024)."""

import secrets
import uuid
from collections.abc import Callable

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app import models

# Generated per run so that no password-like literal is committed (secret scanners flag them).
PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"

Headers = dict[str, str]


@pytest.fixture
def account(client: TestClient, verify: Callable[[str], None]) -> Callable[[str], Headers]:
    """Registers a verified account, logs it in and returns its authorization header."""

    def account(username: str) -> Headers:
        email = f"{username}@example.com"
        response = client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": PASSWORD, "username": username},
        )
        assert response.status_code == 201, response.text
        verify(email)
        response = client.post("/api/v1/auth/login", json={"email": email, "password": PASSWORD})
        return {"Authorization": f"Bearer {response.json()['access_token']}"}

    return account


def rename(client: TestClient, headers: Headers, username: str):
    return client.patch("/api/v1/auth/me", json={"username": username}, headers=headers)


def delete(client: TestClient, headers: Headers, password: str = PASSWORD):
    return client.post("/api/v1/auth/delete-account", json={"password": password}, headers=headers)


def play_a_game(client: TestClient, headers: Headers) -> str:
    """A finished one-session game, so the account has turns, a verdict and a leaderboard
    place."""
    game = client.post("/api/v1/games", json={"session_count": 1}, headers=headers).json()
    path = f"/api/v1/games/{game['id']}/sessions/1"
    assert client.post(f"{path}/side", json={"side": "for"}, headers=headers).status_code == 200
    for _ in range(game["sessions"][0]["max_rounds"]):
        body = {"text": "Eğitime erişim artar.", "client_turn_id": str(uuid.uuid4())}
        assert client.post(f"{path}/turns", json=body, headers=headers).status_code == 201
    assert client.post(f"{path}/evaluation", headers=headers).status_code == 200
    return game["id"]


def leaderboard_names(client: TestClient) -> list[str]:
    return [e["username"] for e in client.get("/api/v1/leaderboard").json()["entries"]]


# Changing the username


def test_change_username(client: TestClient, account: Callable[[str], Headers]) -> None:
    headers = account("oyuncu")

    response = rename(client, headers, "Yeni.Ad")

    assert response.status_code == 200, response.text
    # Stored in lowercase, as at registration.
    assert response.json()["username"] == "yeni.ad"
    assert client.get("/api/v1/auth/me", headers=headers).json()["username"] == "yeni.ad"


def test_the_leaderboard_shows_the_new_username(
    client: TestClient, account: Callable[[str], Headers]
) -> None:
    headers = account("oyuncu")
    play_a_game(client, headers)

    assert rename(client, headers, "yeni_ad").status_code == 200

    assert leaderboard_names(client) == ["yeni_ad"]


def test_a_taken_username_is_refused(client: TestClient, account: Callable[[str], Headers]) -> None:
    account("baskasi")
    headers = account("oyuncu")

    response = rename(client, headers, "BASKASI")

    assert response.status_code == 409
    assert response.json()["code"] == "USERNAME_TAKEN"
    assert client.get("/api/v1/auth/me", headers=headers).json()["username"] == "oyuncu"


def test_choosing_the_same_username_changes_nothing(
    client: TestClient, account: Callable[[str], Headers]
) -> None:
    headers = account("oyuncu")

    response = rename(client, headers, "oyuncu")

    assert response.status_code == 200
    assert response.json()["username"] == "oyuncu"


@pytest.mark.parametrize("username", ["ab", "a" * 31, "boşluk var", "türkçe"])
def test_the_username_follows_the_rule(
    client: TestClient, account: Callable[[str], Headers], username: str
) -> None:
    headers = account("oyuncu")

    assert rename(client, headers, username).status_code == 422


def test_changing_the_username_needs_a_login(client: TestClient) -> None:
    response = client.patch("/api/v1/auth/me", json={"username": "yeni_ad"})

    assert response.status_code == 401


# Deleting the account


def test_delete_account_removes_the_account_and_its_games(
    client: TestClient, db_session: Session, account: Callable[[str], Headers]
) -> None:
    other = account("baskasi")
    other_game = play_a_game(client, other)
    headers = account("oyuncu")
    play_a_game(client, headers)
    client.post("/api/v1/games", json={"session_count": 2}, headers=headers)  # unfinished

    response = delete(client, headers)

    assert response.status_code == 204
    owners = db_session.scalars(select(models.Game.owner_id)).all()
    assert len(owners) == 1
    assert db_session.scalar(select(func.count()).select_from(models.User)) == 1
    # Only the other player's single session, its turns and its verdict are left.
    sessions = db_session.scalars(select(models.DebateSession)).all()
    assert [str(s.game_id) for s in sessions] == [other_game]
    turns = db_session.scalars(select(models.Turn.session_id)).all()
    assert turns and set(turns) == {sessions[0].id}
    assert db_session.scalars(select(models.Verdict.session_id)).all() == [sessions[0].id]
    assert leaderboard_names(client) == ["baskasi"]


def test_the_tokens_of_a_deleted_account_stop_working(
    client: TestClient, account: Callable[[str], Headers]
) -> None:
    headers = account("oyuncu")

    assert delete(client, headers).status_code == 204

    assert client.get("/api/v1/auth/me", headers=headers).status_code == 401
    login = {"email": "oyuncu@example.com", "password": PASSWORD}
    assert client.post("/api/v1/auth/login", json=login).status_code == 401


def test_the_email_and_username_can_register_again(
    client: TestClient, account: Callable[[str], Headers]
) -> None:
    assert delete(client, account("oyuncu")).status_code == 204

    assert client.get("/api/v1/auth/me", headers=account("oyuncu")).status_code == 200


def test_a_wrong_password_deletes_nothing(
    client: TestClient, db_session: Session, account: Callable[[str], Headers]
) -> None:
    headers = account("oyuncu")
    play_a_game(client, headers)

    response = delete(client, headers, password=f"{PASSWORD}x")

    # 400, not 401: the client logs out on a 401.
    assert response.status_code == 400
    assert response.json()["code"] == "WRONG_PASSWORD"
    assert client.get("/api/v1/auth/me", headers=headers).status_code == 200
    assert db_session.scalar(select(func.count()).select_from(models.Game)) == 1


def test_deleting_the_account_needs_a_login(client: TestClient) -> None:
    response = client.post("/api/v1/auth/delete-account", json={"password": PASSWORD})

    assert response.status_code == 401
