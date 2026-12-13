"""Turkish word matching and excerpt selection for the study room."""

import pytest

from app.research.text import EXCERPT_CHARS, excerpt, fold, overlap, stems


def test_fold_uses_the_turkish_i() -> None:
    assert fold("IŞIK İZMİR") == "ışık izmir"


def test_stems_match_inflected_words_and_skip_function_words() -> None:
    query = stems("öğrencilere ve ücretsiz ulaşım 2016")
    assert {"öğren", "ücret", "ulaşı", "2016"} <= query
    assert "ve" not in query
    assert overlap(query, "Öğrencinin ulaşımı") == 2


def test_a_short_passage_is_its_own_excerpt() -> None:
    assert excerpt("  Kısa bir konuşma.  ", "konuşma") == "Kısa bir konuşma."


@pytest.mark.parametrize(
    "passage",
    [
        "Giriş cümlesi burada. " * 10
        + "Kanal İstanbul projesi çevreye zarar verir. "
        + "Başka bir konu. " * 20,
        # One very long sentence without full stops.
        " ".join(["kelime"] * 120 + ["Kanal", "İstanbul", "projesi"] + ["kelime"] * 120),
    ],
)
def test_the_excerpt_is_verbatim_short_and_on_topic(passage: str) -> None:
    chosen = excerpt(passage, "Kanal İstanbul")
    assert chosen in passage
    assert 0 < len(chosen) <= EXCERPT_CHARS
    assert "Kanal İstanbul" in chosen
    assert chosen == chosen.strip()
