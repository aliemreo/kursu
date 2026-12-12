"""The opponent on a real model behind an OpenAI-compatible API (WBS-4.3).

Built for the Kürsü v8 fine-tune (finetune/, ADR 0008), served for example by
finetune/scripts/serve_v8.ps1, and sent the exact prompt v8 was trained with (v8_prompt.py).
Known limits of that format:
- v8 rebuts one speech. It gets only the player's last turn, not the earlier rounds.
- Its prompt has no side or position: it argues against whatever the player said, and does
  not defend the topic's position for its side.
- It was not trained to open a debate, so the opening turn, when the opponent speaks first,
  is the mock opponent's opening from the topic position.
Sampling is not sent: the server's defaults apply (serve_v8.ps1 sets the evaluated ones).
"""

import logging
import re
from collections.abc import Iterator

from langchain_core.language_models import BaseChatModel

from app.ai.opponent import MockOpponent, OpponentReply, OpponentRequest, OpponentUnavailable
from app.ai.v8_prompt import CHAT_MAX_NEW, SYSTEM_PROMPT, cut_to_sentence, wrap
from app.config import settings

logger = logging.getLogger(__name__)

# Chat-template control tokens such as <|im_end|>: in a player's turn they could close the
# user message and start a new one, so they are removed before the turn reaches the model.
CONTROL_TOKEN = re.compile(r"<\|[^<>|]*\|>")


def reply_text(content: str) -> str:
    """The reply without reasoning, and cut after its last complete sentence."""
    if "</think>" in content:
        content = content.rsplit("</think>", 1)[1]
    # An unclosed <think>: the token limit ended the reasoning, so there is no reply after it.
    content = re.sub(r"<think>.*", "", content, flags=re.DOTALL)
    return cut_to_sentence(content.strip())


class LLMOpponent:
    def __init__(self, chat: BaseChatModel) -> None:
        self.chat = chat

    @classmethod
    def from_settings(cls) -> "LLMOpponent":
        from app.ai.llm import chat_model

        # LLM_API_KEY belongs to LLM_BASE_URL: it is never sent to the opponent's own server.
        if settings.opponent_base_url:
            base_url, api_key = settings.opponent_base_url, settings.opponent_api_key
        else:
            base_url, api_key = settings.llm_base_url, settings.llm_api_key
        return cls(
            chat_model(
                settings.opponent_model,
                base_url=base_url,
                api_key=api_key or "not-needed",
                temperature=None,
                max_tokens=CHAT_MAX_NEW,
            )
        )

    def reply(self, request: OpponentRequest) -> OpponentReply:
        messages = self._messages(request)
        if messages is None:
            return MockOpponent().reply(request)
        try:
            answer = self.chat.invoke(messages)
        except Exception as exc:
            raise _unavailable(exc) from exc
        return _final(answer.text)

    def stream(self, request: OpponentRequest) -> Iterator[str | OpponentReply]:
        messages = self._messages(request)
        if messages is None:
            yield from MockOpponent().stream(request)
            return
        raw, shown = "", ""
        try:
            for chunk in self.chat.stream(messages):
                raw += chunk.text
                visible = visible_so_far(raw)
                # Only growth is sent; the final reply corrects anything else.
                if len(visible) > len(shown) and visible.startswith(shown):
                    yield visible[len(shown) :]
                    shown = visible
        except Exception as exc:
            raise _unavailable(exc) from exc
        yield _final(raw)

    @staticmethod
    def _messages(request: OpponentRequest) -> list[tuple[str, str]] | None:
        """The v8 prompt for the player's last turn; None for the opening (module docstring)."""
        speeches = [line.text for line in request.transcript if line.speaker == "player"]
        if not speeches:
            return None
        speech = CONTROL_TOKEN.sub("", speeches[-1])
        return [("system", SYSTEM_PROMPT), ("human", wrap(request.topic.title, speech))]


def visible_so_far(raw: str) -> str:
    """The part of a reply being written that can be shown: no reasoning, and nothing that may
    still turn into a <think> tag."""
    if "</think>" in raw:
        raw = raw.rsplit("</think>", 1)[1]
    elif "<think>" in raw:
        raw = raw.split("<think>", 1)[0]
    raw = raw.lstrip()
    return "" if raw and "<think>".startswith(raw) else raw


def _unavailable(exc: Exception) -> OpponentUnavailable:
    # Logged only: the player sees a generic "opponent unavailable" error.
    logger.warning("Opponent model call failed: %s: %s", type(exc).__name__, exc)
    return OpponentUnavailable("the model call failed")


def _final(content: str) -> OpponentReply:
    text = reply_text(content)
    if not text:
        raise OpponentUnavailable("the model gave no reply")
    return OpponentReply(text=text)
