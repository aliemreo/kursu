import os
import warnings
from pathlib import Path
from typing import Literal

from pydantic import (
    Field,
    NonNegativeFloat,
    NonNegativeInt,
    PositiveFloat,
    PositiveInt,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict

DEV_JWT_SECRET = "dev-only-insecure-secret-change-me-0000"

BACKEND_DIR = Path(__file__).resolve().parents[1]


def settings_file() -> Path | None:
    """The file the settings are read from: backend/.env, another file named by
    KURSU_SETTINGS_FILE, or none when it is set to an empty value. The tests set it empty, so a
    developer's backend/.env (real models, a database, a mail server) never reaches them."""
    value = os.environ.get("KURSU_SETTINGS_FILE")
    if value is None:
        return BACKEND_DIR / ".env"
    return Path(value) if value else None


class Settings(BaseSettings):
    """Application settings, read from environment variables or backend/.env.

    backend/.env (git-ignored, copied from backend/.env.example) is found wherever the backend
    is started from; docker compose passes the same file to the backend container. Environment
    variables take precedence over it. The repository root .env is not read: it holds only
    docker compose's own settings.
    """

    model_config = SettingsConfigDict(env_file=settings_file(), extra="ignore")

    app_env: str = "development"
    database_url: str = "postgresql://kursu:change-me@localhost:5432/kursu"
    # The connection pool of one process (app/db.py): SQLAlchemy's defaults. With several
    # workers, workers x (pool size + overflow) must stay within the database's connection limit.
    database_pool_size: PositiveInt = 5
    database_max_overflow: NonNegativeInt = 10
    # How long a request waits for a free connection; short, so that an overloaded server fails
    # a request quickly instead of making it wait half a minute (ADR 0025).
    database_pool_timeout_seconds: PositiveFloat = 5
    # How long opening a new connection may take, per address of the database host. Without it a
    # request waits for minutes when the host does not answer. The driver uses at least 2.
    database_connect_timeout_seconds: PositiveInt = 5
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
    # Ask the judge's model whether each opponent reply argues for the opponent's side, and try
    # again when it does not (app/ai/side_check.py, ADR 0021). Needs the openai-compatible judge.
    opponent_side_check: bool = True
    # json_schema makes the server enforce the answer's structure; json_object is for servers
    # or models without it, where the prompt alone describes the structure.
    judge_output: Literal["json_schema", "json_object"] = "json_schema"
    # Server-specific request fields for the judge as a JSON object, e.g.
    # {"thinking": {"type": "disabled"}} for DeepSeek; "" sends none.
    judge_extra_body: str = ""
    # Points the code adds to the player's total of the judge's scores (four criteria, 4-40 per
    # side) before it decides the winner, so that the player wins a debate that is even or nearly
    # even (ADR 0016). The model never sees it. 0 turns it off; ties still go to the player.
    judge_player_bonus: int = Field(default=4, ge=0, le=10)
    jwt_secret: str = DEV_JWT_SECRET
    jwt_expire_minutes: int = 1440
    # Email (the verification link after registration). "console" writes every email to the
    # log and sends nothing, for development; "smtp" sends it through the server below, for
    # example Gmail with an app password or Brevo. smtp_security is "starttls" (usually port
    # 587), "ssl" (port 465) or "none".
    mail_backend: Literal["console", "smtp"] = "console"
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_security: Literal["starttls", "ssl", "none"] = "starttls"
    smtp_username: str = ""
    smtp_password: str = ""
    # The sender, e.g. "Kürsü <kursu.oyun@gmail.com>"; most servers accept only their own address.
    mail_from: str = ""
    # Where the web client runs; the verification link opens it at /verify-email.
    frontend_base_url: str = "http://localhost:5173"
    email_verification_expire_hours: PositiveInt = 24
    password_reset_expire_minutes: PositiveInt = 30
    # AI calls: an adapter gives up on one try after ai_timeout_seconds, and a failed opponent
    # reply is tried opponent_retries more times. Together they stay below the frontend's
    # 120 s request timeout (45 s x 2 tries = 90 s).
    ai_timeout_seconds: float = 45
    opponent_retries: int = 1
    # The judge: each stage is tried 1 + judge_retries times, and the whole evaluation (both
    # stages) gives up after evaluation_budget_seconds, below the frontend's 120 s.
    judge_retries: int = 1
    evaluation_budget_seconds: float = 100
    # Load tests (WBS-6.1): the mock opponent and judge can take as long as a model, so a test
    # measures the system at realistic model times without calling one. The opponent waits
    # mock_opponent_first_seconds before its first word and mock_opponent_word_seconds before
    # each next one; each judge stage waits mock_judge_stage_seconds. 0 answers at once.
    mock_opponent_first_seconds: NonNegativeFloat = 0
    mock_opponent_word_seconds: NonNegativeFloat = 0
    mock_judge_stage_seconds: NonNegativeFloat = 0
    # Admission control (app/capacity.py, ADR 0025): per kind of model call (opponent, judge,
    # study-room answers) at most ai_max_concurrent requests wait for the model at once, each
    # with its own worker; up to ai_max_waiting more queue for at most ai_queue_wait_seconds;
    # any other is answered 503 SERVER_BUSY. request_threads are FastAPI's worker threads for
    # all requests: with the defaults, model-bound requests hold at most 3 x (8 + 8) = 48 of
    # them, so requests that call no model always find one free.
    ai_max_concurrent: PositiveInt = 8
    ai_max_waiting: NonNegativeInt = 8
    ai_queue_wait_seconds: NonNegativeFloat = 10
    request_threads: PositiveInt = 100
    # Password hashes computed at once (app/security.py), and how many more logins may wait for
    # their turn before 503 SERVER_BUSY. About half the CPU cores: Argon2 runs in parallel and
    # would otherwise take every core from the other requests during a burst of logins.
    password_hash_concurrency: PositiveInt = 2
    password_hash_max_waiting: NonNegativeInt = 64
    # The study room (ADR 0012): "mock" searches the curated excerpts, "http" the local
    # retrieval service of rag/app/api.py at research_base_url. A search waits at most
    # research_timeout_seconds (the service needs about 1 s on the GPU, 5 s on the CPU).
    research_provider: Literal["mock", "http"] = "mock"
    research_base_url: str = "http://127.0.0.1:8092"
    research_timeout_seconds: float = 15
    # Names and parties of speakers from the record, shown only in the study room. Off: the
    # API returns null for both and the page shows the role.
    research_show_speaker_names: bool = True
    # Written answers in the study room (ADR 0013): "off", "mock" (deterministic, no model) or
    # "openai-compatible" (for example Gemini's OpenAI-compatible endpoint). Without its own
    # base URL the answer model uses llm_base_url and llm_api_key; with it, only
    # research_answer_api_key is sent there. research_answer_output and
    # research_answer_reasoning_effort ("" = not sent) tune the call; a player may ask
    # research_answer_per_minute questions a minute.
    research_answer_provider: Literal["off", "mock", "openai-compatible"] = "mock"
    research_answer_base_url: str = ""
    research_answer_api_key: str = ""
    research_answer_model: str = ""
    research_answer_output: Literal["json_schema", "json_object"] = "json_schema"
    research_answer_reasoning_effort: str = ""
    # Server-specific request fields as a JSON object, e.g. {"thinking": {"type": "disabled"}}
    # for DeepSeek; "" sends none.
    research_answer_extra_body: str = ""
    research_answer_per_minute: int = 6
    # Monitoring (ADR 0026): the accounts that may open the admin page, as a comma-separated
    # list of emails. Empty: nobody. Anyone else gets 404 from /admin/stats.
    admin_emails: str = ""
    # The page's click and page-view counters (POST /events) accept this many batches a minute
    # from one address.
    ui_events_per_minute: PositiveInt = 30

    @property
    def admin_email_set(self) -> frozenset[str]:
        return frozenset(e.strip().lower() for e in self.admin_emails.split(",") if e.strip())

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
    def extra_body_is_a_json_object(self) -> "Settings":
        import json

        for name in ("research_answer_extra_body", "judge_extra_body"):
            if text := getattr(self, name):
                try:
                    value = json.loads(text)
                except ValueError as exc:
                    raise ValueError(f"{name.upper()} is not valid JSON") from exc
                if not isinstance(value, dict):
                    raise ValueError(f"{name.upper()} must be a JSON object")
        return self

    @model_validator(mode="after")
    def require_an_answer_model(self) -> "Settings":
        if self.research_answer_provider == "openai-compatible" and not (
            (self.research_answer_base_url or self.llm_base_url) and self.research_answer_model
        ):
            raise ValueError(
                "The openai-compatible answer model needs RESEARCH_ANSWER_BASE_URL (or "
                "LLM_BASE_URL) and RESEARCH_ANSWER_MODEL"
            )
        return self

    @model_validator(mode="after")
    def require_a_safe_mail_setup(self) -> "Settings":
        if self.mail_backend == "smtp" and not (self.smtp_host and self.mail_from):
            raise ValueError("MAIL_BACKEND=smtp needs SMTP_HOST and MAIL_FROM")
        if self.mail_backend == "smtp" and self.smtp_security == "none" and self.smtp_username:
            raise ValueError(
                "SMTP_SECURITY=none would send SMTP_PASSWORD unencrypted; use starttls or ssl"
            )
        # With the console backend nobody outside development could verify an account, and the
        # verification links would end up in the server's log.
        if self.app_env != "development" and self.mail_backend == "console":
            raise ValueError("Outside development MAIL_BACKEND must be smtp")
        return self

    @model_validator(mode="after")
    def require_real_secret_outside_development(self) -> "Settings":
        if self.app_env == "development":
            return self
        if self.jwt_secret in (DEV_JWT_SECRET, "change-me") or len(self.jwt_secret) < 32:
            raise ValueError("JWT_SECRET must be a real secret of at least 32 characters")
        return self


def warn_about_a_root_env(backend_dir: Path = BACKEND_DIR) -> None:
    """Settings used to be read from the repository root .env. A root .env with no backend/.env
    is almost certainly one that was not moved yet, and the backend would quietly run on the
    defaults instead."""
    if (backend_dir.parent / ".env").exists() and not (backend_dir / ".env").exists():
        warnings.warn(
            "The backend reads only backend/.env now; move the repository root .env there "
            "(see backend/.env.example).",
            stacklevel=2,
        )


if settings_file() is not None:
    warn_about_a_root_env()
settings = Settings()
