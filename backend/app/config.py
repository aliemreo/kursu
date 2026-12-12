from pathlib import Path
from typing import Literal

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DEV_JWT_SECRET = "dev-only-insecure-secret-change-me-0000"

BACKEND_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    """Application settings, read from environment variables or a local .env file.

    The repository root .env is shared with docker compose; backend/.env, if present,
    overrides it. Both are found regardless of the working directory.
    """

    model_config = SettingsConfigDict(
        env_file=(BACKEND_DIR.parent / ".env", BACKEND_DIR / ".env"), extra="ignore"
    )

    app_env: str = "development"
    database_url: str = "postgresql://kursu:change-me@localhost:5432/kursu"
    llm_provider: str = "mock"
    # Overrides llm_provider for the judge, so that a real judge can run with the mock opponent.
    judge_provider: str = ""
    # For the "openai-compatible" provider: the server's address ending in /v1, its key if it
    # needs one, and the judge's model name there.
    llm_base_url: str = ""
    llm_api_key: str = ""
    judge_model: str = ""
    # Overrides llm_provider for the opponent, so that it can run on its own server (for
    # example the local v8 fine-tune) while the judge stays on another one or on the mock.
    # Without opponent_base_url the opponent uses llm_base_url and llm_api_key; with it, only
    # opponent_api_key is sent there.
    opponent_provider: str = ""
    opponent_base_url: str = ""
    opponent_api_key: str = ""
    opponent_model: str = ""
    # A URL the backend requests (GET, no key) when a game starts or a side is chosen, so that
    # a hosted server that scales to zero when idle is loading the model before the opponent
    # is needed. For llama-server: the endpoint's /health. Empty: off.
    opponent_warmup_url: str = ""
    # json_schema makes the server enforce the answer's structure; json_object is for servers
    # or models without it, where the prompt alone describes the structure.
    judge_output: Literal["json_schema", "json_object"] = "json_schema"
    jwt_secret: str = DEV_JWT_SECRET
    jwt_expire_minutes: int = 1440
    # AI calls: an adapter gives up on one try after ai_timeout_seconds, and a failed opponent
    # reply is tried opponent_retries more times. Together they stay below the frontend's
    # 120 s request timeout (45 s x 2 tries = 90 s).
    ai_timeout_seconds: float = 45
    opponent_retries: int = 1
    # The judge: each stage is tried 1 + judge_retries times, and the whole evaluation (both
    # stages) gives up after evaluation_budget_seconds, below the frontend's 120 s.
    judge_retries: int = 1
    evaluation_budget_seconds: float = 100

    @property
    def active_judge_provider(self) -> str:
        return self.judge_provider or self.llm_provider

    @property
    def active_opponent_provider(self) -> str:
        return self.opponent_provider or self.llm_provider

    @model_validator(mode="after")
    def require_an_opponent_model(self) -> "Settings":
        if self.active_opponent_provider == "openai-compatible" and not (
            (self.opponent_base_url or self.llm_base_url) and self.opponent_model
        ):
            raise ValueError(
                "The openai-compatible opponent needs OPPONENT_BASE_URL (or LLM_BASE_URL) "
                "and OPPONENT_MODEL"
            )
        return self

    @model_validator(mode="after")
    def require_a_judge_model(self) -> "Settings":
        if self.active_judge_provider == "openai-compatible" and not (
            self.llm_base_url and self.judge_model
        ):
            raise ValueError("The openai-compatible judge needs LLM_BASE_URL and JUDGE_MODEL")
        return self

    @model_validator(mode="after")
    def require_real_secret_outside_development(self) -> "Settings":
        if self.app_env == "development":
            return self
        if self.jwt_secret in (DEV_JWT_SECRET, "change-me") or len(self.jwt_secret) < 32:
            raise ValueError("JWT_SECRET must be a real secret of at least 32 characters")
        return self


settings = Settings()
