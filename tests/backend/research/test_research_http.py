"""The http research provider against a fake retrieval service (rag/app/api.py's interface).
No index, model or network is used."""

import json
import socket
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.config import settings

SEARCH = "/api/v1/research/search"
PASSAGE = (
    "Sayın Başkan, değerli milletvekilleri; bugün burada önemli bir konuyu konuşuyoruz. "
    "Asgari ücret 2016 yılında net 1.300 liraya çıkarılmıştır ve bu artışın yükünü küçük "
    "işletmelere bırakmadık. İşverene destek verdik. " + "Bu konuda başka şeyler de söylendi. " * 12
)


def hit(**changes: Any) -> dict[str, Any]:
    item = {
        "passage_id": "tbmm-2015-12-23sit07spe0350-c01",
        "speech_id": "tbmm-2015-12-23sit07spe0350",
        "date": "2015-12-23",
        "side": "government",
        "topic": "Labor",
        "topic_tr": "Çalışma",
        "speaker_name": "Naci Ağbal",
        "party": "AKP",
        "minister": True,
        "para_ids": ["tbmm-2015-12-23sit07spe0350par0001"],
        "text": PASSAGE,
    }
    return item | changes


class FakeHTTPServer(ThreadingHTTPServer):
    """Joins its request threads on server_close. ThreadingHTTPServer runs them as daemons and does
    not wait: a reply still sleeping after its client timed out (the slow-service test) then wrote
    to stderr while the interpreter shut down, and CI aborted after every test had passed."""

    daemon_threads = False

    def handle_error(self, request: Any, client_address: Any) -> None:
        # A client that timed out has closed the connection; the late reply has nowhere to go.
        if not isinstance(sys.exc_info()[1], ConnectionError):
            super().handle_error(request, client_address)


class FakeService:
    """Answers like rag/app/api.py; `answer` overrides the next search reply (status, body)."""

    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.answer: tuple[int, Any] | None = None
        self.delay = 0.0
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def reply(self, status: int, body: Any) -> None:
                data = body.encode() if isinstance(body, str) else json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_POST(self) -> None:
                fake.requests.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                time.sleep(fake.delay)
                if fake.answer:
                    self.reply(*fake.answer)
                    return
                self.reply(
                    200,
                    {"results": [hit(), hit(passage_id="p2", side="opposition", minister=False,
                                     speaker_name="Ad Soyad", party="BDP;DBP", topic="Mix")]},
                )

            def do_GET(self) -> None:
                if not self.path.endswith("tbmm-2015-12-23sit07spe0350"):
                    self.reply(404, {"detail": "Speech not found"})
                    return
                skip = ("passage_id", "para_ids", "text")
                body = {k: v for k, v in hit().items() if k not in skip}
                body["paragraphs"] = [{"id": "tbmm-2015-12-23sit07spe0350par0001", "text": PASSAGE}]
                self.reply(200, body)

            def log_message(self, *args: object) -> None:
                pass

        self.http = FakeHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.http.server_address[1]}"


@pytest.fixture
def service(monkeypatch: pytest.MonkeyPatch):
    fake = FakeService()
    thread = Thread(target=fake.http.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    monkeypatch.setattr(settings, "research_provider", "http")
    monkeypatch.setattr(settings, "research_base_url", fake.url)
    monkeypatch.setattr(settings, "research_timeout_seconds", 2.0)
    monkeypatch.setattr(settings, "research_show_speaker_names", True)
    yield fake
    fake.http.shutdown()
    fake.http.server_close()


def test_results_are_mapped_to_the_contract(client: TestClient, player, service) -> None:
    response = client.get(SEARCH, params={"q": "2016 asgari ücret artışı", "k": 3}, headers=player)

    assert response.status_code == 200
    first, second = response.json()["results"]
    assert first["speaker"] == "Bakan" and second["speaker"] == "Milletvekili"
    assert (first["speaker_name"], first["party"]) == ("Naci Ağbal", "AKP")
    assert second["party"] == "BDP;DBP"  # shown as the record has it
    assert first["topic"] == "labor" and second["topic"] is None  # Mix is no research topic
    assert first["passage"] == PASSAGE
    assert first["excerpt"] in PASSAGE and len(first["excerpt"]) < len(PASSAGE)
    assert "Asgari ücret 2016" in first["excerpt"]


def test_the_service_gets_the_filters_in_its_own_terms(client: TestClient, player, service) -> None:
    client.get(
        SEARCH,
        params={"q": "asgari ücret", "topic": "labor", "date_from": "2016-01-01", "k": 4},
        headers=player,
    )
    client.get(SEARCH, params={"q": "asgari ücret", "side": "other"}, headers=player)

    both, other = service.requests
    assert both == {
        "query": "asgari ücret",
        "k": 4,
        "sides": ["government", "opposition"],
        "topic": "Labor",
        "date_from": "2016-01-01",
        "date_to": None,
    }
    assert other["sides"] == ["other"] and other["k"] == 5


def test_names_and_parties_can_be_switched_off(
    client: TestClient, player, service, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "research_show_speaker_names", False)

    hits = client.get(SEARCH, params={"q": "asgari ücret"}, headers=player).json()["results"]
    speech = client.get(
        "/api/v1/research/speeches/tbmm-2015-12-23sit07spe0350", headers=player
    ).json()

    assert all(h["speaker_name"] is None and h["party"] is None for h in hits)
    assert hits[0]["speaker"] == "Bakan"  # the role stays
    assert speech["speaker_name"] is None and speech["party"] is None


@pytest.mark.parametrize(
    "answer", [(500, {"detail": "boom"}), (200, "not json"), (200, {"results": [{"side": "x"}]})]
)
def test_a_failing_service_answers_503(client: TestClient, player, service, answer) -> None:
    service.answer = answer

    response = client.get(SEARCH, params={"q": "asgari ücret"}, headers=player)

    assert response.status_code == 503
    assert response.json()["code"] == "RESEARCH_UNAVAILABLE"


def test_a_slow_service_times_out_with_503(
    client: TestClient, player, service, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "research_timeout_seconds", 0.2)
    service.delay = 0.6

    response = client.get(SEARCH, params={"q": "asgari ücret"}, headers=player)

    assert response.status_code == 503
    assert response.json()["code"] == "RESEARCH_UNAVAILABLE"


def test_a_stopped_service_answers_503(
    client: TestClient, player, monkeypatch: pytest.MonkeyPatch
) -> None:
    with socket.socket() as sock:  # a port nothing listens on
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    monkeypatch.setattr(settings, "research_provider", "http")
    monkeypatch.setattr(settings, "research_base_url", f"http://127.0.0.1:{port}")

    speech = "/api/v1/research/speeches/tbmm-2015-12-23sit07spe0350"
    for path in (f"{SEARCH}?q=asgari ücret", speech):
        response = client.get(path, headers=player)
        assert response.status_code == 503
        assert response.json()["code"] == "RESEARCH_UNAVAILABLE"


def test_speeches_come_through_and_unknown_ones_are_not_found(
    client: TestClient, player, service
) -> None:
    found = client.get("/api/v1/research/speeches/tbmm-2015-12-23sit07spe0350", headers=player)
    missing = client.get("/api/v1/research/speeches/tbmm-2015-12-23sit07spe0999", headers=player)

    assert found.status_code == 200
    assert found.json()["paragraphs"][0]["text"] == PASSAGE
    assert found.json()["speaker"] == "Bakan"
    assert missing.status_code == 404
    assert missing.json()["code"] == "SPEECH_NOT_FOUND"
