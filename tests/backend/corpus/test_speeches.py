"""The curated ParlaMint-TR excerpts (WBS-4.2) and the tool that checks them."""

import importlib.util
import io
import re
import sys
import tarfile
from dataclasses import replace
from pathlib import Path

import pytest

from app import speeches
from app.content import TOPICS
from app.speeches import SPEECHES, speeches_for

TOOL = Path(__file__).resolve().parents[3] / "backend" / "scripts" / "parlamint.py"


@pytest.fixture(scope="module")
def parlamint():
    spec = importlib.util.spec_from_file_location("parlamint", TOOL)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    yield module
    del sys.modules[spec.name]


@pytest.mark.parametrize("topic_id", TOPICS)
@pytest.mark.parametrize("side", ["for", "against"])
def test_every_playable_topic_has_speeches_for_both_sides(topic_id: str, side: str) -> None:
    assert len(speeches_for(topic_id, side)) >= 2


def test_speeches_belong_to_catalog_topics() -> None:
    assert {speech.topic_id for speech in SPEECHES} <= set(TOPICS)


def test_excerpts_are_unique_and_short() -> None:
    assert len({(s.speech_id, s.excerpt) for s in SPEECHES}) == len(SPEECHES)
    for speech in SPEECHES:
        assert speech.excerpt == speech.excerpt.strip()
        assert 0 < len(speech.excerpt) <= 600
        assert "[[" not in speech.excerpt  # transcript notes such as applause


@pytest.mark.parametrize(
    ("row", "bloc"),
    [
        ({"Party_status": "Coalition", "Speaker_party": "AKP"}, "government"),
        ({"Party_status": "-", "Speaker_party": "MHP"}, "government"),
        ({"Party_status": "Opposition", "Speaker_party": "MHP"}, "opposition"),
        ({"Party_status": "Opposition", "Speaker_minister": "Minister"}, "government"),
        ({"Party_status": "-", "Speaker_party": "EMEP"}, "other"),
    ],
)
def test_bloc_follows_the_retrieval_index(parlamint, row, bloc) -> None:
    assert parlamint.bloc_of(row) == bloc


def test_excerpts_name_no_party() -> None:
    party = re.compile(r"\b(AKP|AK PARTİ|CHP|MHP|HDP|BDP|İYİ Parti|Parti(si|miz)?)\b")
    assert [s.speech_id for s in SPEECHES if party.search(s.excerpt)] == []


META = "ID\tDate\tSpeaker_role\tSpeaker_minister\tSpeaker_party\tParty_status\n"


def write_corpus(path: Path, *, meta_first: bool) -> Path:
    """A two-speech archive with the layout of ParlaMint-TR.tgz."""
    sitting = "ParlaMint-TR.txt/2020/ParlaMint-TR_2020-01-02-tbmm-T27"
    files = [
        (f"{sitting}.txt", "a1\tOturumu açıyorum.\na2\tIşık ve İklim önemlidir.\n"),
        (
            f"{sitting}-meta-en.tsv",
            META
            + "a1\t2020-01-02\tChairperson\tnotMinister\t-\t-\n"
            + "a2\t2020-01-02\tRegular\tMinister\tAKP\tCoalition\n",
        ),
    ]
    with tarfile.open(path, "w:gz") as tar:
        for name, text in reversed(files) if meta_first else files:
            data = text.encode()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return path


@pytest.mark.parametrize("meta_first", [True, False])
def test_corpus_joins_text_and_metadata_in_any_order(parlamint, tmp_path, meta_first) -> None:
    corpus = list(parlamint.read_corpus(write_corpus(tmp_path / "c.tgz", meta_first=meta_first)))
    assert [(s.id, s.role, s.minister) for s in corpus] == [
        ("a1", "Chairperson", False),
        ("a2", "Regular", True),
    ]


def test_search_folds_turkish_letters_and_skips_the_chair(parlamint, tmp_path, capsys) -> None:
    archive = write_corpus(tmp_path / "c.tgz", meta_first=True)
    parlamint.search(archive, "IŞIK ve iklim|oturumu", context=50)
    out = capsys.readouterr().out
    assert "a2 2020-01-02 minister" in out
    assert "a1" not in out


@pytest.mark.parametrize(
    ("changes", "problem"),
    [
        ({}, None),
        ({"excerpt": "Işık önemlidir."}, "not verbatim"),
        ({"speaker_role": "Milletvekili"}, "wrong speaker role"),
        ({"speech_id": "a9"}, "not in the corpus"),
        ({"bloc": "opposition"}, "the bloc is government"),
    ],
)
def test_verify_reports_every_mismatch(
    parlamint, tmp_path, capsys, monkeypatch, changes, problem
) -> None:
    archive = write_corpus(tmp_path / "c.tgz", meta_first=True)
    valid = replace(
        SPEECHES[0],
        speech_id="a2",
        date=SPEECHES[0].date.replace(2020, 1, 2),
        speaker_role="Bakan",
        bloc="government",
        excerpt="Işık ve İklim",
    )
    monkeypatch.setattr(speeches, "SPEECHES", (replace(valid, **changes),))
    assert parlamint.verify(archive) == (1 if problem else 0)
    assert (problem or "All 1 excerpts match") in capsys.readouterr().out
