"""AI adapters: the opponent and the two-stage judge. LLM_PROVIDER selects the implementation
(JUDGE_PROVIDER overrides it for the judge)."""

from app.ai.judge import Judge, JudgeRequest, JudgeUnavailable, MockJudge
from app.ai.opponent import (
    MockOpponent,
    Opponent,
    OpponentReply,
    OpponentRequest,
    OpponentUnavailable,
    TranscriptLine,
)
from app.config import settings


def get_opponent() -> Opponent:
    if settings.llm_provider == "mock":
        return MockOpponent()
    raise ValueError(f"Unknown LLM_PROVIDER for the opponent: {settings.llm_provider!r}")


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
    "TranscriptLine",
    "get_judge",
    "get_opponent",
]
