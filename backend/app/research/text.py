"""Turkish-aware word matching and excerpt selection for the study room.

Words are compared by their first five letters after Turkish lowercasing (İ→i, I→ı), the
same light stemming the retrieval index uses for BM25 (rag/scripts/common.py, `prefix5`), so
"öğrencilere" matches "öğrenci". The excerpt is always a verbatim slice of the passage: the
record is shown as it is, never shortened inside a quote or corrected.
"""

import re

PREFIX = 5
EXCERPT_CHARS = 320
_WORD = re.compile(r"\w+", re.UNICODE)
_SENTENCE_END = re.compile(r"(?<=[.!?…])\s+")
# Frequent function words that would match almost every passage.
_STOPWORDS = frozenset(
    "ve ile bir bu şu o da de ki mi mı mu mü için gibi kadar daha çok en ama fakat ancak veya "
    "ya hem ne nasıl neden niçin hangi olan olarak oldu olduğu olması var yok değil her tüm "
    "ise diye sonra önce göre karşı üzerine ilgili".split()
)


def fold(text: str) -> str:
    """Lowercase with the Turkish dotted and dotless i."""
    return text.replace("İ", "i").replace("I", "ı").lower()


def stems(text: str) -> set[str]:
    """The query's content words, cut to their first five letters."""
    return {
        word[:PREFIX]
        for word in _WORD.findall(fold(text))
        if len(word) >= 2 and word not in _STOPWORDS and not word.isdigit()
    } | {word for word in _WORD.findall(text) if word.isdigit() and len(word) == 4}  # years


def overlap(query_stems: set[str], text: str) -> int:
    """How many of the query's stems occur in the text."""
    words = {word[:PREFIX] for word in _WORD.findall(fold(text))}
    return len(query_stems & words)


def excerpt(passage: str, query: str, limit: int = EXCERPT_CHARS) -> str:
    """The run of whole sentences that matches the query best, within about `limit`
    characters; a single longer sentence is cut at word boundaries around its first match."""
    passage = passage.strip()
    if len(passage) <= limit:
        return passage
    wanted = stems(query)
    spans = _sentence_spans(passage)
    scores = [overlap(wanted, passage[a:b]) for a, b in spans]
    best = max(range(len(spans)), key=lambda i: (scores[i], -i))
    start, end = spans[best]
    if end - start > limit:
        return _window(passage, start, end, wanted, limit)
    # Add sentences after and before it in turn, while they fit.
    after, before = best + 1, best - 1
    grew = True
    while grew:
        grew = False
        if after < len(spans) and spans[after][1] - start <= limit:
            end = spans[after][1]
            after += 1
            grew = True
        if before >= 0 and end - spans[before][0] <= limit:
            start = spans[before][0]
            before -= 1
            grew = True
    return passage[start:end]


def _sentence_spans(text: str) -> list[tuple[int, int]]:
    spans, start = [], 0
    for match in _SENTENCE_END.finditer(text):
        spans.append((start, match.start()))
        start = match.end()
    spans.append((start, len(text)))
    return [(a, b) for a, b in spans if b > a]


def _window(text: str, start: int, end: int, wanted: set[str], limit: int) -> str:
    first = next(
        (m.start() for m in _WORD.finditer(text, start, end) if fold(m.group())[:PREFIX] in wanted),
        start,
    )
    a = max(start, first - limit // 3)
    b = min(end, a + limit)
    # Move both ends to word boundaries, inside the window.
    while a > start and not text[a - 1].isspace():
        a += 1
    while b < end and not text[b].isspace():
        b -= 1
    return text[a:b].strip()
