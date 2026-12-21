"""Admission control for requests that wait for a model (WBS-6.1, ADR 0025).

A request that waits for a model holds one of FastAPI's worker threads for as long as the
model takes, up to 90 s for the opponent and 100 s for the judge. Without a bound, enough
such requests take every thread, and requests that call no model (the game list, the
leaderboard) wait too: the NFR-11 limit of 1 s at the 95th percentile breaks for everyone.

So each kind of model call has a gate. At most `limit` requests pass it at once (the size of
that kind's worker pool, so an admitted call never queues inside the pool and spends its
time limit there); up to `max_waiting` more wait at most `wait_seconds` for a place; any
other request is answered at once with 503 SERVER_BUSY and Retry-After. A busy answer
changes no game state, so the client can simply try again.

Caller code holds a Permit while the model works and releases it afterwards; releasing is
idempotent, so a release in a `finally` and a fallback for a stream that never started do
not count twice. The gates are per process: with several workers the bounds add up.
"""

import logging
import threading
import weakref

from fastapi import status

from app.config import settings
from app.errors import ApiError

logger = logging.getLogger(__name__)


class Permit:
    """A place in a gate. `release()` gives it back; calling it again does nothing."""

    def __init__(self, gate: "Gate") -> None:
        self._gate = gate
        self._released = False
        self._lock = threading.Lock()

    def release(self) -> None:
        with self._lock:
            if self._released:
                return
            self._released = True
        self._gate._give_back()

    def release_with(self, owner: object) -> None:
        """Also release when `owner` (for example a stream's generator) is garbage collected,
        in case it is dropped before its own `finally` could run."""
        weakref.finalize(owner, self.release)

    def __enter__(self) -> "Permit":
        return self

    def __exit__(self, *_exc: object) -> None:
        self.release()


MODEL_BUSY = "Too many requests are waiting for the model; try again shortly"

# Every gate, in the order they were made, for the admin page (ADR 0026).
GATES: list["Gate"] = []


class Gate:
    def __init__(
        self,
        kind: str,
        limit: int,
        max_waiting: int,
        wait_seconds: float,
        detail: str = MODEL_BUSY,
        retry_after: int | None = None,
    ) -> None:
        self.kind = kind
        self.limit = limit
        self.max_waiting = max_waiting
        self.wait_seconds = wait_seconds
        self.detail = detail
        self.retry_after = retry_after
        self._slots = threading.BoundedSemaphore(limit)
        self._lock = threading.Lock()
        self.in_use = 0
        self.waiting = 0
        # Requests answered 503 SERVER_BUSY since the process started.
        self.busy = 0
        GATES.append(self)

    def enter(self) -> Permit:
        """A permit, or ApiError 503 SERVER_BUSY when the gate and its queue are full or no
        place frees up within wait_seconds."""
        with self._lock:
            if self._slots.acquire(blocking=False):
                self.in_use += 1
                return Permit(self)
            if self.waiting >= self.max_waiting:
                self.busy += 1
                raise self._busy("queue full")
            self.waiting += 1
        admitted = False
        try:
            admitted = self._slots.acquire(timeout=self.wait_seconds)
        finally:
            with self._lock:
                self.waiting -= 1
                if admitted:
                    self.in_use += 1
                else:
                    self.busy += 1
        if not admitted:
            raise self._busy("no place within the wait")
        return Permit(self)

    def _give_back(self) -> None:
        with self._lock:
            self.in_use -= 1
        self._slots.release()

    def _busy(self, why: str) -> ApiError:
        logger.warning("Gate %s busy (%s): %d in use, %d waiting", self.kind, why,
                       self.in_use, self.waiting)  # fmt: skip
        # A place frees up when a call ends; by default, a wait as long as the queue's is a fair
        # first retry.
        retry = self.retry_after or max(1, round(self.wait_seconds or 5))
        return ApiError(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "SERVER_BUSY",
            self.detail,
            headers={"Retry-After": str(retry)},
        )


def _gate(kind: str) -> Gate:
    return Gate(
        kind, settings.ai_max_concurrent, settings.ai_max_waiting, settings.ai_queue_wait_seconds
    )


opponent = _gate("opponent")
judge = _gate("judge")
answer = _gate("answer")
