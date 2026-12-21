"""What the admin page shows about the running server (WBS-6.2, ADR 0026).

Kept in this process's memory, for the last hour in one-minute buckets:

- every request: its route (the template, never the ids in the URL), method, kind, status and
  time, recorded by `RequestTimer`;
- every model call: its kind (opponent, judge, ...), time and whether it failed;
- the players seen in the last hour, by id only, to count who is online.

It starts empty with every process and so with every deployment, and with several workers
each counts only its own requests, like the gates of app/capacity.py. Nothing a player writes
is recorded. The server's own load (CPU, memory, disk) and the database's are read when the
page asks for them.
"""

import os
import random
import shutil
import threading
import time
import uuid
from collections.abc import Awaitable, Callable, MutableMapping
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta, timezone
from typing import Any, Literal

from sqlalchemy import text
from sqlalchemy.orm import Session

WINDOW_MINUTES = 60
# Times kept per minute and key; the counts stay exact past it, the percentiles come from a
# uniform sample of the minute (reservoir sampling), so memory stays bounded under load.
SAMPLES_PER_MINUTE = 500
ONLINE_MINUTES = 5

API_PREFIX = "/api/v1"
# Turkey keeps UTC+3 all year; the page's "today" is the team's day.
TURKEY = timezone(timedelta(hours=3))


def today_in_turkey() -> date:
    return datetime.now(TURKEY).date()


RequestKind = Literal["ordinary", "model", "search", "admin"]

# Requests that wait for a model (ADR 0025): outside NFR-11's 1 s target, like study-room
# search, which takes 1-5 s by design (contract). The admin page's own requests are kept apart
# so that watching the server does not change what it shows.
MODEL_ROUTES = frozenset(
    {
        "/games/{game_id}/sessions/{session_no}/opponent-turn",
        "/games/{game_id}/sessions/{session_no}/opponent-turn/stream",
        "/games/{game_id}/sessions/{session_no}/evaluation",
        "/research/answer",
    }
)
SEARCH_ROUTES = frozenset({"/research/search"})
UNMATCHED = "(no route)"


def request_kind(route: str) -> RequestKind:
    if route in MODEL_ROUTES:
        return "model"
    if route in SEARCH_ROUTES:
        return "search"
    if route.startswith("/admin/"):
        return "admin"
    return "ordinary"


@dataclass
class _Bucket:
    """One minute of one key."""

    count: int = 0
    errors: int = 0
    client_errors: int = 0
    samples: list[float] = field(default_factory=list)

    def add(self, seconds: float, outcome: str, rng: random.Random) -> None:
        self.count += 1
        if outcome == "error":
            self.errors += 1
        elif outcome == "client_error":
            self.client_errors += 1
        if len(self.samples) < SAMPLES_PER_MINUTE:
            self.samples.append(seconds)
        else:
            slot = rng.randrange(self.count)
            if slot < SAMPLES_PER_MINUTE:
                self.samples[slot] = seconds


@dataclass
class Stats:
    count: int = 0
    errors: int = 0
    client_errors: int = 0
    samples: list[float] = field(default_factory=list)

    def merge(self, bucket: "_Bucket | Stats") -> None:
        self.count += bucket.count
        self.errors += bucket.errors
        self.client_errors += bucket.client_errors
        self.samples.extend(bucket.samples)

    def percentile_ms(self, p: float) -> float | None:
        return percentile_ms(self.samples, p)


def percentile_ms(samples: list[float], p: float) -> float | None:
    """The p-th percentile (nearest rank) of times in seconds, in milliseconds; None if empty."""
    if not samples:
        return None
    ordered = sorted(samples)
    rank = max(1, -(-len(ordered) * p // 100))  # ceil without floats drifting
    return round(ordered[int(rank) - 1] * 1000, 1)


class Recorder:
    """Counts and times per key and minute for the last WINDOW_MINUTES minutes."""

    def __init__(self, clock: Callable[[], float] = time.time) -> None:
        self._clock = clock
        self._minutes: dict[int, dict[tuple[str, ...], _Bucket]] = {}
        self._lock = threading.Lock()
        self._rng = random.Random()

    def record(self, key: tuple[str, ...], seconds: float, outcome: str = "ok") -> None:
        minute = int(self._clock() // 60)
        with self._lock:
            buckets = self._minutes.get(minute)
            if buckets is None:
                buckets = self._minutes[minute] = {}
                for old in [m for m in self._minutes if m <= minute - WINDOW_MINUTES]:
                    del self._minutes[old]
            bucket = buckets.get(key)
            if bucket is None:
                bucket = buckets[key] = _Bucket()
            bucket.add(seconds, outcome, self._rng)

    def _recent(self) -> list[tuple[int, dict[tuple[str, ...], _Bucket]]]:
        now = int(self._clock() // 60)
        return [(m, b) for m, b in self._minutes.items() if m > now - WINDOW_MINUTES]

    def totals(self) -> dict[tuple[str, ...], Stats]:
        """Every key over the window."""
        result: dict[tuple[str, ...], Stats] = {}
        with self._lock:
            for _, buckets in self._recent():
                for key, bucket in buckets.items():
                    result.setdefault(key, Stats()).merge(bucket)
        return result

    def per_minute(
        self, select: Callable[[tuple[str, ...]], bool] = lambda _: True
    ) -> list[tuple[datetime, Stats]]:
        """The selected keys added up per minute, oldest first; minutes with no request are
        left out."""
        rows: list[tuple[datetime, Stats]] = []
        with self._lock:
            for minute, buckets in sorted(self._recent()):
                stats = Stats()
                for key, bucket in buckets.items():
                    if select(key):
                        stats.merge(bucket)
                if stats.count:
                    rows.append((datetime.fromtimestamp(minute * 60, UTC), stats))
        return rows

    def reset(self) -> None:
        with self._lock:
            self._minutes.clear()


class SeenUsers:
    """When each player last sent an authenticated request, for the online count."""

    def __init__(self, clock: Callable[[], float] = time.time) -> None:
        self._clock = clock
        self._seen: dict[uuid.UUID, float] = {}
        self._lock = threading.Lock()

    def seen(self, user_id: uuid.UUID) -> None:
        with self._lock:
            self._seen[user_id] = self._clock()

    def online(self, minutes: float = ONLINE_MINUTES) -> int:
        now = self._clock()
        with self._lock:
            for user_id in [u for u, t in self._seen.items() if now - t > WINDOW_MINUTES * 60]:
                del self._seen[user_id]
            return sum(1 for t in self._seen.values() if now - t <= minutes * 60)

    def reset(self) -> None:
        with self._lock:
            self._seen.clear()


traffic = Recorder()
models = Recorder()
users = SeenUsers()
STARTED_AT = datetime.now(UTC)


def record_model(kind: str, seconds: float, ok: bool = True) -> None:
    """One model call: "opponent" (a try), "opponent_first_piece" (time to the first streamed
    piece), "judge" (a stage try), "side_check" or "answer"."""
    models.record((kind,), seconds, "ok" if ok else "error")


def _outcome(status: int) -> str:
    if status >= 500:
        return "error"
    if status >= 400:
        return "client_error"
    return "ok"


Scope = MutableMapping[str, Any]
Message = MutableMapping[str, Any]
Receive = Callable[[], Awaitable[Message]]
Send = Callable[[Message], Awaitable[None]]
ASGIApp = Callable[[Scope, Receive, Send], Awaitable[None]]


class RequestTimer:
    """Times every HTTP request from its arrival to the end of its response.

    A plain ASGI middleware, not Starlette's BaseHTTPMiddleware, which buffers streamed
    responses through its own queue and runs background tasks (the emails) before the request
    counts as done. A streamed opponent reply counts until its last piece. FastAPI puts the
    matched route in the scope, so requests are grouped by its template.
    """

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        started = time.perf_counter()
        status = 500  # an exception before the response started

        async def timed_send(message: Message) -> None:
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
            await send(message)

        try:
            await self.app(scope, receive, timed_send)
        finally:
            route = getattr(scope.get("route"), "path", None)
            route = route.removeprefix(API_PREFIX) if route else UNMATCHED
            traffic.record(
                (request_kind(route), scope["method"], route),
                time.perf_counter() - started,
                _outcome(status),
            )


# --- The server and the database, read when the admin page asks --------------------------------


def _read(path: str) -> str | None:
    try:
        with open(path, encoding="ascii") as file:
            return file.read()
    except OSError:
        return None


def _meminfo() -> dict[str, int]:
    """/proc/meminfo in kB. In a container it shows the host (the VM), not the container."""
    values: dict[str, int] = {}
    for line in (_read("/proc/meminfo") or "").splitlines():
        name, _, rest = line.partition(":")
        if rest.strip().endswith("kB"):
            values[name] = int(rest.split()[0])
    return values


def _cpu_times() -> tuple[int, int] | None:
    """(busy, total) jiffies of all CPUs since boot, from /proc/stat."""
    first = (_read("/proc/stat") or "").partition("\n")[0].split()
    if not first or first[0] != "cpu":
        return None
    numbers = [int(n) for n in first[1:]]
    idle = numbers[3] + (numbers[4] if len(numbers) > 4 else 0)  # idle + iowait
    return sum(numbers) - idle, sum(numbers)


_last_cpu: tuple[float, tuple[int, int]] | None = None
_cpu_lock = threading.Lock()


def cpu_percent() -> float | None:
    """CPU use of the whole machine since the last call (the page asks every few seconds);
    the first time, or after a long pause, over a short sample."""
    global _last_cpu
    with _cpu_lock:
        now = _cpu_times()
        if now is None:
            return None
        previous = _last_cpu
        if previous is None or time.monotonic() - previous[0] > 120:
            time.sleep(0.25)
            previous, now = (0.0, now), _cpu_times() or now
        _last_cpu = (time.monotonic(), now)
    busy, total = now[0] - previous[1][0], now[1] - previous[1][1]
    return round(100 * busy / total, 1) if total > 0 else None


def _rss_mb() -> float | None:
    for line in (_read("/proc/self/status") or "").splitlines():
        if line.startswith("VmRSS:"):
            return round(int(line.split()[1]) / 1024, 1)
    return None


def server_stats() -> dict[str, Any]:
    """The machine's load. Linux only (the staging server); elsewhere most fields are None."""
    load = os.getloadavg() if hasattr(os, "getloadavg") else None
    memory = _meminfo()
    disk = shutil.disk_usage("/")

    def mb(name: str) -> float | None:
        return round(memory[name] / 1024, 1) if name in memory else None

    swap_total, swap_free = mb("SwapTotal"), mb("SwapFree")
    return {
        "cpu_count": os.cpu_count() or 1,
        "cpu_percent": cpu_percent(),
        "load_1m": round(load[0], 2) if load else None,
        "load_5m": round(load[1], 2) if load else None,
        "load_15m": round(load[2], 2) if load else None,
        "memory_total_mb": mb("MemTotal"),
        "memory_available_mb": mb("MemAvailable"),
        "swap_used_mb": (
            round(swap_total - swap_free, 1)
            if swap_total is not None and swap_free is not None
            else None
        ),
        "disk_total_gb": round(disk.total / 1024**3, 1),
        "disk_free_gb": round(disk.free / 1024**3, 1),
        "process_memory_mb": _rss_mb(),
    }


def database_stats(db: Session) -> dict[str, Any]:
    """The pool of this process, the database's answer time and, on PostgreSQL, its open
    connections and size. Ends its own transaction."""
    bind = db.get_bind()
    pool = bind.pool
    started = time.perf_counter()
    db.execute(text("SELECT 1"))
    ping_ms = round((time.perf_counter() - started) * 1000, 1)
    connections = size_mb = None
    if bind.dialect.name == "postgresql":
        try:
            connections = db.scalar(
                text("SELECT count(*) FROM pg_stat_activity WHERE datname = current_database()")
            )
            size = db.scalar(text("SELECT pg_database_size(current_database())"))
            size_mb = round(size / 1024**2, 1) if size is not None else None
        except Exception:  # noqa: BLE001 - a role without the rights shows no numbers
            db.rollback()
    db.commit()

    def pool_number(name: str) -> int | None:
        method = getattr(pool, name, None)
        return method() if callable(method) else None

    overflow = pool_number("overflow")

    return {
        "dialect": bind.dialect.name,
        "ping_ms": ping_ms,
        "pool_size": pool_number("size"),
        "pool_checked_out": pool_number("checkedout"),
        # QueuePool counts overflow from -pool_size; only connections beyond the pool count.
        "pool_overflow": max(0, overflow) if overflow is not None else None,
        "connections": connections,
        "size_mb": size_mb,
    }
