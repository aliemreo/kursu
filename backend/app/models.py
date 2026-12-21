import uuid
from datetime import date, datetime
from typing import Any

from sqlalchemy import (
    JSON,
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    false,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

# The longest name a player can give a game (contract GameRename).
GAME_NAME_MAX_LENGTH = 60


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    # Stored lowercased so that uniqueness is case-insensitive.
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    # Public name, shown instead of the email; also stored lowercased.
    username: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    # Copied into every access token; logout increments it, which invalidates every token
    # issued before (on all devices).
    token_version: Mapped[int] = mapped_column(Integer, default=0, server_default=text("0"))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    # Set when the link in the verification email is opened; the account can log in only then.
    email_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # When the last verification email was sent, so that resending is limited to one a minute.
    verification_sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # When the last password reset email was sent, so that it is limited to one a minute.
    password_reset_sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Game(Base):
    __tablename__ = "games"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    owner_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), index=True)
    # The player's name for the game; None: the client shows its default ("Oyun 3").
    name: Mapped[str | None] = mapped_column(String(GAME_NAME_MAX_LENGTH))
    status: Mapped[str] = mapped_column(String(16), default="active")
    current_session: Mapped[int] = mapped_column(Integer, default=1)
    # Topic catalog the sessions were created from (app.content.CATALOG_VERSION).
    catalog_version: Mapped[str] = mapped_column(String(32))
    # Current value per metric id; metric names and bounds live in app.content.
    metrics: Mapped[dict[str, float]] = mapped_column(JSON)
    final_score: Mapped[float | None] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    sessions: Mapped[list["DebateSession"]] = relationship(
        back_populates="game", order_by="DebateSession.session_no", cascade="all, delete-orphan"
    )


class DebateSession(Base):
    """One topic debated over a fixed number of rounds (named so it is not confused with
    the database session)."""

    __tablename__ = "debate_sessions"
    __table_args__ = (UniqueConstraint("game_id", "session_no"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    game_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("games.id", ondelete="CASCADE"))
    session_no: Mapped[int] = mapped_column(Integer)
    topic_id: Mapped[str] = mapped_column(String(64))
    # The topic as the player saw it when the game was created (schemas.Topic), so a later
    # catalog change never alters a running or finished game.
    topic: Mapped[dict[str, Any]] = mapped_column(JSON)
    # Null until the player chooses a side.
    player_side: Mapped[str | None] = mapped_column(String(8))
    # One of schemas.SessionStatus; the longest value is 19 characters.
    status: Mapped[str] = mapped_column(String(24), default="pending")
    max_rounds: Mapped[int] = mapped_column(Integer)

    game: Mapped[Game] = relationship(back_populates="sessions")
    turns: Mapped[list["Turn"]] = relationship(
        back_populates="session", order_by="Turn.seq", cascade="all, delete-orphan"
    )
    verdict: Mapped["Verdict | None"] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )

    @property
    def rounds_played(self) -> int:
        return sum(1 for turn in self.turns if turn.speaker == "player")


class Turn(Base):
    __tablename__ = "turns"
    # The unique sequence number stops two concurrent requests from storing the same turn; the
    # unique client turn id stops a resent player turn from being stored twice.
    __table_args__ = (
        UniqueConstraint("session_id", "seq"),
        UniqueConstraint("session_id", "client_turn_id", name="uq_turns_session_client_turn"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    session_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("debate_sessions.id", ondelete="CASCADE")
    )
    seq: Mapped[int] = mapped_column(Integer)
    speaker: Mapped[str] = mapped_column(String(16))
    # Sent by the client with a player turn (TurnRequest.client_turn_id); null for the opponent.
    client_turn_id: Mapped[uuid.UUID | None] = mapped_column(Uuid)
    text: Mapped[str] = mapped_column(Text)
    citations: Mapped[list[dict[str, Any]]] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    session: Mapped[DebateSession] = relationship(back_populates="turns")


class Verdict(Base):
    """The validated judge result of a session. The primary key allows one per session, so a
    repeated evaluation can never store or apply a second one."""

    __tablename__ = "verdicts"

    session_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("debate_sessions.id", ondelete="CASCADE"), primary_key=True
    )
    # One of schemas.ResultKind.
    result_kind: Mapped[str] = mapped_column(String(16))
    # The judge's two reports, stored as returned (JudgeQualitative / JudgeQuantitative).
    # quantitative is null when stage 2 was skipped or produced no valid report.
    qualitative: Mapped[dict[str, Any]] = mapped_column(JSON)
    quantitative: Mapped[dict[str, Any] | None] = mapped_column(JSON(none_as_null=True))
    rejection_reason: Mapped[str | None] = mapped_column(Text)
    # The winning side, whose policy is adopted.
    adopted_side: Mapped[str] = mapped_column(String(8))
    # One schemas.MetricChange per metric, without the name: what the result does to the game,
    # computed once when the verdict is stored.
    metric_changes: Mapped[list[dict[str, Any]]] = mapped_column(JSON)
    # Set when the result needs a look from the team: an outcome the topic does not cover, or
    # a stage 2 report that was rejected.
    needs_review: Mapped[bool] = mapped_column(Boolean, default=False, server_default=false())
    judge_model: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    session: Mapped[DebateSession] = relationship(back_populates="verdict")


class UiEventCount(Base):
    """How often a page was opened or a button clicked on one day (ADR 0026): a count per
    name and day, nothing about who did it."""

    __tablename__ = "ui_event_counts"

    # The day in Turkey (UTC+3).
    day: Mapped[date] = mapped_column(Date, primary_key=True)
    # "page" or "click" (contract UiEvent).
    kind: Mapped[str] = mapped_column(String(8), primary_key=True)
    name: Mapped[str] = mapped_column(String(64), primary_key=True)
    count: Mapped[int] = mapped_column(Integer, default=0, server_default=text("0"))
