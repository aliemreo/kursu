"""The limits of the database connections (app/db.py)."""

import socket
import time

import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

from app.config import settings
from app.db import engine_options


def test_postgresql_gets_the_pool_and_connection_limits(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "database_connect_timeout_seconds", 7)

    options = engine_options("postgresql://kursu@db.example/kursu")

    assert options["connect_args"] == {"connect_timeout": 7}
    assert options["pool_size"] == settings.database_pool_size
    assert options["pool_timeout"] == settings.database_pool_timeout_seconds


def test_sqlite_gets_no_limits() -> None:
    assert engine_options("sqlite:///./demo.sqlite") == {}


def test_a_database_that_does_not_answer_fails_a_request_in_time(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A host that accepts the connection and then stays silent: without the limit the request
    waited for minutes, long after the client gave up (15 s)."""
    monkeypatch.setattr(settings, "database_connect_timeout_seconds", 2)
    with socket.create_server(("127.0.0.1", 0)) as silent:
        url = f"postgresql+psycopg://kursu@127.0.0.1:{silent.getsockname()[1]}/kursu"
        engine = create_engine(url, **engine_options(url))
        started = time.monotonic()
        with pytest.raises(OperationalError):
            engine.connect()

    assert time.monotonic() - started < 10
