import uuid
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints
from sqlalchemy import or_, select, update
from sqlalchemy.exc import IntegrityError

from app import mail
from app.api.deps import CurrentUser, DbSession
from app.errors import ApiError
from app.models import User
from app.security import (
    InvalidTokenError,
    create_access_token,
    create_verification_token,
    decode_verification_token,
    hash_password,
    verify_password,
)

router = APIRouter(prefix="/auth", tags=["auth"])

# At most one verification email a minute per account, so the resend button cannot flood a
# mailbox or the mail server's daily limit.
RESEND_INTERVAL = timedelta(minutes=1)


class Credentials(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


# ASCII only: Turkish İ/ı do not round-trip through lower(), which would break uniqueness.
Username = Annotated[
    str,
    StringConstraints(min_length=3, max_length=30, pattern=r"^[A-Za-z0-9_.]+$", to_lower=True),
]


class Registration(Credentials):
    username: Username


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    username: str
    created_at: datetime


class AuthResult(BaseModel):
    """Returned by login, so the client needs no extra /auth/me call."""

    access_token: str
    token_type: str = "bearer"
    user: UserOut


class EmailVerification(BaseModel):
    token: str


class VerificationResend(BaseModel):
    email: EmailStr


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


@router.post("/login", response_model=AuthResult)
def login(credentials: Credentials, db: DbSession) -> AuthResult:
    user = db.scalar(select(User).where(User.email == credentials.email.lower()))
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
