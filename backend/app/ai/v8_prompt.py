"""The prompt format of the Kürsü v8 fine-tune, copied from finetune/scripts/chat_prompt.py.

Copied rather than imported, because finetune/ is not part of the backend package (nor of its
Docker image). Only the string literals are re-wrapped to fit the line length; the texts and
the functions are unchanged, and tests/backend/ai/test_llm_opponent.py checks that they still
match the original. Change them there first: v8 was trained and evaluated with these texts.
"""

SYSTEM_PROMPT = (
    "Sen bir meclis münazarasında konuşan bir milletvekilisin. Resmî ve anlaşılır Türkçe "
    "kullan, iddialarını gerekçelendir, kişilere değil fikirlere yanıt ver."
)
CHAT_TASK = (
    "Görev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt ver. "
    "Kısa ve öz konuş: en fazla 4-5 cümle, tek bir ana fikir."
)
CHAT_MAX_NEW = 300  # Turkish needs ~2.3 tokens per word; 4-5 sentences are ~100 words


def trim_words(text, limit=450):
    w = text.split()
    return text if len(w) <= limit else " ".join(w[:limit])


def wrap(topic, text):
    return f"Konu: {topic}\n\nRakibin konuşması:\n{trim_words(text.strip(), 200)}\n\n{CHAT_TASK}"


def cut_to_sentence(text):
    """Drop a trailing half sentence left by the token limit."""
    t = text.rstrip()
    end = max(t.rfind(c) for c in ".!?…")
    return t[: end + 1] if end > len(t) // 2 else t
