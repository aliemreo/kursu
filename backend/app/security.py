import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.capacity import Gate
from app.config import settings

ALGORITHM = "HS256"
# Tokens are not checked for an "issued at" (iat) in the future: nothing uses iat, and a clock that
# is set back a second or two (a virtual machine syncing its clock) made PyJWT reject tokens it
# had just issued (401 right after a login, found by the load tests, ADR 0025). Expiry is still
# checked to the second.
# The audience of email verification tokens. Access tokens have none, so PyJWT rejects a
# verification token where an access token is expected, and the other way round.
VERIFY_EMAIL_AUDIENCE = "verify-email"
# The audience of password reset tokens, so that no other kind of token resets a password.
RESET_PASSWORD_AUDIENCE = "reset-password"

_password_hash = PasswordHash.recommended()
# Hashing a password costs about 0.1 s of CPU on purpose. A burst of logins (a class logging in
# at once) would otherwise run them all side by side and slow every one of them down: at most
# PASSWORD_HASH_CONCURRENCY run at once, PASSWORD_HASH_MAX_WAITING more wait their turn for up to
# 20 s, and any other answers 503 SERVER_BUSY at once, so waiting logins cannot take every worker
# thread from the other requests (the gate of app/capacity.py, ADR 0025).
_hashing = Gate(
    "password",
    settings.password_hash_concurrency,
    settings.password_hash_max_waiting,
    wait_seconds=20,
    detail="Too many logins at once; try again shortly",
    retry_after=5,
)


class InvalidTokenError(Exception):
    """The token is missing a claim, malformed, tampered with, expired or of the wrong kind."""


def hash_password(password: str) -> str:
    with _hashing.enter():
        return _password_hash.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    with _hashing.enter():
        return _password_hash.verify(password, password_hash)


@dataclass(frozen=True)
class TokenClaims:
    user_id: uuid.UUID
    # Must equal the user's current token_version, or the token was revoked by a logout.
    token_version: int


def create_access_token(
    user_id: uuid.UUID, token_version: int, expires_delta: timedelta | None = None
) -> str:
    now = datetime.now(UTC)
    expires = now + (expires_delta or timedelta(minutes=settings.jwt_expire_minutes))
    claims = {"sub": str(user_id), "ver": token_version, "iat": now, "exp": expires}
    return jwt.encode(claims, settings.jwt_secret, algorithm=ALGORITHM)


def decode_access_token(token: str) -> TokenClaims:
    """Return the claims of a valid token, or raise InvalidTokenError."""
    try:
        claims = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[ALGORITHM],
            options={"verify_iat": False, "require": ["sub", "ver", "exp"]},
        )
        version = claims["ver"]
        # bool is an int subclass; a token saying "ver": true is not one we issued.
        if not isinstance(version, int) or isinstance(version, bool):
            raise InvalidTokenError
        return TokenClaims(user_id=uuid.UUID(claims["sub"]), token_version=version)
    except (jwt.PyJWTError, ValueError) as exc:
        raise InvalidTokenError from exc


def create_verification_token(user_id: uuid.UUID, expires_delta: timedelta | None = None) -> str:
    """The token in the link of the verification email."""
    now = datetime.now(UTC)
    expires = now + (expires_delta or timedelta(hours=settings.email_verification_expire_hours))
    claims = {"sub": str(user_id), "aud": VERIFY_EMAIL_AUDIENCE, "iat": now, "exp": expires}
    return jwt.encode(claims, settings.jwt_secret, algorithm=ALGORITHM)


def decode_verification_token(token: str) -> uuid.UUID:
    """The user id of a valid verification token, or raise InvalidTokenError."""
    try:
        claims = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[ALGORITHM],
            audience=VERIFY_EMAIL_AUDIENCE,
            options={"verify_iat": False, "require": ["sub", "aud", "exp"]},
        )
        return uuid.UUID(claims["sub"])
    except (jwt.PyJWTError, ValueError) as exc:
        raise InvalidTokenError from exc


def create_reset_token(
    user_id: uuid.UUID, token_version: int, expires_delta: timedelta | None = None
) -> str:
    """The token in the link of the password reset email. It carries the account's
    token_version, which the reset increments: so the link works once, and a logout also ends
    it."""
    now = datetime.now(UTC)
    expires = now + (expires_delta or timedelta(minutes=settings.password_reset_expire_minutes))
    claims = {
        "sub": str(user_id),
        "ver": token_version,
        "aud": RESET_PASSWORD_AUDIENCE,
        "iat": now,
        "exp": expires,
    }
    return jwt.encode(claims, settings.jwt_secret, algorithm=ALGORITHM)


def decode_reset_token(token: str) -> TokenClaims:
    """The claims of a valid password reset token, or raise InvalidTokenError. Whether its
    version is still the account's is checked when the password is changed."""
    try:
        claims = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[ALGORITHM],
            audience=RESET_PASSWORD_AUDIENCE,
            options={"verify_iat": False, "require": ["sub", "ver", "aud", "exp"]},
        )
        version = claims["ver"]
        if not isinstance(version, int) or isinstance(version, bool):
            raise InvalidTokenError
        return TokenClaims(user_id=uuid.UUID(claims["sub"]), token_version=version)
    except (jwt.PyJWTError, ValueError) as exc:
        raise InvalidTokenError from exc
