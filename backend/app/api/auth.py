import re
import uuid
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, HTTPException, Response, status
from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    StringConstraints,
    computed_field,
)
from sqlalchemy import func, or_, select, update
from sqlalchemy.exc import IntegrityError

from app import mail
from app.api.deps import CurrentUser, DbSession
from app.config import settings
from app.errors import ApiError
from app.models import Game, User
from app.security import (
    InvalidTokenError,
    create_access_token,
    create_reset_token,
    create_verification_token,
    decode_reset_token,
    decode_verification_token,
    hash_password,
    verify_password,
)

router = APIRouter(prefix="/auth", tags=["auth"])

# At most one verification email and one password reset email a minute per account, so the
# buttons cannot flood a mailbox or the mail server's daily limit.
RESEND_INTERVAL = timedelta(minutes=1)


# The rule for a password being chosen (contract NewPassword, ADR 0019). Login does not check
# it, so passwords chosen under the earlier rule still work.
PASSWORD_MIN_LENGTH = 7


def has_a_digit(password: str) -> str:
    if not re.search(r"[0-9]", password):
        raise ValueError("Password must contain a digit")
    return password


NewPassword = Annotated[str, Field(min_length=PASSWORD_MIN_LENGTH), AfterValidator(has_a_digit)]


class Credentials(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1)


# ASCII only: Turkish İ/ı do not round-trip through lower(), which would break uniqueness.
Username = Annotated[
    str,
    StringConstraints(min_length=3, max_length=30, pattern=r"^[A-Za-z0-9_.]+$", to_lower=True),
]


class Registration(Credentials):
    password: NewPassword
    username: Username


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    username: str
    created_at: datetime

    @computed_field  # type: ignore[prop-decorator]
    @property
    def is_admin(self) -> bool:
        """Named in ADMIN_EMAILS: the client shows the link to the admin page (ADR 0026)."""
        return self.email.lower() in settings.admin_email_set


class AuthResult(BaseModel):
    """Returned by login, so the client needs no extra /auth/me call."""

    access_token: str
    token_type: str = "bearer"
    user: UserOut


class EmailVerification(BaseModel):
    token: str


class VerificationResend(BaseModel):
    email: EmailStr


class PasswordResetRequest(BaseModel):
    email: EmailStr


class PasswordReset(BaseModel):
    token: str
    password: NewPassword


class PasswordChange(BaseModel):
    # Any password, as at login: a password chosen under the earlier rule can still be changed.
    current_password: str = Field(min_length=1)
    new_password: NewPassword


class UsernameChange(BaseModel):
    username: Username


class AccountDeletion(BaseModel):
    password: str = Field(min_length=1)


def check_password(password: str, user: User) -> None:
    """Raise WRONG_PASSWORD unless the password is the user's. 400, not 401: the client takes
    a 401 for an expired session and logs out."""
    if not verify_password(password, user.password_hash):
        raise ApiError(
            status.HTTP_400_BAD_REQUEST, "WRONG_PASSWORD", "The current password is wrong"
        )


def username_taken() -> ApiError:
    return ApiError(status.HTTP_409_CONFLICT, "USERNAME_TAKEN", "Username already taken")


def auth_result(user: User) -> AuthResult:
    return AuthResult(
        access_token=create_access_token(user.id, user.token_version),
        user=UserOut.model_validate(user),
    )


def send_verification(
    background_tasks: BackgroundTasks, user_id: uuid.UUID, email: str, username: str
) -> None:
    """Send a verification email after the response. Background tasks run only after a
    successful response, so a request that fails sends nothing."""
    message = mail.verification_email(email, username, create_verification_token(user_id))
    background_tasks.add_task(mail.deliver, message)


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(registration: Registration, db: DbSession, background_tasks: BackgroundTasks) -> User:
    """Create an account and send its verification email. It can log in once verified."""
    email = registration.email.lower()
    if db.scalar(select(User.id).where(User.email == email)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    if db.scalar(select(User.id).where(User.username == registration.username)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Username already taken")
    db.commit()  # no connection held while the password is hashed (see login)

    user = User(
        id=uuid.uuid4(),
        email=email,
        username=registration.username,
        password_hash=hash_password(registration.password),
        verification_sent_at=datetime.now(UTC),
    )
    send_verification(background_tasks, user.id, user.email, user.username)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        # A concurrent registration took the email or the username first; the error response
        # leaves the email unsent.
        db.rollback()
        raise HTTPException(
            status.HTTP_409_CONFLICT, "Email already registered or username already taken"
        ) from None
    db.refresh(user)
    return user


@router.post("/verify-email", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def verify_email(verification: EmailVerification, db: DbSession) -> Response:
    """Mark the email of the token's account as verified. Verifying it again succeeds."""
    try:
        user = db.get(User, decode_verification_token(verification.token))
    except InvalidTokenError:
        user = None
    if user is None:
        raise ApiError(
            status.HTTP_400_BAD_REQUEST,
            "INVALID_VERIFICATION_TOKEN",
            "The verification link is invalid or expired",
        )
    if user.email_verified_at is None:
        user.email_verified_at = datetime.now(UTC)
        db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/resend-verification", status_code=status.HTTP_202_ACCEPTED, response_class=Response)
def resend_verification(
    resend: VerificationResend, db: DbSession, background_tasks: BackgroundTasks
) -> Response:
    """Send another verification email. The status code is the same whether the account
    exists, is verified already, or was sent an email less than RESEND_INTERVAL ago."""
    now = datetime.now(UTC)
    # One conditional UPDATE claims the sending, so concurrent requests send one email: on
    # PostgreSQL a second UPDATE waits for the first and then no longer matches.
    claimed = db.execute(
        update(User)
        .where(
            User.email == resend.email.lower(),
            User.email_verified_at.is_(None),
            or_(
                User.verification_sent_at.is_(None),
                User.verification_sent_at <= now - RESEND_INTERVAL,
            ),
        )
        .values(verification_sent_at=now)
        .returning(User.id, User.email, User.username)
        .execution_options(synchronize_session=False)
    ).one_or_none()
    db.commit()
    if claimed is not None:
        send_verification(background_tasks, claimed.id, claimed.email, claimed.username)
    return Response(status_code=status.HTTP_202_ACCEPTED)


@router.post("/forgot-password", status_code=status.HTTP_202_ACCEPTED, response_class=Response)
def forgot_password(
    request: PasswordResetRequest, db: DbSession, background_tasks: BackgroundTasks
) -> Response:
    """Send a password reset link. The status code is the same whether the account exists or
    was sent a reset email less than RESEND_INTERVAL ago."""
    now = datetime.now(UTC)
    # One conditional UPDATE claims the sending, as in resend_verification.
    claimed = db.execute(
        update(User)
        .where(
            User.email == request.email.lower(),
            or_(
                User.password_reset_sent_at.is_(None),
                User.password_reset_sent_at <= now - RESEND_INTERVAL,
            ),
        )
        .values(password_reset_sent_at=now)
        .returning(User.id, User.email, User.username, User.token_version)
        .execution_options(synchronize_session=False)
    ).one_or_none()
    db.commit()
    if claimed is not None:
        token = create_reset_token(claimed.id, claimed.token_version)
        message = mail.password_reset_email(claimed.email, claimed.username, token)
        background_tasks.add_task(mail.deliver, message)
    return Response(status_code=status.HTTP_202_ACCEPTED)


@router.post("/reset-password", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def reset_password(reset: PasswordReset, db: DbSession) -> Response:
    """Set a new password and log the account out on all devices. The UPDATE matches only
    while the token's version is the account's, so a link works once, also when it is opened
    twice at the same time. The link was sent to the address, so it also verifies it."""
    try:
        claims = decode_reset_token(reset.token)
    except InvalidTokenError:
        claims = None
    changed = 0
    if claims is not None:
        now = datetime.now(UTC)
        changed = db.execute(
            update(User)
            .where(User.id == claims.user_id, User.token_version == claims.token_version)
            .values(
                password_hash=hash_password(reset.password),
                token_version=User.token_version + 1,
                email_verified_at=func.coalesce(User.email_verified_at, now),
            )
            .execution_options(synchronize_session=False)
        ).rowcount
        db.commit()
    if not changed:
        raise ApiError(
            status.HTTP_400_BAD_REQUEST,
            "INVALID_RESET_TOKEN",
            "The password reset link is invalid, expired or used already",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/change-password", response_model=AuthResult)
def change_password(change: PasswordChange, user: CurrentUser, db: DbSession) -> AuthResult:
    """Set a new password with the current one and log the account out on all other devices.
    The answer carries a new token, so this device stays logged in."""
    check_password(change.current_password, user)
    # The UPDATE matches only while the request's token is still current, so of two changes at
    # the same time one wins and the other answers 401, as a request after a logout does.
    changed = db.execute(
        update(User)
        .where(User.id == user.id, User.token_version == user.token_version)
        .values(
            password_hash=hash_password(change.new_password),
            token_version=User.token_version + 1,
        )
        .execution_options(synchronize_session=False)
    ).rowcount
    db.commit()
    if not changed:
        raise ApiError(
            status.HTTP_401_UNAUTHORIZED,
            "NOT_AUTHENTICATED",
            "Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    db.refresh(user)
    return auth_result(user)


@router.post("/login", response_model=AuthResult)
def login(credentials: Credentials, db: DbSession) -> AuthResult:
    user = db.scalar(select(User).where(User.email == credentials.email.lower()))
    # The password check is slow on purpose; no database connection is held while it runs, or
    # a burst of logins takes every connection and stalls all other requests (ADR 0025).
    db.commit()
    # Same answer for an unknown email and a wrong password, so accounts cannot be probed.
    if user is None or not verify_password(credentials.password, user.password_hash):
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Wrong email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # Only after the right password, so it tells nothing to someone without it.
    if user.email_verified_at is None:
        raise ApiError(
            status.HTTP_403_FORBIDDEN, "EMAIL_NOT_VERIFIED", "The email address is not verified yet"
        )
    return auth_result(user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(user: CurrentUser, db: DbSession) -> None:
    """Invalidate every token of the user, on all devices."""
    # Incremented in SQL, so two logouts at the same time both count.
    user.token_version = User.token_version + 1
    db.commit()


@router.get("/me", response_model=UserOut)
def me(user: CurrentUser) -> User:
    return user


@router.patch("/me", response_model=UserOut)
def change_username(change: UsernameChange, user: CurrentUser, db: DbSession) -> User:
    """Change the username. The leaderboard reads it from the account, so it shows the new one."""
    if change.username == user.username:
        return user
    if db.scalar(select(User.id).where(User.username == change.username)):
        raise username_taken()
    user.username = change.username
    try:
        db.commit()
    except IntegrityError:
        # A concurrent registration or change took the name first.
        db.rollback()
        raise username_taken() from None
    return user


@router.post("/delete-account", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def delete_account(deletion: AccountDeletion, user: CurrentUser, db: DbSession) -> Response:
    """Delete the account with its games, and so its place on the leaderboard. Its tokens stop
    working, since they name a user that no longer exists."""
    check_password(deletion.password, user)
    # The games are locked as the game routes lock them, so a request changing one finishes
    # first, and one after this finds no game (404). The ORM deletes their sessions, turns and
    # verdicts; games.owner_id has no ON DELETE, so the games go before the user.
    for game in db.scalars(select(Game).where(Game.owner_id == user.id).with_for_update()):
        db.delete(game)
    db.flush()
    db.delete(user)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
