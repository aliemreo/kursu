"""Load-test scenarios for Kürsü (WBS-6.1, NFR-11). See README.md for how to run them.

Two kinds of virtual player, both logged in once (logging in hashes a password on purpose
slowly, and a real player does it once):

- `Browser` only uses ordinary endpoints, the ones that call no model: its own games, the
  leaderboard, the topics. NFR-11: these answer within 1 s at the 95th percentile.
- `Debater` plays one-session games as the frontend does: chooses a side, writes a turn,
  reads the opponent's reply from the stream, and asks the judge at the end. Between turns it
  waits as long as a player takes to write.

The backend must run the mock opponent and judge (with MOCK_* latency for realistic model
times). The test checks /health first and stops unless both are "mock", so no paid model is
ever called. The study room's written answers are never requested.
"""

import itertools
import json
import os
import random
import time
import uuid

from locust import HttpUser, between, events, task
from locust.exception import StopUser

API = "/api/v1"
PASSWORD = os.environ.get("LOAD_TEST_PASSWORD", "")
ACCOUNTS = int(os.environ.get("LOAD_TEST_USERS", "200"))
# Seconds a player takes to write a turn, and to read the verdict before the next game.
WRITE_SECONDS = (
    float(os.environ.get("LOAD_WRITE_MIN", "8")),
    float(os.environ.get("LOAD_WRITE_MAX", "20")),
)
# How often a debater retries a busy answer before it gives up the game.
BUSY_TRIES = int(os.environ.get("LOAD_BUSY_TRIES", "10"))
TURN_TEXT = (
    "Bu önerge kısa vadede maliyetli görünse de uzun vadede hem bütçeye hem de vatandaşın "
    "gündelik hayatına katkı sağlar. Somut olarak, erişimi kolaylaştırdığımızda dar gelirli "
    "aileler en çok kazanan kesim olur; bu yüzden önergeyi destekliyorum."
)

_account = itertools.count(1)

# Every request on one line of LOAD_LOG (tests/load/run.py reads it): seconds since the start,
# name, milliseconds, HTTP status, and whether it failed. Locust's own CSV has percentiles only
# per request name, and the report needs them per group (ordinary, model).
# Line-buffered, so the log can be followed while a run goes.
_log = (
    open(os.environ["LOAD_LOG"], "w", encoding="utf-8", buffering=1)
    if os.environ.get("LOAD_LOG")
    else None
)
_started = time.monotonic()
if _log:
    _log.write("t,name,ms,status,failed\n")


@events.request.add_listener
def log_request(name, response_time, response, exception, **_kwargs) -> None:
    if _log:
        status = getattr(response, "status_code", 0) or 0
        failed = int(exception is not None)
        elapsed = time.monotonic() - _started
        _log.write(f"{elapsed:.3f},{name},{response_time:.1f},{status},{failed}\n")


@events.quitting.add_listener
def close_log(**_kwargs) -> None:
    if _log:
        _log.close()


@events.test_start.add_listener
def only_with_mock_models(environment, **_kwargs) -> None:
    """Stop before any load unless the backend runs the mock opponent and judge."""
    if not PASSWORD:
        environment.runner.quit()
        raise SystemExit("Set LOAD_TEST_PASSWORD (the password of the loadtest_ accounts).")
    import requests

    health = requests.get(f"{environment.host}{API}/health", timeout=10).json()
    providers = (health.get("opponent_provider"), health.get("judge_provider"))
    if providers != ("mock", "mock"):
        environment.runner.quit()
        raise SystemExit(
            f"Refusing to run: opponent/judge providers are {providers}, not mock. "
            "A load test with a real model would spend the model budget."
        )


class Player(HttpUser):
    abstract = True

    def on_start(self) -> None:
        number = next(_account)
        if number > ACCOUNTS:
            raise StopUser()  # more virtual players than load-test accounts
        email = f"loadtest-{number:04d}@loadtest.example.com"
        # A busy answer (503: too many logins at once) is tried again after its Retry-After, as a
        # player would; any other failure ends this virtual player.
        for _ in range(BUSY_TRIES):
            with self.client.post(
                f"{API}/auth/login",
                json={"email": email, "password": PASSWORD},
                name="login",
                catch_response=True,
            ) as response:
                if response.status_code == 503:
                    response.success()  # counted as busy in the report
                    time.sleep(float(response.headers.get("Retry-After", "5")))
                    continue
                if response.status_code != 200:
                    response.failure(f"HTTP {response.status_code}")
                    raise StopUser()
                break
        else:
            raise StopUser()
        self.client.headers["Authorization"] = f"Bearer {response.json()['access_token']}"


class Browser(Player):
    """Ordinary pages: what a player opens between debates. NFR-11 applies to all of these.
    A player waits 1-3 s between pages; LOAD_THINK_MIN/MAX change that, for example to 0.1-0.5 s
    for a throughput test, where one virtual player stands for several real ones."""

    wait_time = between(
        float(os.environ.get("LOAD_THINK_MIN", "1")), float(os.environ.get("LOAD_THINK_MAX", "3"))
    )

    @task(3)
    def games(self) -> None:
        self.client.get(f"{API}/games", name="ordinary: games")

    @task(2)
    def leaderboard(self) -> None:
        self.client.get(f"{API}/leaderboard", name="ordinary: leaderboard")

    @task(1)
    def topics(self) -> None:
        self.client.get(f"{API}/topics", name="ordinary: topics")

    @task(1)
    def game_config(self) -> None:
        self.client.get(f"{API}/game-config", name="ordinary: game-config")

    @task(1)
    def me(self) -> None:
        self.client.get(f"{API}/auth/me", name="ordinary: me")


class Debater(Player):
    """A player in a debate. Each task plays one whole one-session game."""

    wait_time = between(2, 5)
    # With Browser in the same run: LOAD_DEBATERS of the virtual players debate, the rest browse.
    fixed_count = int(os.environ.get("LOAD_DEBATERS", "0"))

    @task
    def play_a_game(self) -> None:
        game = self.client.post(
            f"{API}/games", json={"session_count": 1}, name="ordinary: new game"
        )
        if game.status_code != 201:
            return
        game_id = game.json()["id"]
        base = f"{API}/games/{game_id}/sessions/1"
        session = self.client.post(f"{base}/side", json={"side": "for"}, name="ordinary: side")
        if session.status_code != 200:
            return
        state = session.json()
        while state["status"] in ("awaiting_player", "awaiting_opponent"):
            if state["status"] == "awaiting_player":
                time.sleep(random.uniform(*WRITE_SECONDS))
                turn = self.client.post(
                    f"{base}/turns",
                    json={
                        "text": TURN_TEXT,
                        "client_turn_id": str(uuid.uuid4()),
                        "opponent_reply": "deferred",
                    },
                    name="ordinary: player turn",
                )
                if turn.status_code not in (200, 201):
                    return
                state = turn.json()["session"]
            else:
                state = self.opponent(base)
                if state is None:
                    return
        for _ in range(BUSY_TRIES):
            if state["status"] != "awaiting_evaluation":
                break
            with self.client.post(
                f"{base}/evaluation", name="model: evaluation", catch_response=True, timeout=130
            ) as response:
                if response.status_code == 503 and response.json().get("code") == "SERVER_BUSY":
                    response.success()
                    time.sleep(float(response.headers.get("Retry-After", "5")))
                    continue
                break

    def opponent(self, base: str) -> dict | None:
        """The opponent's reply from the stream, read to the end as the frontend does; the
        recorded time is the whole reply. A busy answer (503 SERVER_BUSY) is retried after its
        Retry-After, as a player would, up to BUSY_TRIES times."""
        for _ in range(BUSY_TRIES):
            state = self.stream_once(base)
            if state != "busy":
                return state
        return None

    def stream_once(self, base: str) -> dict | str | None:
        with self.client.post(
            f"{base}/opponent-turn/stream",
            name="model: opponent stream",
            catch_response=True,
            timeout=130,
        ) as response:
            if response.status_code == 503 and response.json().get("code") == "SERVER_BUSY":
                response.success()  # the gate did its job; counted as Busy in the report
                time.sleep(float(response.headers.get("Retry-After", "5")))
                return "busy"
            if response.status_code != 200:
                response.failure(f"HTTP {response.status_code}")
                return None
            event, done = None, None
            for line in response.text.splitlines():
                if line.startswith("event: "):
                    event = line.removeprefix("event: ")
                elif line.startswith("data: ") and event in ("done", "error"):
                    done = (event, json.loads(line.removeprefix("data: ")))
            if done is None or done[0] == "error":
                response.failure(f"stream ended with {done[1] if done else 'nothing'}")
                return None
            return done[1]["session"]
