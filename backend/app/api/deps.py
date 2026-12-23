from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app import monitoring
from app.config import settings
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
    # End the read at once, so the database connection goes back to the pool: otherwise a
    # request holds it while it waits for a worker thread for its endpoint, and under load the
    # connections run out and every request fails after the pool's timeout (ADR 0025). The
    # endpoint takes a connection again for its own queries; the user stays loaded.
    db.commit()
    # A version behind the user's means the token was issued before a logout.
    if user is None or user.token_version != claims.token_version:
        return None
    monitoring.users.seen(user.id)  # for the admin page's online count; the id only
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


def is_admin(user: User) -> bool:
    return user.email.lower() in settings.admin_email_set


def get_admin(db: DbSession, credentials: Credentials) -> User:
    """An account named in ADMIN_EMAILS (ADR 0026). Anyone else, logged in or not, gets the
    same 404 as an unknown path, so the admin routes do not show that they exist."""
    user = user_from_token(db, credentials)
    if user is None or not is_admin(user):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Not Found")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
OptionalUser = Annotated[User | None, Depends(get_optional_user)]
AdminUser = Annotated[User, Depends(get_admin)]
