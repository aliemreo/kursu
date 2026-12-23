"""Black box tests of the Kürsü API (Test Specification, Section 2.3.2), through HTTP only.

Two servers of the build under test, each with its own new SQLite database:
  A  the deterministic mock opponent and judge
  B  the real adapters against fake_model.py, which can be told to fail
usage: python run_bb.py BUILD_DIR WORK_DIR   (with the backend's virtual environment)
"""

import json
import os
import re
import secrets
import subprocess
import sys
import time
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx
import jwt

BUILD, WORK = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
HERE = Path(__file__).resolve().parent
SECRET = secrets.token_urlsafe(48)
PORT_A, PORT_B, PORT_FAKE = 8765, 8766, 8767
SEVEN = "abcdef" + "1"  # the shortest password the rule accepts
RESULTS = []
PROCS = []


class Server:
    def __init__(self, name, port, **settings):
        self.name, self.port = name, port
        self.log = WORK / f"server-{name}.log"
        self.log.unlink(missing_ok=True)
        db = WORK / f"bb-{name}.sqlite"
        db.unlink(missing_ok=True)
        self.env = (
            os.environ
            | {
                "KURSU_SETTINGS_FILE": "",
                "APP_ENV": "development",
                "JWT_SECRET": SECRET,
                "DATABASE_URL": f"sqlite:///{db.as_posix()}",
                "MAIL_BACKEND": "console",
                "PYTHONPATH": str(BUILD / "backend"),
                "PYTHONIOENCODING": "utf-8",
                "PYTHONDONTWRITEBYTECODE": "1",
            }
            | settings
        )
        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=BUILD / "backend",
            env=self.env,
            check=True,
            capture_output=True,
        )
        self.http = httpx.Client(base_url=f"http://127.0.0.1:{port}/api/v1", timeout=60)
        self.start()

    def start(self):
        self.proc = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", "--port", str(self.port)],
            cwd=BUILD / "backend",
            env=self.env,
            stdout=self.log.open("ab"),
            stderr=subprocess.STDOUT,
        )
        PROCS.append(self.proc)
        for _ in range(100):
            try:
                if self.http.get("/health").status_code == 200:
                    return
            except httpx.TransportError:
                time.sleep(0.2)
        raise RuntimeError(
            f"server {self.name} did not start: {self.log.read_text('utf-8')[-800:]}"
        )

    def stop(self):
        self.proc.terminate()
        self.proc.wait(10)

    def link(self, page, email):
        """The newest link to `page` that the console mail backend logged."""
        for _ in range(50):
            text = self.log.read_text("utf-8", errors="replace")
            greeting = f"Merhaba {email.split('@')[0]},"  # the log never holds the address
            block = text.rsplit(greeting, 1)[-1] if greeting in text else ""
            found = re.findall(rf"{page}\?token=([\w.\-]+)", block)
            if found:
                return found[-1]
            time.sleep(0.1)
        raise AssertionError(f"no {page} link was logged")


class Player:
    def __init__(self, server, name=None, verify=True, login=True):
        self.s = server
        self.name = name or "p" + secrets.token_hex(5)
        self.email = f"{self.name.lower()}@example.com"
        self.password = "a1" + secrets.token_hex(6)
        self.token = None
        self.registered = server.http.post(
            "/auth/register",
            json={"email": self.email, "username": self.name, "password": self.password},
        )
        if verify:
            token = server.link("verify-email", self.email)
            assert server.http.post("/auth/verify-email", json={"token": token}).status_code == 204
            if login:
                self.token = self.login().json()["access_token"]

    def login(self, password=None):
        return self.s.http.post(
            "/auth/login", json={"email": self.email, "password": password or self.password}
        )

    def call(self, method, path, body=None):
        headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
        return self.s.http.request(method, path, json=body, headers=headers)

    def new_game(self, count=1, **extra):
        r = self.call("POST", "/games", {"session_count": count, **extra})
        assert r.status_code == 201, r.text
        return r.json()

    def side(self, game, side, no=1):
        return self.call("POST", f"/games/{game['id']}/sessions/{no}/side", {"side": side})

    def turn(self, game, text, no=1, turn_id=None, reply="inline"):
        return self.call(
            "POST",
            f"/games/{game['id']}/sessions/{no}/turns",
            {"text": text, "client_turn_id": turn_id or str(uuid.uuid4()), "opponent_reply": reply},
        )

    def opponent(self, game, no=1):
        return self.call("POST", f"/games/{game['id']}/sessions/{no}/opponent-turn")

    def evaluate(self, game, no=1):
        return self.call("POST", f"/games/{game['id']}/sessions/{no}/evaluation")

    def get(self, game):
        return self.call("GET", f"/games/{game['id']}").json()

    def debate(self, game, text, no=1):
        assert self.side(game, "for", no).status_code == 200
        for _ in range(3):
            assert self.turn(game, text, no).status_code == 201
        return self.get(game)

    def play(self, text, count=1):
        game = self.new_game(count)
        for no in range(1, count + 1):
            self.debate(game, text, no)
            assert self.evaluate(game, no).status_code == 200
        return self.get(game)


LONG = "Bu önerge eğitime erişimi kolaylaştırır ve dar gelirli ailelerin yükünü azaltır. " * 12
SHORT = "Katılıyorum."


def test(id, flow, title, expected):
    def wrap(fn):
        def run():
            started = time.monotonic()
            try:
                actual, status = fn(), "Passed"
            except AssertionError as exc:
                actual, status = str(exc) or "assertion failed", "Failed"
            except Exception as exc:  # a fault of the test itself, not a verdict on the product
                actual, status = f"{type(exc).__name__}: {exc}", "Blocked"
            RESULTS.append(
                {
                    "id": id,
                    "flow": flow,
                    "title": title,
                    "expected": expected,
                    "actual": actual,
                    "status": status,
                    "seconds": round(time.monotonic() - started, 2),
                }
            )
            print(f"{id} {status:7} {title} -> {actual}")

        TESTS.append(run)
        return run

    return wrap


TESTS = []


def codes(responses, wanted, label=""):
    got = [r.status_code for r in responses]
    assert got == wanted, f"{label}{got} instead of {wanted}"
    return got


def error(r, status, code):
    body = r.json()
    assert (r.status_code, body.get("code")) == (status, code), f"{r.status_code} {body}"
    return f"{status} {code}"


def register(s, **changes):
    name = "u" + secrets.token_hex(5)
    body = {"email": f"{name}@example.com", "username": name, "password": SEVEN} | changes
    return s.http.post("/auth/register", json=body)


# --- Accounts -------------------------------------------------------------------------------


@test("BB-01", "UC-01 main", "Register at the lower bounds", "201, no token, verification email")
def _():
    name = "".join(secrets.choice("abcdefghjkmnp") for _ in range(3))
    r = register(A, username=name, email=f"{name}@example.com")
    assert r.status_code == 201 and "access_token" not in r.json(), r.text
    A.link("verify-email", f"{name}@example.com")
    return "201, no token, link sent"


@test("BB-02", "UC-01 A2", "Username length and characters", "30 accepted; 2, 31, space, ı refused")
def _():
    good = register(A, username="a" * 20 + secrets.token_hex(5))
    bad = [register(A, username=u) for u in ("ab", "a" * 31, "ali can", "ışıklı")]
    return str(codes([good, *bad], [201, 422, 422, 422, 422]))


@test("BB-03", "UC-01 A2", "New password rule", "7 with a digit accepted; 6, or no digit, refused")
def _():
    return str(
        codes([register(A, password=p) for p in (SEVEN, SEVEN[1:], "abcdefgh")], [201, 422, 422])
    )


@test("BB-04", "UC-01 A1", "Taken username or email; malformed email", "409, 409, 422")
def _():
    p = Player(A, verify=False)
    return str(
        codes(
            [
                register(A, username=p.name.upper()),
                register(A, email=p.email.upper()),
                register(A, email="not-an-email"),
            ],
            [409, 409, 422],
        )
    )


@test(
    "BB-05",
    "UC-02 main",
    "Log in before and after verification",
    "403 EMAIL_NOT_VERIFIED, then 200 with a token",
)
def _():
    p = Player(A, verify=False)
    first = error(p.login(), 403, "EMAIL_NOT_VERIFIED")
    token = A.link("verify-email", p.email)
    A.http.post("/auth/verify-email", json={"token": token})
    r = p.login()
    assert r.status_code == 200 and r.json()["access_token"], r.text
    return f"{first}, then 200 with a token"


@test("BB-06", "UC-02 A1", "Wrong password and unknown email", "The same 401 for both")
def _():
    p = Player(A)
    wrong = p.login(SEVEN + "x")
    unknown = A.http.post("/auth/login", json={"email": "nobody@example.com", "password": SEVEN})
    codes([wrong, unknown], [401, 401])
    assert wrong.json() == unknown.json(), "the two answers differ"
    return "401 twice, identical bodies"


@test("BB-07", "UC-02 A2", "Use a token after logging out", "401")
def _():
    p = Player(A)
    assert p.call("GET", "/games").status_code == 200
    codes([p.call("POST", "/auth/logout")], [204])
    return error(p.call("GET", "/games"), 401, "NOT_AUTHENTICATED")


@test("BB-08", "UC-02 E1", "Expired token during a game", "401; the game resumes unchanged")
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "for")
    p.turn(game, SHORT)
    before, good = p.get(game), p.token
    claims = jwt.decode(good, SECRET, algorithms=["HS256"], options={"verify_iat": False})
    claims["exp"] = datetime.now(UTC) - timedelta(minutes=1)
    p.token = jwt.encode(claims, SECRET, algorithm="HS256")
    refused = error(p.turn(game, SHORT), 401, "NOT_AUTHENTICATED")
    p.token = p.login().json()["access_token"]
    assert p.get(game) == before, "the game changed"
    return f"{refused}; game unchanged"


@test("BB-09", "Account (ADR 0019)", "Password reset link used twice", "204, then 400")
def _():
    p = Player(A)
    codes([A.http.post("/auth/forgot-password", json={"email": p.email})], [202])
    token = A.link("reset-password", p.email)
    new = {"token": token, "password": "yeni" + secrets.token_hex(4) + "1"}
    codes([A.http.post("/auth/reset-password", json=new)], [204])
    again = error(A.http.post("/auth/reset-password", json=new), 400, "INVALID_RESET_TOKEN")
    codes([p.call("GET", "/games"), p.login(), p.login(new["password"])], [401, 401, 200])
    return f"204, then {again}; old token and password refused"


# --- Starting a game ------------------------------------------------------------------------


@test(
    "BB-10",
    "UC-03 main",
    "Start games with 1 and 5 sessions",
    "Different topics, every metric 50, catalog version stored",
)
def _():
    p = Player(A)
    for count in (1, 5):
        game = p.new_game(count)
        topics = {s["topic"]["id"] for s in game["sessions"]}
        assert len(topics) == count, f"{len(topics)} topics"
        assert {m["value"] for m in game["metrics"]} == {50}, game["metrics"]
        assert game["catalog_version"] == "4.0" and game["sessions"][0]["max_rounds"] == 3
    return "1 and 5 different topics, metrics 50, catalog 4.0"


@test("BB-11", "UC-03 A2", "Session count outside 1-5 or not a whole number", "422, no game")
def _():
    p = Player(A)
    responses = [p.call("POST", "/games", {"session_count": c}) for c in (0, 6, "3", True, 2.5)]
    got = codes(responses, [422] * 5)
    assert p.call("GET", "/games").json() == [], "a game was created"
    return f"{got}, no game"


@test(
    "BB-12",
    "UC-03 main",
    "Chosen topics, valid and invalid",
    "Valid list kept in order; repeated, unknown or wrong length 422",
)
def _():
    p = Player(A)
    ids = ["school-meals", "public-transport"]
    game = p.new_game(2, topic_ids=ids)
    assert [s["topic"]["id"] for s in game["sessions"]] == ids
    for bad in (["school-meals"] * 2, ["school-meals", "no-such-topic"], ["school-meals"]):
        error(
            p.call("POST", "/games", {"session_count": 2, "topic_ids": bad}), 422, "INVALID_TOPICS"
        )
    return "order kept; 422 INVALID_TOPICS three times"


@test(
    "BB-13",
    "UC-03 A1",
    "Start a game while another is unfinished",
    "A new game; the earlier one is kept and can go on (ADR 0024)",
)
def _():
    p = Player(A)
    earlier = p.new_game()
    p.side(earlier, "for")
    p.turn(earlier, LONG)
    before = p.get(earlier)
    newer = p.new_game()
    assert p.get(earlier) == before, "the earlier game changed"
    listed = {g["id"] for g in p.call("GET", "/games").json()}
    assert listed == {earlier["id"], newer["id"]}, listed
    codes([p.turn(earlier, LONG)], [201])
    return "201; earlier game unchanged, listed and playable"


# --- The debate -----------------------------------------------------------------------------


@test(
    "BB-14",
    "UC-04 main",
    "Debate three rounds on the 'for' side",
    "Six alternating turns, then awaiting_evaluation",
)
def _():
    p = Player(A)
    session = p.debate(p.new_game(), LONG)["sessions"][0]
    speakers = [t["speaker"] for t in session["turns"]]
    assert speakers == ["player", "opponent"] * 3, speakers
    assert session["status"] == "awaiting_evaluation", session["status"]
    return "player, opponent x3; awaiting_evaluation"


@test("BB-15", "UC-04 A1", "Choose 'against'", "The opponent opens; the player closes")
def _():
    p = Player(A)
    game = p.new_game()
    assert p.side(game, "against").json()["next_speaker"] == "opponent"
    codes([p.opponent(game)], [201])
    for _ in range(3):
        codes([p.turn(game, LONG)], [201])
    speakers = [t["speaker"] for t in p.get(game)["sessions"][0]["turns"]]
    assert speakers == ["opponent", "player"] * 3, speakers
    return "opponent, player x3"


@test("BB-16", "UC-04 step 1", "Invalid side; side chosen twice", "422; 409 SIDE_ALREADY_CHOSEN")
def _():
    p = Player(A)
    game = p.new_game()
    codes([p.side(game, "neutral"), p.side(game, "for")], [422, 200])
    return "422; " + error(p.side(game, "against"), 409, "SIDE_ALREADY_CHOSEN")


@test("BB-17", "UC-04 main", "Turn text of 1 and 4000 characters", "Both stored")
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "for")
    codes([p.turn(game, "a"), p.turn(game, "b" * 4000)], [201, 201])
    lengths = [
        len(t["text"]) for t in p.get(game)["sessions"][0]["turns"] if t["speaker"] == "player"
    ]
    assert lengths == [1, 4000], lengths
    return "201, 201; lengths 1 and 4000"


@test("BB-18", "UC-04 A2", "Empty, blank and 4001-character text", "422; nothing stored")
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "for")
    got = codes([p.turn(game, t) for t in ("", "  \n ", "c" * 4001)], [422] * 3)
    assert p.get(game)["sessions"][0]["turns"] == [], "a turn was stored"
    return f"{got}; no turn stored"


@test("BB-19", "UC-04 A3", "The same turn sent twice", "201, then 200; stored once")
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "for")
    key = str(uuid.uuid4())
    first, second = p.turn(game, LONG, turn_id=key), p.turn(game, LONG, turn_id=key)
    codes([first, second], [201, 200])
    assert first.json()["player_turn"] == second.json()["player_turn"]
    assert len(p.get(game)["sessions"][0]["turns"]) == 2, "stored twice"
    return "201, 200; one player turn"


@test("BB-20", "UC-04 E2", "Player turn while the opponent is due; turn after the end", "409 twice")
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "against")
    first = error(p.turn(game, SHORT), 409, "NOT_YOUR_TURN")
    other = p.new_game()
    p.debate(other, SHORT)
    return first + "; " + error(p.turn(other, SHORT), 409, "SESSION_NOT_ACTIVE")


@test(
    "BB-21",
    "UC-04 E1",
    "Opponent model fails, then recovers",
    "503; the player's turn kept, no opponent turn; the retry succeeds",
)
def _():
    p = Player(B)
    game = p.new_game()
    p.side(game, "for")
    mode("opponent_down")
    try:
        failed = error(p.turn(game, LONG), 503, "OPPONENT_UNAVAILABLE")
        session = p.get(game)["sessions"][0]
        assert [t["speaker"] for t in session["turns"]] == ["player"], session["turns"]
        assert session["status"] == "awaiting_opponent"
    finally:
        mode("ok")
    codes([p.opponent(game)], [201])
    return f"{failed}; turn kept; retry 201"


@test(
    "BB-22",
    "UC-04 step 4",
    "Streamed opponent reply",
    "delta events, then done with the stored turn",
)
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "against")
    r = p.call("POST", f"/games/{game['id']}/sessions/1/opponent-turn/stream")
    events = re.findall(r"^event: (\w+)$", r.text, re.M)
    assert r.status_code == 200 and events[-1] == "done" and set(events[:-1]) == {"delta"}, events
    done = json.loads(r.text.strip().split("data: ")[-1])
    assert done["opponent_turn"]["text"] == p.get(game)["sessions"][0]["turns"][0]["text"]
    return f"{len(events) - 1} delta, done; stored text identical"


# --- Judging and results --------------------------------------------------------------------


@test(
    "BB-23",
    "UC-05 main, UC-06 main",
    "Evaluate the first of two sessions",
    "Full verdict within the limits; metrics applied; session 2 opens",
)
def _():
    p = Player(B)
    game = p.new_game(2)
    p.debate(game, LONG)
    r = p.evaluate(game)
    assert r.status_code == 200, r.text
    verdict, after = r.json()["verdict"], p.get(game)
    assert verdict["result_kind"] == "full", verdict
    values = {m["id"]: m["value"] for m in after["metrics"]}
    changed = 0
    for c in verdict["metric_changes"]:
        assert c["after"] == c["before"] + c["applied_delta"] == values[c["metric_id"]], c
        assert abs(c["applied_delta"]) <= 10, c
        changed += c["applied_delta"] != 0
    assert (after["current_session"], after["sessions"][1]["status"]) == (2, "choosing_side")
    return f"full; {changed} metrics changed, all match the history; session 2 open"


@test(
    "BB-24",
    "UC-05 pre-condition, UC-06 E1",
    "Evaluate too early; evaluate twice",
    "409; the same verdict, applied once",
)
def _():
    p = Player(A)
    game = p.new_game()
    p.side(game, "for")
    early = error(p.evaluate(game), 409, "SESSION_NOT_ACTIVE")
    other = p.new_game()
    p.debate(other, LONG)
    first = p.evaluate(other).json()
    metrics = p.get(other)["metrics"]
    second = p.evaluate(other).json()
    # Not the whole body: SQLite drops the time zone of finished_at when it is read again.
    assert second["verdict"] == first["verdict"], "another verdict"
    assert second["game"]["final_score"] == first["game"]["final_score"], "another score"
    assert p.get(other)["metrics"] == metrics, "the metrics changed again"
    return f"{early}; verdict, score and metrics identical"


@test(
    "BB-25",
    "UC-05 E1, UC-07 A1",
    "Judge cites a turn that does not exist, then recovers",
    "503 and evaluation_failed; metrics unchanged; the retry succeeds",
)
def _():
    p = Player(B)
    game = p.new_game()
    before = p.debate(game, LONG)["metrics"]
    mode("stage1_invalid")
    try:
        failed = error(p.evaluate(game), 503, "EVALUATION_FAILED")
        now = p.get(game)
        assert now["sessions"][0]["status"] == "evaluation_failed" and now["metrics"] == before
    finally:
        mode("ok")
    codes([p.evaluate(game)], [200])
    return f"{failed}; metrics unchanged; retry 200"


@test(
    "BB-26",
    "UC-05 E2, UC-06 A1, UC-07 A2",
    "Judge proposes a change over the limit",
    "Narrative-only; no country metric changes; reason kept",
)
def _():
    return narrative_only("stage2_over", reason=True)


@test("BB-27", "UC-05 A1", "Judge chooses 'other'", "Narrative-only; no country metric changes")
def _():
    return narrative_only("other", reason=False)


def narrative_only(fault, reason):
    p = Player(B)
    game = p.new_game()
    p.debate(game, LONG)
    mode(fault)
    try:
        r = p.evaluate(game)
    finally:
        mode("ok")
    assert r.status_code == 200, r.text
    verdict = r.json()["verdict"]
    assert verdict["result_kind"] == "narrative_only", verdict["result_kind"]
    moved = [c["metric_id"] for c in verdict["metric_changes"] if c["applied_delta"]]
    assert moved == ["debate_performance"], moved
    assert bool(verdict["rejection_reason"]) == reason, verdict["rejection_reason"]
    return "narrative_only; only debate performance moved" + ("; reason stored" if reason else "")


@test(
    "BB-28",
    "UC-06 step 4, UC-07 main",
    "Finish a two-session game",
    "Final score by the formula; results list both sessions; too early 409",
)
def _():
    p = Player(A)
    unfinished = p.new_game()
    early = error(p.call("GET", f"/games/{unfinished['id']}/results"), 409, "GAME_NOT_FINISHED")
    game = p.play(LONG, 2)
    r = p.call("GET", f"/games/{game['id']}/results").json()
    values = {m["id"]: m["value"] for m in r["final_metrics"]}
    performance = values.pop("debate_performance")
    country = sum(50 + (v - 50) * (0.5 if v >= 50 else 3) for v in values.values()) / len(values)
    wanted = round(0.7 * country + 0.3 * performance, 1)
    assert r["final_score"] == wanted, f"{r['final_score']} instead of {wanted}"
    assert len(r["sessions"]) == 2 and game["status"] == "finished"
    return f"{early}; score {wanted} matches; 2 sessions"


@test("BB-29", "UC-08 A1, A2", "Leaderboard before any finished game", "Empty list; own entry null")
def _():
    # Runs on server B before any of its games is finished (see ORDER below).
    p = Player(B)
    board = p.call("GET", "/leaderboard").json()
    assert board == {"entries": [], "me": None}, board
    return "entries [], me null"


@test(
    "BB-30",
    "UC-06 A2, UC-08 main",
    "A better and then a worse game",
    "The best score stays; only rank, username and score, also without a login",
)
def _():
    p = Player(A)
    best, worse = p.play(LONG)["final_score"], p.play(SHORT)["final_score"]
    assert worse < best, f"{worse} is not below {best}"
    board = p.call("GET", "/leaderboard?limit=100").json()
    assert board["me"]["best_score"] == best, board["me"]
    public = A.http.get("/leaderboard?limit=100").json()
    assert public["me"] is None and all(
        set(e) == {"rank", "username", "best_score"} for e in public["entries"]
    )
    codes([A.http.get(f"/leaderboard?limit={n}") for n in (1, 0, 101)], [200, 422, 422])
    return f"best {best} kept after {worse}; three fields; limit 0 and 101 refused"


# --- Resuming, ownership, managing games ----------------------------------------------------


@test(
    "BB-31",
    "UC-09 main, A1, A2",
    "Resume after the server restarts",
    "Same session, turns and metrics; pending reply and evaluation still possible",
)
def _():
    p = Player(A)
    pending, waiting = p.new_game(), p.new_game()
    p.side(pending, "for")
    p.turn(pending, LONG, reply="deferred")
    p.debate(waiting, LONG)
    before = [p.get(pending), p.get(waiting)]
    A.stop()
    A.start()
    assert [p.get(pending), p.get(waiting)] == before, "the state changed"
    codes([p.opponent(pending), p.evaluate(waiting)], [201, 200])
    return "state identical after the restart; reply 201, evaluation 200"


@test("BB-32", "UC-09 E1", "Another player's game", "404 for every request; the game is unchanged")
def _():
    owner, other = Player(A), Player(A)
    game = owner.new_game()
    owner.side(game, "for")
    before = owner.get(game)
    path = f"/games/{game['id']}"
    got = codes(
        [
            other.call("GET", path),
            other.turn(game, SHORT),
            other.evaluate(game),
            other.call("GET", path + "/results"),
            other.call("PATCH", path, {"name": "x"}),
            other.call("DELETE", path),
        ],
        [404] * 6,
    )
    assert owner.get(game) == before
    return f"{len(got)} requests, all 404; unchanged"


@test(
    "BB-33",
    "Games (ADR 0024)",
    "Name and delete games",
    "60 characters accepted, 61 refused; unfinished deleted, finished kept",
)
def _():
    p = Player(A)
    game, finished = p.new_game(), p.play(SHORT)
    path = f"/games/{game['id']}"
    codes(
        [
            p.call("PATCH", path, {"name": "n" * 60}),
            p.call("PATCH", path, {"name": "n" * 61}),
            p.call("DELETE", path),
            p.call("GET", path),
        ],
        [200, 422, 204, 404],
    )
    return "200, 422, 204, 404; " + error(
        p.call("DELETE", f"/games/{finished['id']}"), 409, "GAME_FINISHED"
    )


# --- Study room and operations --------------------------------------------------------------


@test(
    "BB-34",
    "Study room (ADR 0012)",
    "Search text of 2, 3, 300 and 301 characters; no login",
    "Refused, accepted, accepted, refused; 401 without a login",
)
def _():
    p = Player(A)
    got = codes(
        [p.call("GET", f"/research/search?q={'e' * n}") for n in (2, 3, 300, 301)],
        [422, 200, 200, 422],
    )
    codes([A.http.get("/research/search?q=enerji")], [401])
    return f"{got}; 401"


@test(
    "BB-35",
    "UC-12 A1",
    "Health on the mock and on the model configuration",
    "ok, version and the active providers of each",
)
def _():
    a, b = A.http.get("/health").json(), B.http.get("/health").json()
    assert a["status"] == b["status"] == "ok" and a["version"]
    assert (a["opponent_provider"], a["judge_provider"]) == ("mock", "mock"), a
    assert (b["opponent_provider"], b["judge_provider"]) == ("openai-compatible",) * 2, b
    return "ok; mock/mock and openai-compatible/openai-compatible"


def mode(name):
    httpx.post(f"http://127.0.0.1:{PORT_FAKE}/mode", json={"mode": name}).raise_for_status()


started = datetime.now()
clock = time.monotonic()
try:
    PROCS.append(subprocess.Popen([sys.executable, str(HERE / "fake_model.py"), str(PORT_FAKE)]))
    A = Server("A", PORT_A, LLM_PROVIDER="mock")
    B = Server(
        "B",
        PORT_B,
        LLM_PROVIDER="mock",
        OPPONENT_PROVIDER="openai-compatible",
        JUDGE_PROVIDER="openai-compatible",
        LLM_BASE_URL=f"http://127.0.0.1:{PORT_FAKE}/v1",
        OPPONENT_MODEL="fake-opponent",
        JUDGE_MODEL="fake-judge",
        OPPONENT_SIDE_CHECK="false",
    )
    TESTS.insert(0, TESTS.pop(28))  # BB-29 needs a server without a finished game
    for run in TESTS:
        run()
finally:
    for proc in PROCS:
        if proc.poll() is None:
            proc.terminate()
RESULTS.sort(key=lambda r: r["id"])
(WORK / "bb-results.json").write_text(
    json.dumps(
        {"started": started.isoformat(timespec="seconds"), "results": RESULTS},
        ensure_ascii=False,
        indent=1,
    ),
    "utf-8",
)
print(
    {s: sum(r["status"] == s for r in RESULTS) for s in ("Passed", "Failed", "Blocked")},
    f"in {time.monotonic() - clock:.0f} s",
)
