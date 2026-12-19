"""A burst of logins, and a clock that is set back (WBS-6.1, ADR 0025; found by the load tests).

Password hashing is slow on purpose: it holds no database connection, and only a few run at
once. A token whose "issued at" is a moment in the future, because the server's clock was set
back after it was issued, is still accepted; expiry is still checked.
"""

import uuid
from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import security
from app.api import auth
from app.capacity import Gate
from app.config import settings
from app.errors import ApiError

Headers = dict[str, str]


def user_id_of(client: TestClient, headers: Headers) -> str:
    return client.get("/api/v1/auth/me", headers=headers).json()["id"]


def token(user_id: str, issued: datetime, expires: datetime) -> str:
    claims = {"sub": user_id, "ver": 0, "iat": issued, "exp": expires}
    return jwt.encode(claims, settings.jwt_secret, algorithm=security.ALGORITHM)


def test_a_token_issued_just_before_the_clock_was_set_back_still_works(
    client: TestClient, player: Headers
) -> None:
    user_id = user_id_of(client, player)
    now = datetime.now(UTC)
    # Issued "3 s from now": the server's clock went back 3 s after it issued the token.
    future = token(user_id, now + timedelta(seconds=3), now + timedelta(minutes=30))
    response = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {future}"})
    assert response.status_code == 200, response.text

    # Expiry is still exact: a token that expired a second ago is rejected.
    expired = token(user_id, now - timedelta(minutes=30), now - timedelta(seconds=1))
    response = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {expired}"})
    assert response.status_code == 401


def test_no_transaction_is_open_while_a_password_is_checked_or_hashed(
    client: TestClient,
    db_session: Session,
    register: Callable[[str], Headers],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    seen: list[tuple[str, bool]] = []
    verify, hash_ = auth.verify_password, auth.hash_password

    def verifying(*args: object) -> bool:
        seen.append(("login", db_session.in_transaction()))
        return verify(*args)

    def hashing(*args: object) -> str:
        seen.append(("register", db_session.in_transaction()))
        return hash_(*args)

    monkeypatch.setattr(auth, "verify_password", verifying)
    monkeypatch.setattr(auth, "hash_password", hashing)
    register(f"oyuncu_{uuid.uuid4().hex[:8]}")  # registers, verifies and logs in
    assert seen == [("register", False), ("login", False)]


def test_only_a_few_passwords_are_hashed_at_once(monkeypatch: pytest.MonkeyPatch) -> None:
    # One hash at a time and no queue: a second login while one hashes is turned away at once.
    monkeypatch.setattr(
        security,
        "_hashing",
        Gate("password", 1, 0, 0, detail="Too many logins at once", retry_after=5),
    )
    stored = security.hash_password("parola1")

    held = security._hashing.enter()  # another login is hashing
    with pytest.raises(ApiError) as busy:
        security.verify_password("parola1", stored)
    assert busy.value.code == "SERVER_BUSY"
    assert busy.value.detail == "Too many logins at once"
    assert busy.value.headers["Retry-After"] == "5"

    held.release()
    assert security.verify_password("parola1", stored)
    # Every call gives its place back, so a second check is not blocked.
    assert security.verify_password("parola1", stored)
    assert security._hashing.in_use == 0


def test_authentication_holds_no_database_connection_for_the_rest_of_the_request(
    client: TestClient, db_session: Session, player: Headers
) -> None:
    """Reading the user ends its transaction, so a request waiting for its endpoint does not
    hold a connection (under load the pool ran out, ADR 0025)."""
    from fastapi.security import HTTPAuthorizationCredentials

    from app.api.deps import get_current_user

    scheme, credentials = player["Authorization"].split(" ", 1)
    header = HTTPAuthorizationCredentials(scheme=scheme, credentials=credentials)
    user = get_current_user(db_session, header)
    assert not db_session.in_transaction()
    assert user.username  # still loaded after the transaction ended
