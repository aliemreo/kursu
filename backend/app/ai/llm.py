"""Chat models behind an OpenAI-compatible API (Ollama, vLLM, LM Studio and most hosted
services), called through LangChain. LLM_BASE_URL decides where the model runs."""

import json
import re
from typing import Any

import httpx
from langchain_openai import ChatOpenAI

from app.config import settings


def chat_model(model: str, http_client: httpx.Client | None = None) -> ChatOpenAI:
    return ChatOpenAI(
        model=model,
        # Always set explicitly, so a call never falls back to api.openai.com or to an
        # OPENAI_API_KEY in the environment. Local servers ignore the key.
        base_url=settings.llm_base_url,
        api_key=settings.llm_api_key or "not-needed",
        temperature=0,
        timeout=settings.ai_timeout_seconds,
        max_retries=0,  # the game engine retries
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
