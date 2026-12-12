"""The opponent's reply as server-sent events while it is written (ADR 0009, contract 0.4.0)."""

import json
import time
import uuid
from collections.abc import Callable, Iterator

import pytest
from fastapi.testclient import TestClient

from app import ai
from app.config import settings

Headers = dict[str, str]


def deferred_turn(client: TestClient, headers: Headers, game_id: str):
    body = {
        "text": "Ulaşım ucuzlar.",
        "client_turn_id": str(uuid.uuid4()),
        "opponent_reply": "deferred",
    }
    return client.post(f"/api/v1/games/{game_id}/sessions/1/turns", json=body, headers=headers)


def stream(client: TestClient, headers: Headers, game_id: str):
    return client.post(f"/api/v1/games/{game_id}/sessions/1/opponent-turn/stream", headers=headers)


def events(response) -> list[tuple[str, dict]]:
    assert response.status_code == 200, response.text
    assert response.headers["content-type"].startswith("text/event-stream")
    parsed = []
    for block in response.text.strip().split("\n\n"):
        lines = dict(line.split(": ", 1) for line in block.split("\n"))
        parsed.append((lines["event"], json.loads(lines["data"])))
    return parsed


def text_of(parsed: list[tuple[str, dict]]) -> str:
    """The text a client shows from the delta and reset events."""
    shown = ""
    for kind, data in parsed:
        if kind == "delta":
            shown += data["text"]
        elif kind == "reset":
            shown = ""
    return shown


class ScriptedOpponent:
    """Streams the next script per try: a list of pieces, an exception, or a pause in seconds."""

    def __init__(self, *tries: list) -> None:
        self.tries = list(tries)
        self.calls = 0

    def reply(self, request: ai.OpponentRequest) -> ai.OpponentReply:
        raise AssertionError("the streaming endpoint must use stream()")

    def stream(self, request: ai.OpponentRequest) -> Iterator[str | ai.OpponentReply]:
        self.calls += 1
        for item in self.tries.pop(0):
            if isinstance(item, Exception):
                raise item
            if isinstance(item, float):
                time.sleep(item)
            else:
                yield item


class PlainOpponent:
    """An opponent without stream(): the endpoint still works, with no delta events."""

    def reply(self, request: ai.OpponentRequest) -> ai.OpponentReply:
        return ai.OpponentReply(text="Düz yanıt.")


class DownOpponent:
    calls = 0

    def reply(self, request: ai.OpponentRequest) -> ai.OpponentReply:
        DownOpponent.calls += 1
        raise ai.OpponentUnavailable


@pytest.fixture
def use_opponent(monkeypatch: pytest.MonkeyPatch) -> Callable[[object], None]:
    monkeypatch.setattr(settings, "opponent_retries", 1)

    def use(opponent: object) -> None:
        monkeypatch.setattr(ai, "get_opponent", lambda: opponent)

    return use


def test_a_deferred_turn_waits_and_the_stream_delivers_the_stored_reply(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="for")["id"]

    sent = deferred_turn(client, player, game_id)
    assert sent.status_code == 201
    assert sent.json()["opponent_turn"] is None
    assert sent.json()["session"]["status"] == "awaiting_opponent"

    parsed = events(stream(client, player, game_id))

    kinds = [kind for kind, _ in parsed]
    assert kinds[-1] == "done" and kinds.count("delta") > 1 and "reset" not in kinds
    done = parsed[-1][1]
    assert text_of(parsed) == done["opponent_turn"]["text"]
    assert done["session"]["status"] == "awaiting_player"
    game = client.get(f"/api/v1/games/{game_id}", headers=player).json()
    assert game["sessions"][0] == done["session"]


def test_the_opening_can_be_streamed(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="against")["id"]

    parsed = events(stream(client, player, game_id))

    assert parsed[-1][0] == "done"
    assert parsed[-1][1]["opponent_turn"]["text"].startswith("Açılış konuşmamda")


def test_an_inline_turn_still_gets_its_reply_in_the_response(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="for")["id"]
    body = {"text": "Ulaşım ucuzlar.", "client_turn_id": str(uuid.uuid4())}

    response = client.post(f"/api/v1/games/{game_id}/sessions/1/turns", json=body, headers=player)

    assert response.json()["opponent_turn"]["speaker"] == "opponent"


def test_the_final_text_replaces_the_pieces(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
) -> None:
    use_opponent(ScriptedOpponent(["Birinci cümle. ", "Yarım", ai.OpponentReply("Birinci cümle.")]))
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)

    parsed = events(stream(client, player, game_id))

    assert text_of(parsed) == "Birinci cümle. Yarım"
    assert parsed[-1][1]["opponent_turn"]["text"] == "Birinci cümle."


def test_a_failed_try_is_reset_and_the_next_one_streams(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
) -> None:
    opponent = ScriptedOpponent(
        ["Yarıda ", ai.OpponentUnavailable()],
        ["İkinci ", "deneme.", ai.OpponentReply("İkinci deneme.")],
    )
    use_opponent(opponent)
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)

    parsed = events(stream(client, player, game_id))

    assert [kind for kind, _ in parsed] == ["delta", "reset", "delta", "delta", "done"]
    assert text_of(parsed) == "İkinci deneme."
    assert opponent.calls == 2


def test_a_try_that_runs_out_of_time_is_dropped(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(settings, "ai_timeout_seconds", 0.3)
    use_opponent(
        ScriptedOpponent(
            ["Yavaş ", 1.0, "kalan", ai.OpponentReply("Yavaş kalan.")],
            ["Hızlı.", ai.OpponentReply("Hızlı.")],
        )
    )
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)

    parsed = events(stream(client, player, game_id))

    assert [kind for kind, _ in parsed] == ["delta", "reset", "delta", "done"]
    assert parsed[-1][1]["opponent_turn"]["text"] == "Hızlı."


def test_when_every_try_fails_an_error_event_ends_the_stream_and_nothing_is_stored(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
) -> None:
    DownOpponent.calls = 0
    use_opponent(DownOpponent())
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)

    parsed = events(stream(client, player, game_id))

    assert parsed == [
        ("error", {"detail": "The opponent could not reply", "code": "OPPONENT_UNAVAILABLE"})
    ]
    assert DownOpponent.calls == 2
    session = client.get(f"/api/v1/games/{game_id}", headers=player).json()["sessions"][0]
    assert session["status"] == "awaiting_opponent" and len(session["turns"]) == 1


def test_an_opponent_without_streaming_still_answers(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
) -> None:
    use_opponent(PlainOpponent())
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)

    parsed = events(stream(client, player, game_id))

    assert [kind for kind, _ in parsed] == ["done"]
    assert parsed[0][1]["opponent_turn"]["text"] == "Düz yanıt."


def test_turn_errors_come_before_the_stream_as_json(
    client: TestClient,
    player: Headers,
    register: Callable[[str], Headers],
    start_game: Callable[..., dict],
) -> None:
    game_id = start_game(side="for")["id"]

    not_due = stream(client, player, game_id)
    someone_else = stream(client, register("baskasi"), game_id)
    anonymous = stream(client, {}, game_id)

    assert (not_due.status_code, not_due.json()["code"]) == (409, "NOT_YOUR_TURN")
    assert (someone_else.status_code, someone_else.json()["code"]) == (404, "GAME_NOT_FOUND")
    assert anonymous.status_code == 401


def test_each_try_is_logged_with_its_timing_but_no_debate_text(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_opponent: Callable[[object], None],
    caplog: pytest.LogCaptureFixture,
) -> None:
    use_opponent(
        ScriptedOpponent(
            ["Gizli ", ai.OpponentUnavailable()],
            ["Rakibin ", "gizli yanıtı.", ai.OpponentReply("Rakibin gizli yanıtı.")],
        )
    )
    game_id = start_game(side="for")["id"]
    deferred_turn(client, player, game_id)
    caplog.set_level("INFO", logger="app.game")

    events(stream(client, player, game_id))

    lines = [r.getMessage() for r in caplog.records if r.name == "app.game"]
    assert lines[0].startswith("Opponent stream try 1/2: unavailable after")
    assert lines[1].startswith("Opponent stream try 2/2: ok after")
    assert "first piece after" in lines[1] and "21 characters" in lines[1]
    assert not any(word in caplog.text for word in ("Gizli", "gizli", "Ulaşım"))
