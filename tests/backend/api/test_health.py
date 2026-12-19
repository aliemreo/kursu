from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["llm_provider"] == "mock"


def test_health_reports_the_providers_in_use(monkeypatch) -> None:
    """The load tests (tests/load) refuse to run unless both are "mock" (ADR 0025)."""
    from app.config import settings

    body = client.get("/api/v1/health").json()
    assert (body["opponent_provider"], body["judge_provider"]) == ("mock", "mock")

    monkeypatch.setattr(settings, "judge_provider", "openai-compatible")
    body = client.get("/api/v1/health").json()
    assert (body["opponent_provider"], body["judge_provider"]) == ("mock", "openai-compatible")
