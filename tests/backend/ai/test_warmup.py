"""Waking the opponent's server before it is needed. No network is used: a local fake server
stands in for the endpoint."""

from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

import pytest
from fastapi.testclient import TestClient

from app.ai import warmup
from app.api import games
from app.config import settings

Headers = dict[str, str]


class HealthServer:
    def __init__(self) -> None:
        self.requests: list[tuple[str, str | None]] = []
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                fake.requests.append((self.path, self.headers["Authorization"]))
                self.send_response(200)
                self.send_header("Content-Length", "0")
                self.end_headers()

            def log_message(self, *args: object) -> None:
                pass

        self.http = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.http.server_port}/health"


@pytest.fixture
def endpoint(monkeypatch: pytest.MonkeyPatch):
    fake = HealthServer()
    thread = Thread(target=fake.http.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    monkeypatch.setattr(warmup, "_last_wake", float("-inf"))
    monkeypatch.setattr(settings, "opponent_provider", "openai-compatible")
    monkeypatch.setattr(settings, "opponent_api_key", "endpoint-key")
    monkeypatch.setattr(settings, "opponent_warmup_url", fake.url)
    yield fake
    fake.http.shutdown()
    thread.join()
    fake.http.server_close()


def wake() -> None:
    thread = warmup.wake_opponent()
    assert thread is not None
    thread.join(timeout=5)


def test_a_wake_up_requests_the_url_without_the_key(endpoint: HealthServer) -> None:
    wake()

    assert endpoint.requests == [("/health", None)]


def test_one_wake_up_a_minute_is_enough(endpoint: HealthServer) -> None:
    wake()

    assert warmup.wake_opponent() is None
    assert len(endpoint.requests) == 1


@pytest.mark.parametrize(
    ("setting", "value"), [("opponent_warmup_url", ""), ("opponent_provider", "mock")]
)
def test_no_wake_up_without_a_url_or_with_the_mock(
    endpoint: HealthServer, monkeypatch: pytest.MonkeyPatch, setting: str, value: str
) -> None:
    monkeypatch.setattr(settings, setting, value)

    assert warmup.wake_opponent() is None
    assert endpoint.requests == []


def test_a_failed_wake_up_is_only_logged(
    endpoint: HealthServer, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setattr(settings, "opponent_warmup_url", "http://127.0.0.1:9/health")

    wake()

    assert "Opponent warm-up failed" in caplog.text


def test_starting_a_game_and_choosing_a_side_wake_the_opponent(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []
    monkeypatch.setattr(games, "wake_opponent", lambda: calls.append("wake"))

    start_game(side="for")

    assert calls == ["wake", "wake"]
