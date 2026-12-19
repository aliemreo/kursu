from fastapi import APIRouter
from pydantic import BaseModel

from app import __version__
from app.config import settings

router = APIRouter(tags=["health"])


class Health(BaseModel):
    status: str
    version: str
    environment: str
    llm_provider: str
    # The providers in use after the per-model overrides (JUDGE_PROVIDER, OPPONENT_PROVIDER);
    # the load tests refuse to run unless both are "mock" (tests/load).
    opponent_provider: str
    judge_provider: str
    research_provider: str
    answer_provider: str


@router.get("/health", response_model=Health)
def health() -> Health:
    """Liveness check used by CI, Docker and the frontend."""
    return Health(
        status="ok",
        version=__version__,
        environment=settings.app_env,
        llm_provider=settings.llm_provider,
        opponent_provider=settings.active_opponent_provider,
        judge_provider=settings.active_judge_provider,
        research_provider=settings.research_provider,
        answer_provider=settings.research_answer_provider,
    )
