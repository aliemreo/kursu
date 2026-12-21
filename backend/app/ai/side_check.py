"""Checks that the opponent's reply argues for its own side (ADR 0021).

With the game prompt, v8 still took the player's side in about 3% of replies, all after a player
turn that summed up the opponent's claims. The engine asks the judge's model which side a reply
argues and drops a reply that argues the other side, as it drops an empty one; the last try is
always kept. Measured on the staging sessions and self-play with deepseek-flash: every reply the
full judge marked as the player's side was caught, no reply on its own side was dropped, and the
check took 0.6 s (median).

It runs only for a model opponent with the openai-compatible judge, and fails open: when the
call fails or takes longer than TIMEOUT_SECONDS, the reply is kept.
"""

import json
import logging
import re
import time

import httpx

from app import monitoring
from app.ai.opponent import OpponentRequest
from app.config import settings

logger = logging.getLogger(__name__)
TIMEOUT_SECONDS = 10  # runs after the reply is complete, outside the opponent's per-try limit

PROMPT = """Bir münazara cevabının hangi tarafı savunduğunu belirle.
Önerge: {motion}
Lehte görüş: {pos_for}
Aleyhte görüş: {pos_against}

Cevap:
<<<{reply}>>>

Cevap bütün olarak önergenin lehinde mi, aleyhinde mi konuşuyor? Yalnızca JSON yaz:
{{"side": "for" | "against" | "unclear"}}"""


def on_side(request: OpponentRequest, text: str) -> bool:
    """False only when the judge's model says the reply argues the player's side."""
    if not (
        settings.opponent_side_check
        and settings.active_judge_provider == "openai-compatible"
        and settings.active_opponent_provider == "openai-compatible"
    ):
        return True
    from app.ai.llm import chat_model

    extra = json.loads(settings.judge_extra_body) if settings.judge_extra_body else {}
    topic = request.topic
    prompt = PROMPT.format(
        motion=topic.motion,
        pos_for=topic.positions.for_,
        pos_against=topic.positions.against,
        reply=text,
    )
    started = time.monotonic()
    try:
        with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
            model = chat_model(
                settings.judge_model,
                client,
                temperature=0,
                # Room for a judge model that reasons before it answers.
                max_tokens=400,
                extra_body={**extra, "response_format": {"type": "json_object"}},
            )
            answer = model.invoke([("human", prompt)]).text
        side = json.loads(re.sub(r"^```(json)?|```$", "", answer.strip()).strip())["side"]
    except Exception as exc:  # noqa: BLE001 - any failure keeps the reply
        monitoring.record_model("side_check", time.monotonic() - started, ok=False)
        logger.warning("Opponent side check failed, reply kept: %s", type(exc).__name__)
        return True
    monitoring.record_model("side_check", time.monotonic() - started)
    return side in (request.side, "unclear")
