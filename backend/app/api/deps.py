from typing import Annotated

from fastapi import Depends, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.db import get_db
from app.errors import ApiError
from app.models import User
from app.security import InvalidTokenError, decode_access_token

_bearer = HTTPBearer(auto_error=False)

DbSession = Annotated[Session, Depends(get_db)]
Credentials = Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)]


def user_from_token(db: Session, credentials: HTTPAuthorizationCredentials | None) -> User | None:
    """The user behind a valid bearer token, or None without one."""
    if credentials is None:
        return None
    try:
        claims = decode_access_token(credentials.credentials)
    except InvalidTokenError:
        return None
    user = db.get(User, claims.user_id)
    # A version behind the user's means the token was issued before a logout.
    if user is None or user.token_version != claims.token_version:
        return None
    return user


def get_current_user(db: DbSession, credentials: Credentials) -> User:
    """The user behind the bearer token. Every protected route depends on this."""
    user = user_from_token(db, credentials)
    if user is None:
        raise ApiError(
            status.HTTP_401_UNAUTHORIZED,
            "NOT_AUTHENTICATED",
            "Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


def get_optional_user(db: DbSession, credentials: Credentials) -> User | None:
    """For public routes that show a logged-in user a little more: the user behind a valid
    token, or None. An invalid or expired token counts as none, so it never breaks the page."""
    return user_from_token(db, credentials)


CurrentUser = Annotated[User, Depends(get_current_user)]
OptionalUser = Annotated[User | None, Depends(get_optional_user)]
