"""AI adapters: the opponent and the two-stage judge. LLM_PROVIDER selects the implementation
(JUDGE_PROVIDER overrides it for the judge, OPPONENT_PROVIDER for the opponent)."""

from app.ai.judge import Judge, JudgeRequest, JudgeUnavailable, MockJudge
from app.ai.opponent import (
    MockOpponent,
    Opponent,
    OpponentReply,
    OpponentRequest,
    OpponentUnavailable,
    StreamingOpponent,
    TranscriptLine,
)
from app.config import settings


def preload() -> None:
    """Import the real-model adapters at start-up when one is configured. LangChain takes about
    2 s to import, which the first reply after a restart would otherwise wait for; with only
    the mocks nothing is loaded."""
    if settings.active_opponent_provider == "openai-compatible":
        import app.ai.llm_opponent  # noqa: F401
    if settings.active_judge_provider == "openai-compatible":
        import app.ai.llm_judge  # noqa: F401


def get_opponent() -> Opponent:
    provider = settings.active_opponent_provider
    if provider == "mock":
        return MockOpponent()
    if provider == "openai-compatible":
        # Imported here, so the mocks start without loading LangChain.
        from app.ai.llm_opponent import LLMOpponent

        return LLMOpponent.from_settings()
    raise ValueError(f"Unknown provider for the opponent: {provider!r}")


def get_judge() -> Judge:
    provider = settings.active_judge_provider
    if provider == "mock":
        return MockJudge()
    if provider == "openai-compatible":
        # Imported here, so the mocks start without loading LangChain.
        from app.ai.llm import chat_model
        from app.ai.llm_judge import LLMJudge

        return LLMJudge(chat_model(settings.judge_model), settings.judge_model)
    raise ValueError(f"Unknown provider for the judge: {provider!r}")


__all__ = [
    "Judge",
    "JudgeRequest",
    "JudgeUnavailable",
    "MockJudge",
    "MockOpponent",
    "Opponent",
    "OpponentReply",
    "OpponentRequest",
    "OpponentUnavailable",
    "StreamingOpponent",
    "TranscriptLine",
    "get_judge",
    "get_opponent",
    "preload",
]
