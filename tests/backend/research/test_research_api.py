"""The study room API (ADR 0012) with the mock provider: access, validation, shape, filters."""

from pathlib import Path
from typing import Any

import pytest
import yaml
from fastapi.testclient import TestClient

from app.config import settings
from app.content import TOPICS
from app.research.topics import CAP_TOPICS, GAME_PRESETS
from app.speeches import SPEECHES

CONTRACT = Path(__file__).parents[3] / "contracts" / "openapi.yaml"
SEARCH = "/api/v1/research/search"


@pytest.fixture(autouse=True)
def mock_provider(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "research_provider", "mock")
    monkeypatch.setattr(settings, "research_show_speaker_names", True)


def required(schema_name: str) -> set[str]:
    """Required properties of a contract schema, through allOf and $ref."""
    schemas = yaml.safe_load(CONTRACT.read_text(encoding="utf-8"))["components"]["schemas"]

    def collect(schema: dict[str, Any]) -> set[str]:
        if "$ref" in schema:
            return collect(schemas[schema["$ref"].rsplit("/", 1)[1]])
        names = set(schema.get("required", []))
        for part in schema.get("allOf", []):
            names |= collect(part)
        return names

    return collect(schemas[schema_name])


def search(client: TestClient, headers: dict[str, str], **params: Any):
    return client.get(SEARCH, params=params, headers=headers)


# ---------------------------------------------------------------- overview


def test_overview_is_public_and_covers_every_catalog_topic(client: TestClient) -> None:
    response = client.get("/api/v1/research/overview")

    assert response.status_code == 200
    body = response.json()
    assert required("ResearchOverview") <= body.keys()
    assert body["source"]["licence"] == "CC BY 4.0"
    assert body["coverage"] == {"date_from": "2011-06-28", "date_to": "2022-11-17"}
    assert [t["topic_id"] for t in body["game_topics"]] == list(TOPICS)
    for entry in body["game_topics"]:
        assert entry["queries"]
        positions = {e["position"] for e in entry["excerpts"]}
        assert positions == {"for", "against"}
        for excerpt in entry["excerpts"]:
            assert excerpt["speaker"] in ("Milletvekili", "Bakan")


def test_topics_match_the_contract_and_leave_out_mix_and_other(client: TestClient) -> None:
    contract = yaml.safe_load(CONTRACT.read_text(encoding="utf-8"))
    enum = contract["components"]["schemas"]["ResearchTopic"]["enum"]
    topics = client.get("/api/v1/research/overview").json()["topics"]

    assert sorted(t["id"] for t in topics) == sorted(enum) == sorted(t.id for t in CAP_TOPICS)
    assert not {"Karışık", "Diğer"} & {t["label"] for t in topics}


def test_every_catalog_topic_has_a_study_room_preset() -> None:
    assert set(GAME_PRESETS) == set(TOPICS)


# ---------------------------------------------------------------- access and validation


def test_search_and_speeches_need_a_login(client: TestClient) -> None:
    speech = "/api/v1/research/speeches/tbmm-2022-10-05sit01spe0168"
    for path in (f"{SEARCH}?q=toplu taşıma", speech):
        response = client.get(path)
        assert response.status_code == 401
        assert response.json()["code"] == "NOT_AUTHENTICATED"


@pytest.mark.parametrize(
    "params",
    [
        {"q": "ab"},
        {"q": "   ab   "},
        {"q": "x" * 301},
        {"q": "toplu taşıma", "k": 0},
        {"q": "toplu taşıma", "k": 11},
        {"q": "toplu taşıma", "side": "for"},
        {"q": "toplu taşıma", "topic": "mix"},
        {"q": "toplu taşıma", "date_from": "2016-13-01"},
        {"q": "toplu taşıma", "date_from": "2020-01-01", "date_to": "2019-12-31"},
    ],
)
def test_invalid_searches_are_rejected(client: TestClient, player, params) -> None:
    assert search(client, player, **params).status_code == 422


def test_speech_ids_are_checked_before_any_lookup(client: TestClient, player) -> None:
    response = client.get("/api/v1/research/speeches/../../etc", headers=player)
    assert response.status_code in (404, 422)
    response = client.get("/api/v1/research/speeches/tbmm-2022-10-05", headers=player)
    assert response.status_code == 422


# ---------------------------------------------------------------- mock provider


def test_search_returns_both_sides_in_the_contract_shape(client: TestClient, player) -> None:
    response = search(client, player, q="öğrencilere ücretsiz toplu taşıma", k=2)

    assert response.status_code == 200
    body = response.json()
    assert body["query"] == "öğrencilere ücretsiz toplu taşıma"
    sides = [hit["side"] for hit in body["results"]]
    assert sides == ["government", "government", "opposition", "opposition"]
    for hit in body["results"]:
        assert required("ResearchHit") <= hit.keys()
        assert hit["excerpt"] in hit["passage"]
        assert hit["passage_id"] in hit["para_ids"]
        assert hit["passage_id"].startswith(hit["speech_id"])
        # The curated excerpts show speakers by role only (ADR 0006).
        assert hit["speaker_name"] is None and hit["party"] is None


def test_search_text_is_trimmed(client: TestClient, player) -> None:
    assert search(client, player, q="  yeşil alan  ").json()["query"] == "yeşil alan"


def test_filters_narrow_the_results(client: TestClient, player) -> None:
    only_opposition = search(client, player, q="toplu taşıma ulaşım", side="opposition").json()
    assert {h["side"] for h in only_opposition["results"]} == {"opposition"}

    energy = search(client, player, q="enerji arz güvenliği", topic="energy").json()["results"]
    assert energy and {h["topic"] for h in energy} == {"energy"}

    year = {"date_from": "2022-01-01", "date_to": "2022-12-31"}
    in_2022 = search(client, player, q="toplu taşıma ulaşım öğrenci", **year).json()["results"]
    assert in_2022 and all(h["date"].startswith("2022") for h in in_2022)


def test_a_search_with_no_match_is_empty_not_an_error(client: TestClient, player) -> None:
    response = search(client, player, q="zzzz qqqq")
    assert response.status_code == 200
    assert response.json()["results"] == []


def test_a_speech_is_returned_paragraph_by_paragraph(client: TestClient, player) -> None:
    curated = SPEECHES[0]
    speech_id = curated.speech_id.split("par")[0]

    response = client.get(f"/api/v1/research/speeches/{speech_id}", headers=player)

    assert response.status_code == 200
    body = response.json()
    assert required("ResearchSpeech") <= body.keys()
    assert body["paragraphs"][0] == {"id": curated.speech_id, "text": curated.excerpt}


def test_an_unknown_speech_is_not_found(client: TestClient, player) -> None:
    unknown = "/api/v1/research/speeches/tbmm-2011-01-01sit01spe0001"
    response = client.get(unknown, headers=player)
    assert response.status_code == 404
    assert response.json()["code"] == "SPEECH_NOT_FOUND"


def test_health_reports_the_research_provider(client: TestClient) -> None:
    assert client.get("/api/v1/health").json()["research_provider"] == "mock"
