"""Chat models behind an OpenAI-compatible API (Ollama, vLLM, LM Studio and most hosted
services), called through LangChain. LLM_BASE_URL decides where the model runs."""

import json
import re
from typing import Any

import httpx
from langchain_openai import ChatOpenAI

from app.config import settings


def chat_model(
    model: str,
    http_client: httpx.Client | None = None,
    *,
    base_url: str = "",
    api_key: str = "",
    temperature: float | None = 0,
    max_tokens: int | None = None,
    max_retries: int = 0,
    reasoning_effort: str | None = None,
    extra_body: dict[str, Any] | None = None,
) -> ChatOpenAI:
    """`base_url` and `api_key` default to LLM_BASE_URL and LLM_API_KEY. A `temperature` of
    None is not sent, so the server's own sampling settings apply. `max_retries` is the
    client's own retry of a busy or rate-limited server; `reasoning_effort` is sent only when
    set; `extra_body` adds server-specific fields to every request (for example DeepSeek's
    {"thinking": {"type": "disabled"}})."""
    return ChatOpenAI(
        model=model,
        # Always set explicitly, so a call never falls back to api.openai.com or to an
        # OPENAI_API_KEY in the environment. Local servers ignore the key.
        base_url=base_url or settings.llm_base_url,
        api_key=api_key or settings.llm_api_key or "not-needed",
        temperature=temperature,
        max_tokens=max_tokens,
        timeout=settings.ai_timeout_seconds,
        max_retries=max_retries,  # 0 for the game: the game engine retries
        reasoning_effort=reasoning_effort,
        extra_body=extra_body,
        http_client=http_client,
    )


def as_data(value: Any) -> str:
    """`value` as JSON for a prompt (NFR-03). Debate text stays inside a JSON string, which it
    cannot close, and `<` is escaped so that it cannot form a model's control tokens such as
    <|im_end|>."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def json_text(content: str) -> str:
    """The JSON object in a model's answer, without reasoning or a Markdown fence around it."""
    content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL)
    start, end = content.find("{"), content.rfind("}")
    return content[start : end + 1] if 0 <= start < end else content
