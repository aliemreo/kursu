from collections.abc import Iterator
from typing import Any

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings


class Base(DeclarativeBase):
    """Base class for all ORM models."""


def engine_options(database_url: str) -> dict[str, Any]:
    """The pool and connection limits of one process. Each Uvicorn worker has its own pool:
    workers x (DATABASE_POOL_SIZE + DATABASE_MAX_OVERFLOW) connections at most, which the
    database must allow (ADR 0025). SQLite (local development, tests) keeps SQLAlchemy's own
    pool and has no connection to wait for."""
    if database_url.startswith("sqlite"):
        return {}
    return {
        "pool_size": settings.database_pool_size,
        "max_overflow": settings.database_max_overflow,
        "pool_timeout": settings.database_pool_timeout_seconds,
        "connect_args": {"connect_timeout": settings.database_connect_timeout_seconds},
    }


engine = create_engine(
    settings.database_url, pool_pre_ping=True, **engine_options(settings.database_url)
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Request-scoped database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
