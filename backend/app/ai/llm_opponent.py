"""The opponent on a real model behind an OpenAI-compatible API (WBS-4.3).

Built for the Kürsü v8 fine-tune (finetune/, ADR 0008), served for example by
finetune/scripts/serve_v8.ps1 or finetune/deploy/modal_v8.py. It is sent the game prompt
(v8_prompt.game_prompt, ADR 0021): the motion, both sides, its own last turn and the player's
last turn. The training prompt alone had no side, and v8 then took the player's side whenever the
player summed up the opponent's claims. The opening, when the opponent speaks first, is
v8_prompt.opening_prompt.
Sampling: the server's defaults apply (serve_v8.ps1 sets the evaluated ones), except the
repetition penalty, which GAME_SAMPLING turns off: over the whole context it penalised common
Turkish suffixes and doubled the misspelled and made-up words.
"""

import logging
import re
from collections.abc import Iterator

from langchain_core.language_models import BaseChatModel

from app.ai.opponent import OpponentReply, OpponentRequest, OpponentUnavailable
from app.ai.v8_prompt import (
    CHAT_MAX_NEW,
    SYSTEM_PROMPT,
    cut_to_sentence,
    drop_echo,
    fix_address,
    game_prompt,
    opening_prompt,
)
from app.config import settings

logger = logging.getLogger(__name__)

# Chat-template control tokens such as <|im_end|>: in a player's turn they could close the
# user message and start a new one, so they are removed before the turn reaches the model.
CONTROL_TOKEN = re.compile(r"<\|[^<>|]*\|>")
# Sent with every request; measured on the staging sessions (ADR 0021). llama-server reads it.
GAME_SAMPLING = {"repeat_penalty": 1.0}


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
                extra_body=GAME_SAMPLING,
            )
        )

    def reply(self, request: OpponentRequest) -> OpponentReply:
        messages = self._messages(request)
        try:
            answer = self.chat.invoke(messages)
        except Exception as exc:
            raise _unavailable(exc) from exc
        return _final(answer.text, request)

    def stream(self, request: OpponentRequest) -> Iterator[str | OpponentReply]:
        messages = self._messages(request)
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
        yield _final(raw, request)

    @staticmethod
    def _messages(request: OpponentRequest) -> list[tuple[str, str]]:
        """The game prompt for the opponent's next turn (module docstring)."""
        topic, side = request.topic, request.side
        own = topic.positions.for_ if side == "for" else topic.positions.against
        other = topic.positions.against if side == "for" else topic.positions.for_
        player = [line.text for line in request.transcript if line.speaker == "player"]
        if not player:
            prompt = opening_prompt(topic.title, topic.motion, side, own, other)
        else:
            mine = [line.text for line in request.transcript if line.speaker == "opponent"]
            prompt = game_prompt(
                topic.title,
                topic.motion,
                side,
                own,
                other,
                mine[-1] if mine else None,
                CONTROL_TOKEN.sub("", player[-1]),
            )
        return [("system", SYSTEM_PROMPT), ("human", prompt)]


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


def _final(content: str, request: OpponentRequest) -> OpponentReply:
    player = [line.text for line in request.transcript if line.speaker == "player"]
    text = fix_address(reply_text(content))
    if player:
        text = drop_echo(text, player[-1])
    if not text:
        raise OpponentUnavailable("the model gave no reply")
    return OpponentReply(text=text)
