"""Page-view and click counts (POST /events, contract 0.12.0, ADR 0026)."""

from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
import yaml
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api import events
from app.config import settings
from app.models import UiEventCount
from app.schemas import UI_CLICKS, UI_EVENTS_PER_BATCH, UI_PAGES

EVENTS = "/api/v1/events"
CONTRACT = Path(__file__).resolve().parents[3] / "contracts" / "openapi.yaml"
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def fresh_limiter() -> Iterator[None]:
    events.limiter.reset()
    yield
    events.limiter.reset()


def counts(db: Session) -> dict[tuple[str, str], int]:
    rows = db.execute(select(UiEventCount.kind, UiEventCount.name, UiEventCount.count)).all()
    return {(kind, name): count for kind, name, count in rows}


def send(client: TestClient, *items: tuple[str, str], headers: Headers | None = None):
    body = {"events": [{"kind": kind, "name": name} for kind, name in items]}
    return client.post(EVENTS, json=body, headers=headers or {})


def test_the_known_names_are_the_contracts() -> None:
    schemas = yaml.safe_load(CONTRACT.read_text(encoding="utf-8"))["components"]["schemas"]
    assert tuple(schemas["UiPageName"]["enum"]) == UI_PAGES
    assert tuple(schemas["UiClickName"]["enum"]) == UI_CLICKS
    assert schemas["UiEventBatch"]["properties"]["events"]["maxItems"] == UI_EVENTS_PER_BATCH


def test_events_add_up_per_name_and_day_without_an_account(
    client: TestClient, db_session: Session
) -> None:
    first = send(client, ("page", "/"), ("page", "/games/:gameId"), ("click", "turn-send"))
    second = send(client, ("page", "/"), ("click", "turn-send"), ("click", "turn-send"))

    assert first.status_code == second.status_code == 204
    assert counts(db_session) == {
        ("page", "/"): 2,
        ("page", "/games/:gameId"): 1,
        ("click", "turn-send"): 3,
    }


def test_unknown_names_are_dropped_without_an_error(
    client: TestClient, db_session: Session
) -> None:
    response = send(
        client,
        ("page", "/games/6a1f0c2e-0000-0000-0000-000000000000"),
        ("click", "/"),  # a page name is not a click
        ("click", "made-up-button"),
        ("page", "/leaderboard"),
    )
    assert response.status_code == 204
    assert counts(db_session) == {("page", "/leaderboard"): 1}


def test_a_batch_has_a_size_and_kinds(client: TestClient) -> None:
    assert send(client).status_code == 422
    assert send(client, *[("page", "/")] * (UI_EVENTS_PER_BATCH + 1)).status_code == 422
    assert send(client, ("scroll", "/")).status_code == 422
    assert send(client, ("page", "x" * 65)).status_code == 422


def test_an_address_may_send_only_so_many_batches_a_minute(
    client: TestClient, db_session: Session, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "ui_events_per_minute", 2)
    here = {"X-Real-IP": "203.0.113.7"}
    for _ in range(3):
        assert send(client, ("page", "/"), headers=here).status_code == 204
    assert counts(db_session) == {("page", "/"): 2}

    # Another address has its own limit.
    send(client, ("page", "/"), headers={"X-Real-IP": "203.0.113.8"})
    assert counts(db_session) == {("page", "/"): 3}


def test_the_admin_page_shows_the_most_opened_pages_and_clicks(
    client: TestClient,
    register: Callable[[str], Headers],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(settings, "admin_emails", "yonetici@example.com")
    admin = register("yonetici")
    send(client, ("page", "/leaderboard"), ("page", "/"), ("page", "/"), ("click", "logout"))

    ui = client.get("/api/v1/admin/stats", headers=admin).json()["ui"]

    expected = {
        "pages": [{"name": "/", "count": 2}, {"name": "/leaderboard", "count": 1}],
        "clicks": [{"name": "logout", "count": 1}],
    }
    assert ui == {"today": expected, "last_7_days": expected}
