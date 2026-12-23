import secrets
import string
import uuid
from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.mail import Email
from app.models import User
from app.security import (
    ALGORITHM,
    create_access_token,
    create_verification_token,
    hash_password,
)

EMAIL = "oyuncu@example.com"
USERNAME = "oyuncu"
# Generated per run so that no password-like literal is committed (secret scanners flag them).
# Each ends with a digit, as a new password must (ADR 0019).
PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"
OTHER_PASSWORD = f"{secrets.token_urlsafe(12)}{secrets.randbelow(10)}"
# Arabic-Indic digits: digits, but not the 0-9 a new password needs.
ARABIC_DIGITS = "".join(chr(0x0660 + i) for i in range(10))


def made_password(letters: int, digits: int = 0, digit_chars: str = string.digits) -> str:
    """A password made per run: `letters` random letters, then `digits` random digits. Tests
    use it instead of password literals, which secret scanners report."""
    return "".join(secrets.choice(string.ascii_lowercase) for _ in range(letters)) + "".join(
        secrets.choice(digit_chars) for _ in range(digits)
    )


def register(
    client: TestClient, email: str = EMAIL, password: str = PASSWORD, username: str = USERNAME
):
    return client.post(
        "/api/v1/auth/register", json={"email": email, "password": password, "username": username}
    )


def login(client: TestClient, email: str = EMAIL, password: str = PASSWORD):
    return client.post("/api/v1/auth/login", json={"email": email, "password": password})


def verify_with(client: TestClient, token: str):
    return client.post("/api/v1/auth/verify-email", json={"token": token})


def resend(client: TestClient, email: str = EMAIL):
    return client.post("/api/v1/auth/resend-verification", json={"email": email})


def me(client: TestClient, token: str | None):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    return client.get("/api/v1/auth/me", headers=headers)


def logout(client: TestClient, token: str | None):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    return client.post("/api/v1/auth/logout", headers=headers)


def tamper(token: str) -> str:
    return token[:-2] + ("aa" if not token.endswith("aa") else "bb")


@pytest.fixture
def signup(client: TestClient, verify: Callable[[str], None]) -> Callable[..., str]:
    """Registers an account, verifies its email and logs it in; returns the access token."""

    def signup(email: str = EMAIL, username: str = USERNAME) -> str:
        assert register(client, email=email, username=username).status_code == 201
        verify(email)
        return login(client, email=email).json()["access_token"]

    return signup


def test_register_returns_the_user_without_password_or_token(client: TestClient) -> None:
    response = register(client)

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == EMAIL
    assert body["username"] == USERNAME
    assert set(body) == {"id", "email", "username", "created_at", "is_admin"}
    assert body["is_admin"] is False


def test_register_sends_a_verification_link(client: TestClient, outbox: list[Email]) -> None:
    register(client)

    assert [email.to for email in outbox] == [EMAIL]
    assert USERNAME in outbox[0].text
    assert f"{settings.frontend_base_url.rstrip('/')}/verify-email?token=" in outbox[0].text
    assert "/verify-email?token=" in outbox[0].html


def test_register_stores_username_in_lowercase(
    client: TestClient, signup: Callable[..., str]
) -> None:
    token = signup(username="Oyuncu_1.TR")

    assert me(client, token).json()["username"] == "oyuncu_1.tr"


def test_register_rejects_duplicate_email_case_insensitively(client: TestClient) -> None:
    register(client)

    response = register(client, email=EMAIL.upper(), username="baska")

    assert response.status_code == 409
    assert response.json()["detail"] == "Email already registered"


def test_register_rejects_duplicate_username_case_insensitively(client: TestClient) -> None:
    register(client)

    response = register(client, email="baska@example.com", username=USERNAME.upper())

    assert response.status_code == 409
    assert response.json()["detail"] == "Username already taken"


def test_a_rejected_registration_sends_no_email(client: TestClient, outbox: list[Email]) -> None:
    register(client)

    assert register(client, username="baska").status_code == 409
    assert register(client, password=PASSWORD[:6]).status_code == 422
    assert len(outbox) == 1


def test_a_registration_that_loses_a_race_sends_no_email(
    client: TestClient,
    db_session: Session,
    outbox: list[Email],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A concurrent registration can pass the checks and fail only at the commit."""
    register(client)
    # Both checks see no account, as when two requests run at the same time.
    monkeypatch.setattr(db_session, "scalar", lambda *args, **kwargs: None)

    response = register(client, username="baska")

    assert response.status_code == 409
    assert len(outbox) == 1


def test_register_validates_input(client: TestClient) -> None:
    assert register(client, password=PASSWORD[:6]).status_code == 422
    assert register(client, email="not-an-email").status_code == 422
    missing_username = {"email": EMAIL, "password": PASSWORD}
    assert client.post("/api/v1/auth/register", json=missing_username).status_code == 422


@pytest.mark.parametrize(
    ("letters", "digits", "digit_chars"),
    [
        (3, 2, string.digits),
        (4, 2, string.digits),
        (8, 0, string.digits),
        (12, 0, string.digits),
        (0, 7, ARABIC_DIGITS),
    ],
    ids=["too-short", "six-with-digit", "no-digit", "long-no-digit", "arabic-digits-only"],
)
def test_a_new_password_needs_seven_characters_and_a_digit(
    client: TestClient, outbox: list[Email], letters: int, digits: int, digit_chars: str
) -> None:
    response = register(client, password=made_password(letters, digits, digit_chars))

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"][-1] == "password"
    assert outbox == []


@pytest.mark.parametrize(
    ("letters", "digits"), [(6, 1), (0, 7), (9, 4)], ids=["six-and-a-digit", "digits", "long"]
)
def test_a_password_of_seven_characters_with_a_digit_is_accepted(
    client: TestClient, letters: int, digits: int
) -> None:
    assert register(client, password=made_password(letters, digits)).status_code == 201


def test_a_password_chosen_under_the_earlier_rule_still_logs_in(
    client: TestClient, db_session: Session
) -> None:
    """Login does not apply the new-password rule: a password without a digit, chosen before
    0.9.0, keeps working."""
    old_password = made_password(9)
    db_session.add(
        User(
            email=EMAIL,
            username=USERNAME,
            password_hash=hash_password(old_password),
            email_verified_at=datetime.now(UTC),
        )
    )
    db_session.commit()

    assert login(client, password=old_password).status_code == 200


@pytest.mark.parametrize("username", ["ab", "a" * 31, "iki kelime", "türkçe", "x@y", ""])
def test_register_rejects_invalid_username(client: TestClient, username: str) -> None:
    assert register(client, username=username).status_code == 422


def test_an_unverified_account_cannot_log_in(client: TestClient) -> None:
    register(client)

    response = login(client)

    assert response.status_code == 403
    assert response.json()["code"] == "EMAIL_NOT_VERIFIED"


def test_a_wrong_password_does_not_tell_whether_the_account_is_verified(
    client: TestClient,
) -> None:
    register(client)

    wrong_password = login(client, password=OTHER_PASSWORD)
    unknown_email = login(client, email="kimse@example.com")

    assert wrong_password.status_code == unknown_email.status_code == 401
    assert wrong_password.json() == unknown_email.json()


def test_the_verification_link_lets_the_account_log_in(
    client: TestClient, verify: Callable[[str], None]
) -> None:
    register(client)

    verify(EMAIL)

    response = login(client, email=EMAIL.upper())
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["user"]["username"] == USERNAME
    me_response = me(client, response.json()["access_token"])
    assert me_response.status_code == 200
    assert me_response.json()["email"] == EMAIL


def test_verifying_again_succeeds(
    client: TestClient, verification_token: Callable[[str], str]
) -> None:
    register(client)
    token = verification_token(EMAIL)

    assert verify_with(client, token).status_code == 204
    assert verify_with(client, token).status_code == 204
    assert login(client).status_code == 200


@pytest.mark.parametrize(
    "kind", ["malformed", "tampered", "expired", "access token", "deleted account"]
)
def test_invalid_verification_tokens_are_rejected(
    client: TestClient,
    db_session: Session,
    verification_token: Callable[[str], str],
    kind: str,
) -> None:
    user_id = uuid.UUID(register(client).json()["id"])
    token = {
        "malformed": "not.a.jwt",
        "tampered": tamper(verification_token(EMAIL)),
        "expired": create_verification_token(user_id, expires_delta=timedelta(minutes=-1)),
        "access token": create_access_token(user_id, 0),
        "deleted account": verification_token(EMAIL),
    }[kind]
    if kind == "deleted account":
        db_session.query(User).delete()
        db_session.commit()

    response = verify_with(client, token)

    assert response.status_code == 400
    assert response.json()["code"] == "INVALID_VERIFICATION_TOKEN"
    if kind != "deleted account":
        assert login(client).status_code == 403


def test_a_verification_token_is_not_an_access_token(
    client: TestClient, verification_token: Callable[[str], str]
) -> None:
    register(client)

    assert me(client, verification_token(EMAIL)).status_code == 401


def test_resend_sends_a_new_link_at_most_once_a_minute(
    client: TestClient,
    db_session: Session,
    outbox: list[Email],
    verify: Callable[[str], None],
) -> None:
    register(client)

    assert resend(client).status_code == 202
    assert len(outbox) == 1

    user = db_session.scalar(select(User))
    user.verification_sent_at = datetime.now(UTC) - timedelta(minutes=2)
    db_session.commit()

    assert resend(client, EMAIL.upper()).status_code == 202
    assert len(outbox) == 2
    verify(EMAIL)
    assert login(client).status_code == 200


def test_resend_answers_the_same_for_unknown_and_verified_accounts(
    client: TestClient, outbox: list[Email], signup: Callable[..., str]
) -> None:
    signup()
    sent = len(outbox)

    assert resend(client).status_code == 202
    assert resend(client, "kimse@example.com").status_code == 202
    assert len(outbox) == sent
    assert resend(client, "not-an-email").status_code == 422


def test_me_requires_a_token(client: TestClient) -> None:
    response = me(client, None)

    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_me_rejects_tampered_token(client: TestClient, signup: Callable[..., str]) -> None:
    token = signup()

    assert me(client, tamper(token)).status_code == 401
    assert me(client, "not.a.jwt").status_code == 401


def test_me_rejects_expired_token(client: TestClient) -> None:
    user_id = uuid.UUID(register(client).json()["id"])
    expired = create_access_token(user_id, 0, expires_delta=timedelta(minutes=-1))

    assert me(client, expired).status_code == 401


def test_me_rejects_token_without_version(client: TestClient) -> None:
    """Tokens issued before logout existed carry no version and must not stay valid."""
    user_id = register(client).json()["id"]
    claims = {"sub": user_id, "iat": datetime.now(UTC), "exp": datetime.now(UTC) + timedelta(1)}
    unversioned = jwt.encode(claims, settings.jwt_secret, algorithm=ALGORITHM)

    assert me(client, unversioned).status_code == 401


def test_logout_invalidates_the_token(client: TestClient, signup: Callable[..., str]) -> None:
    token = signup()

    assert logout(client, token).status_code == 204
    assert me(client, token).status_code == 401
    assert logout(client, token).status_code == 401


def test_logout_invalidates_tokens_on_all_devices(
    client: TestClient, signup: Callable[..., str]
) -> None:
    laptop = signup()
    user_id = uuid.UUID(me(client, laptop).json()["id"])
    # A different expiry guarantees a distinct token even within the same second.
    phone = create_access_token(user_id, 0, expires_delta=timedelta(hours=2))
    assert phone != laptop
    assert me(client, phone).status_code == 200

    logout(client, laptop)

    assert me(client, phone).status_code == 401


def test_login_after_logout_gives_a_working_token(
    client: TestClient, signup: Callable[..., str]
) -> None:
    logout(client, signup())

    token = login(client).json()["access_token"]

    assert me(client, token).status_code == 200


def test_logout_requires_a_token(client: TestClient) -> None:
    assert logout(client, None).status_code == 401


def test_me_rejects_token_of_deleted_user(
    client: TestClient, db_session: Session, signup: Callable[..., str]
) -> None:
    token = signup()
    db_session.query(User).delete()
    db_session.commit()

    assert me(client, token).status_code == 401
