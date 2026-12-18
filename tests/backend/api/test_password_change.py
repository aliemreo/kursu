"""Change password: a logged-in player sets a new password with the current one (WBS-2.2,
ADR 0024)."""

import secrets
from collections.abc import Callable

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.api import auth
from app.models import User
from app.security import hash_password

EMAIL = "oyuncu@example.com"
USERNAME = "oyuncu"
# Generated per run so that no password-like literal is committed (secret scanners flag them).
# Each ends with a digit, as a new password must.
PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"
NEW_PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"


def login(client: TestClient, password: str):
    return client.post("/api/v1/auth/login", json={"email": EMAIL, "password": password})


def bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def change(client: TestClient, token: str, current: str = PASSWORD, new: str = NEW_PASSWORD):
    return client.post(
        "/api/v1/auth/change-password",
        json={"current_password": current, "new_password": new},
        headers=bearer(token),
    )


def me(client: TestClient, token: str):
    return client.get("/api/v1/auth/me", headers=bearer(token))


@pytest.fixture
def account(client: TestClient, verify: Callable[[str], None]) -> str:
    """A verified account, logged in; returns its access token."""
    response = client.post(
        "/api/v1/auth/register", json={"email": EMAIL, "password": PASSWORD, "username": USERNAME}
    )
    assert response.status_code == 201, response.text
    verify(EMAIL)
    return login(client, PASSWORD).json()["access_token"]


def test_change_password_returns_a_new_token(client: TestClient, account: str) -> None:
    response = change(client, account)

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["user"]["username"] == USERNAME
    assert body["access_token"] != account
    assert me(client, body["access_token"]).status_code == 200


def test_the_new_password_logs_in_and_the_old_one_does_not(
    client: TestClient, account: str
) -> None:
    assert change(client, account).status_code == 200

    assert login(client, NEW_PASSWORD).status_code == 200
    assert login(client, PASSWORD).status_code == 401


def test_change_password_logs_out_every_other_token(client: TestClient, account: str) -> None:
    other_device = login(client, PASSWORD).json()["access_token"]

    assert change(client, account).status_code == 200

    assert me(client, account).status_code == 401
    assert me(client, other_device).status_code == 401


def test_a_wrong_current_password_changes_nothing(client: TestClient, account: str) -> None:
    response = change(client, account, current=NEW_PASSWORD)

    # 400, not 401: the client logs out on a 401.
    assert response.status_code == 400
    assert response.json()["code"] == "WRONG_PASSWORD"
    assert me(client, account).status_code == 200
    assert login(client, PASSWORD).status_code == 200
    assert login(client, NEW_PASSWORD).status_code == 401


@pytest.mark.parametrize(
    "new",
    [
        pytest.param(NEW_PASSWORD[:6], id="too-short"),
        pytest.param("a" * 12, id="no-digit"),
    ],
)
def test_the_new_password_follows_the_rule(client: TestClient, account: str, new: str) -> None:
    response = change(client, account, new=new)

    assert response.status_code == 422
    assert me(client, account).status_code == 200
    assert login(client, PASSWORD).status_code == 200


def test_the_current_password_may_be_one_of_the_earlier_rule(
    client: TestClient, db_session: Session, account: str
) -> None:
    # A password chosen before 0.9.0 may have no digit; it still logs in, so it can be changed.
    old_rule = secrets.token_hex(8).translate(str.maketrans("0123456789", "ghijklmnop"))
    db_session.execute(update(User).values(password_hash=hash_password(old_rule)))
    db_session.commit()

    assert change(client, account, current=old_rule).status_code == 200
    assert login(client, NEW_PASSWORD).status_code == 200


def test_change_password_needs_a_login(client: TestClient, account: str) -> None:
    response = client.post(
        "/api/v1/auth/change-password",
        json={"current_password": PASSWORD, "new_password": NEW_PASSWORD},
    )

    assert response.status_code == 401
    assert response.json()["code"] == "NOT_AUTHENTICATED"


def test_a_logout_during_the_change_wins(
    client: TestClient, db_session: Session, account: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A logout (or another change) between the password check and the UPDATE leaves the
    password as it is, and the request answers as one with a logged-out token."""
    check = auth.verify_password

    def logout_meanwhile(password: str, password_hash: str) -> bool:
        db_session.execute(
            update(User)
            .values(token_version=User.token_version + 1)
            .execution_options(synchronize_session=False)
        )
        db_session.commit()
        return check(password, password_hash)

    monkeypatch.setattr(auth, "verify_password", logout_meanwhile)

    response = change(client, account)

    assert response.status_code == 401
    assert response.json()["code"] == "NOT_AUTHENTICATED"
    monkeypatch.undo()
    assert login(client, PASSWORD).status_code == 200
    assert db_session.scalar(select(User.token_version)) == 1
