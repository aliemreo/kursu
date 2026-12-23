import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from anyio import to_thread
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import __version__, ai, monitoring
from app.api import admin, auth, events, games, health, leaderboard, research, topics
from app.config import settings
from app.errors import ApiError, api_error_handler

# The app's own log lines (model calls and their timing, failures) at INFO: uvicorn configures
# only its own loggers, so without this they are not shown. No player text is logged.
_app_logger = logging.getLogger("app")
if not _app_logger.handlers:
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter("%(levelname)s:     %(name)s: %(message)s"))
    _app_logger.addHandler(_handler)
    _app_logger.setLevel(logging.INFO)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    # Synchronous endpoints run in AnyIO's worker threads (40 by default). Requests that wait
    # for a model are bounded by app/capacity.py; with more threads than they can hold,
    # requests that call no model always find a free one (ADR 0025).
    to_thread.current_default_thread_limiter().total_tokens = settings.request_threads
    ai.preload()
    yield


app = FastAPI(title="Kürsü API", version=__version__, lifespan=lifespan)
app.add_exception_handler(ApiError, api_error_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
# Times every request for the admin page (ADR 0026); outermost, so it counts CORS answers too.
app.add_middleware(monitoring.RequestTimer)

app.include_router(health.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")
app.include_router(topics.router, prefix="/api/v1")
app.include_router(games.router, prefix="/api/v1")
app.include_router(leaderboard.router, prefix="/api/v1")
app.include_router(research.router, prefix="/api/v1")
app.include_router(events.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")
