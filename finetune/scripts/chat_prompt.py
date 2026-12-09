"""Turn-based debate chat: how a conversation is turned into model messages. Shared by scripts/web_ui.py and
scripts/chat_check.py so the UI and its test use the same prompts. No heavy imports.

Each user turn is wrapped in the trained rebuttal format (the model was trained on single turns), with one extra
line asking for a short answer; the last CHAT_TURNS exchanges stay in context.
"""
SYSTEM_PROMPT = ("Sen bir meclis münazarasında konuşan bir milletvekilisin. Resmî ve anlaşılır Türkçe kullan, "
                 "iddialarını gerekçelendir, kişilere değil fikirlere yanıt ver.")
CHAT_TASK = ("Görev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt ver. "
             "Kısa ve öz konuş: en fazla 4-5 cümle, tek bir ana fikir.")
CHAT_TURNS = 3
CHAT_MAX_NEW = 300  # Turkish needs ~2.3 tokens per word; 4-5 sentences are ~100 words


def trim_words(text, limit=450):
    w = text.split()
    return text if len(w) <= limit else " ".join(w[:limit])


def text_of(content):
    """Gradio chat history content can be a string or a list of parts."""
    if isinstance(content, str):
        return content
    return " ".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content or [])


def wrap(topic, text):
    return f"Konu: {topic}\n\nRakibin konuşması:\n{trim_words(text.strip(), 200)}\n\n{CHAT_TASK}"


def chat_messages(topic, history, message):
    """history: [(role, text), ...] of earlier turns, oldest first."""
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for role, text in history[-2 * CHAT_TURNS:]:
        msgs.append({"role": role, "content": wrap(topic, text) if role == "user" else text})
    msgs.append({"role": "user", "content": wrap(topic, message)})
    return msgs


def cut_to_sentence(text):
    """Drop a trailing half sentence left by the token limit."""
    t = text.rstrip()
    end = max(t.rfind(c) for c in ".!?…")
    return t[:end + 1] if end > len(t) // 2 else t
