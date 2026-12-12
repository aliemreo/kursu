"""Wake the opponent's server before it is needed.

A hosted server that scales to zero when idle needs tens of seconds to start and load the
model. The backend therefore requests OPPONENT_WARMUP_URL in the background when a
game starts or a side is chosen, while the player reads the topic and writes. Nothing waits
for the answer, and a failure only means the first reply is slower.
"""

import logging
import threading
import time

import httpx

from app.config import settings

logger = logging.getLogger(__name__)

# At most one wake-up a minute per backend process: one container serves many games.
MIN_INTERVAL_SECONDS = 60.0
# Long enough for a cold start: the platform holds the request until the server is up.
READ_TIMEOUT_SECONDS = 300.0

_lock = threading.Lock()
_last_wake = float("-inf")


def wake_opponent() -> threading.Thread | None:
    """Start a wake-up request unless warm-up is off or one was sent in the last minute.
    Returns the request's thread (tests join it), or None."""
    global _last_wake
    url = settings.opponent_warmup_url
    if not url or settings.active_opponent_provider == "mock":
        return None
    with _lock:
        now = time.monotonic()
        if now - _last_wake < MIN_INTERVAL_SECONDS:
            return None
        _last_wake = now
    thread = threading.Thread(target=_request, args=(url,), name="opponent-warmup", daemon=True)
    thread.start()
    return thread


def _request(url: str) -> None:
    started = time.monotonic()
    try:
        response = httpx.get(url, timeout=httpx.Timeout(10.0, read=READ_TIMEOUT_SECONDS))
        logger.info(
            "Opponent warm-up: HTTP %s after %.1f s",
            response.status_code,
            time.monotonic() - started,
        )
    except httpx.HTTPError as exc:
        logger.warning(
            "Opponent warm-up failed after %.1f s: %s",
            time.monotonic() - started,
            type(exc).__name__,
        )
