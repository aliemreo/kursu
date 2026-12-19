"""The load-test accounts script (backend/scripts/load_users.py, tests/load): it creates verified
players and deletes them with their games, and never touches another player."""

import importlib.util
import sys
from pathlib import Path

import pytest
from sqlalchemy import Engine, select
from sqlalchemy.orm import sessionmaker

from app import models
from app.security import verify_password

SCRIPT = Path(__file__).resolve().parents[3] / "backend" / "scripts" / "load_users.py"


@pytest.fixture
def load_users(engine: Engine, monkeypatch: pytest.MonkeyPatch):
    spec = importlib.util.spec_from_file_location("load_users", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    monkeypatch.setattr(
        module, "SessionLocal", sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    )
    monkeypatch.setenv("LOAD_TEST_PASSWORD", "load-test-1")
    yield module
    sys.modules.pop(spec.name, None)


def usernames(engine: Engine) -> set[str]:
    with sessionmaker(bind=engine)() as db:
        return set(db.scalars(select(models.User.username)))


def test_creates_verified_players_that_can_log_in(load_users, engine: Engine) -> None:
    load_users.create(3)
    load_users.create(3)  # again: nothing is created twice
    with sessionmaker(bind=engine)() as db:
        players = db.scalars(select(models.User).order_by(models.User.username)).all()
    assert [p.username for p in players] == ["loadtest_0001", "loadtest_0002", "loadtest_0003"]
    assert all(p.email_verified_at is not None for p in players)
    assert verify_password("load-test-1", players[0].password_hash)


def test_deletes_only_load_test_players_and_their_games(load_users, engine: Engine) -> None:
    load_users.create(2)
    with sessionmaker(bind=engine)() as db:
        # Names a real player could have: "_" must not act as a wildcard.
        for name in ("loadtest1", "loadtestx_ali", "ali"):
            db.add(models.User(username=name, email=f"{name}@example.com", password_hash="x"))
        db.commit()
        owner = db.scalar(select(models.User).where(models.User.username == "loadtest_0001"))
        db.add(models.Game(owner_id=owner.id, catalog_version="test", metrics={}))
        db.commit()
    assert load_users.count_players() == 2

    load_users.remove()

    assert usernames(engine) == {"loadtest1", "loadtestx_ali", "ali"}
    with sessionmaker(bind=engine)() as db:
        assert db.scalar(select(models.Game)) is None
