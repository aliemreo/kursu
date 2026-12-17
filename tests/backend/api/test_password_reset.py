"""Forgot password: a reset link by email and a new password with it (WBS-2.2, ADR 0019)."""

import re
import secrets
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from urllib.parse import parse_qs, urlsplit

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.mail import Email
from app.models import User
from app.security import create_access_token, create_reset_token, create_verification_token

EMAIL = "oyuncu@example.com"
USERNAME = "oyuncu"
# Generated per run so that no password-like literal is committed (secret scanners flag them).
# Each ends with a digit, as a new password must.
PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"
NEW_PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"


def register(client: TestClient, email: str = EMAIL, username: str = USERNAME):
    return client.post(
        "/api/v1/auth/register", json={"email": email, "password": PASSWORD, "username": username}
    )


def login(client: TestClient, password: str, email: str = EMAIL):
    return client.post("/api/v1/auth/login", json={"email": email, "password": password})


def forgot(client: TestClient, email: str = EMAIL):
    return client.post("/api/v1/auth/forgot-password", json={"email": email})


def reset(client: TestClient, token: str, password: str = NEW_PASSWORD):
    return client.post("/api/v1/auth/reset-password", json={"token": token, "password": password})


def reset_emails(outbox: list[Email], address: str = EMAIL) -> list[Email]:
    return [e for e in outbox if e.to == address and "/reset-password?" in e.text]


def reset_token(outbox: list[Email], address: str = EMAIL) -> str:
    """The token in the link of the last reset email sent to an address."""
    email = reset_emails(outbox, address)[-1]
    link = re.search(r"https?://\S+", email.text)
    assert link, email.text
    return parse_qs(urlsplit(link.group()).query)["token"][0]


@pytest.fixture
def account(client: TestClient, verify: Callable[[str], None]) -> str:
    """A verified account, logged in; returns its access token."""
    assert register(client).status_code == 201
    verify(EMAIL)
    return login(client, PASSWORD).json()["access_token"]


def test_forgot_password_sends_a_reset_link(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    response = forgot(client, EMAIL.upper())

    assert response.status_code == 202
    [email] = reset_emails(outbox)
    link = re.search(r"https?://\S+", email.text).group()
    assert link.startswith(f"{settings.frontend_base_url.rstrip('/')}/reset-password?token=")
    assert USERNAME in email.text
    assert PASSWORD not in email.text and PASSWORD not in email.html


def test_the_new_password_replaces_the_old_one(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)

    assert reset(client, reset_token(outbox)).status_code == 204
    assert login(client, PASSWORD).status_code == 401
    assert login(client, NEW_PASSWORD).status_code == 200


def test_a_reset_logs_the_account_out_on_all_devices(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)
    reset(client, reset_token(outbox))

    headers = {"Authorization": f"Bearer {account}"}
    assert client.get("/api/v1/auth/me", headers=headers).status_code == 401


def test_a_reset_link_works_once(client: TestClient, outbox: list[Email], account: str) -> None:
    forgot(client)
    token = reset_token(outbox)
    assert reset(client, token).status_code == 204

    response = reset(client, token, PASSWORD)

    assert response.status_code == 400
    assert response.json()["code"] == "INVALID_RESET_TOKEN"
    assert login(client, NEW_PASSWORD).status_code == 200


def test_a_logout_ends_an_unused_reset_link(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)
    client.post("/api/v1/auth/logout", headers={"Authorization": f"Bearer {account}"})

    assert reset(client, reset_token(outbox)).json()["code"] == "INVALID_RESET_TOKEN"
    assert login(client, PASSWORD).status_code == 200


def test_forgot_password_answers_the_same_for_unknown_accounts(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    sent = len(outbox)

    assert forgot(client, "kimse@example.com").status_code == 202
    assert len(outbox) == sent
    assert forgot(client, "not-an-email").status_code == 422


def test_forgot_password_sends_at_most_one_email_a_minute(
    client: TestClient, db_session: Session, outbox: list[Email], account: str
) -> None:
    assert forgot(client).status_code == 202
    assert forgot(client).status_code == 202
    assert len(reset_emails(outbox)) == 1

    user = db_session.scalar(select(User))
    user.password_reset_sent_at = datetime.now(UTC) - timedelta(minutes=2)
    db_session.commit()

    assert forgot(client).status_code == 202
    assert len(reset_emails(outbox)) == 2


def test_a_reset_verifies_an_account_that_was_not_verified(
    client: TestClient, outbox: list[Email]
) -> None:
    register(client)
    assert login(client, PASSWORD).json()["code"] == "EMAIL_NOT_VERIFIED"
    forgot(client)

    assert reset(client, reset_token(outbox)).status_code == 204
    assert login(client, NEW_PASSWORD).status_code == 200


@pytest.mark.parametrize(
    "make_token",
    [
        lambda user: create_reset_token(user.id, user.token_version, timedelta(seconds=-1)),
        lambda user: create_reset_token(user.id, user.token_version + 1),
        lambda user: create_reset_token(user.id, user.token_version)[:-2] + "xx",
        lambda user: create_verification_token(user.id),
        lambda user: create_access_token(user.id, user.token_version),
        lambda user: "not.a.jwt",
    ],
    ids=["expired", "other-version", "tampered", "verification-token", "access-token", "garbage"],
)
def test_other_tokens_do_not_reset_a_password(
    client: TestClient, db_session: Session, account: str, make_token: Callable[[User], str]
) -> None:
    user = db_session.scalar(select(User))

    response = reset(client, make_token(user))

    assert response.status_code == 400
    assert response.json()["code"] == "INVALID_RESET_TOKEN"
    assert login(client, PASSWORD).status_code == 200


def test_a_reset_token_is_no_access_or_verification_token(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)
    token = reset_token(outbox)

    assert (
        client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"}).status_code
        == 401
    )
    response = client.post("/api/v1/auth/verify-email", json={"token": token})
    assert response.json()["code"] == "INVALID_VERIFICATION_TOKEN"


def test_a_short_password_is_rejected_and_the_link_still_works(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)
    token = reset_token(outbox)

    assert reset(client, token, NEW_PASSWORD[:4]).status_code == 422
    assert reset(client, token).status_code == 204


def test_a_new_password_without_a_digit_is_rejected_and_the_link_still_works(
    client: TestClient, outbox: list[Email], account: str
) -> None:
    forgot(client)
    token = reset_token(outbox)

    assert reset(client, token, "x" * 10).status_code == 422  # long enough, no digit
    assert reset(client, token).status_code == 204
