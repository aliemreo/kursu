"""Shared helpers. Cleaning and Turkish text helpers copied from finetune/scripts/02_build_dataset.py
(anonymisation and salutation stripping left out: the index keeps names and keeps speech text as spoken)."""
import csv
import os
import re
import unicodedata
from pathlib import Path

import yaml

csv.field_size_limit(2**31 - 1)
# Everything runs locally from the pinned HF cache. Online, transformers also picked up an unmerged bot-converted
# safetensors file from a pull-request branch of bge-m3 (bit-identical, checked 2026-10-29, but not the pinned file).
os.environ.setdefault("HF_HUB_OFFLINE", "1")

ROOT = Path(__file__).resolve().parent.parent


def load_config(path=ROOT / "configs" / "rag.yaml"):
    """configs/rag.yaml. RAG_DATA_DIR moves the data folders (raw corpus, processed data, index, reports) to another
    root with the same layout, e.g. the serve bundle (scripts/05_pack_serve.py) or a deploy build
    (scripts/build_serve.sh); unset, they are the folders of this directory."""
    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    data_dir = os.environ.get("RAG_DATA_DIR")
    if data_dir:
        base = Path(data_dir).resolve()
        cfg["corpus"]["raw_dir"] = str(base / "data" / "raw" / "ParlaMint-TR.txt")
        cfg["paths"].update(processed=str(base / "data" / "processed"), index=str(base / "index"),
                            reports=str(base / "reports"))
    return cfg


# ---------------------------------------------------------------- Turkish text
UP = "A-ZÇĞİÖŞÜÂÎÛ"


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def n_words(s):
    return len(s.split())


# ---------------------------------------------------------------- cleaning
COMMENT_RE = re.compile(r"\[\[.*?\]\]")
PAREN_NOTE_RE = re.compile(
    r"\((?:[^()]|\([^()]*\))*?(?:alkış|gürültü|sıralarından|mikrofon|karşılıklı laf atmalar|kapatıldı)"
    r"(?:[^()]|\([^()]*\))*?\)", re.I)
QUOTES = str.maketrans({"“": '"', "”": '"', "„": '"', "«": '"', "»": '"', "‘": "'", "’": "'", "‚": "'",
                        "`": "'", "´": "'", "­": None, "​": None, "﻿": None})


def clean_paragraph(p):
    p = COMMENT_RE.sub(" ", p)
    p = PAREN_NOTE_RE.sub(" ", p)
    p = unicodedata.normalize("NFC", p).translate(QUOTES)
    p = re.sub(r"\s+", " ", p).strip()
    p = re.sub(r"\s+([,.;:!?])", r"\1", p)
    return p


SENT_SPLIT = re.compile(rf"(?:(?<=[.!?…])|(?<=[.!?…][\"')]))\s+(?=[\"'(]*[{UP}0-9\[])")


def split_sentences(text):
    return [s.strip() for s in SENT_SPLIT.split(text) if s.strip()]


# ---------------------------------------------------------------- BM25 tokenizer (same for index and query)
# Corpus spelling uses circumflexes (Hükûmet, millî, hâlâ) that users rarely type, so fold them;
# "hükûmet" folds to "hükumet" but is typed "hükümet". Suffixes after an apostrophe (Türkiye'nin) are dropped.
FOLD = str.maketrans({"â": "a", "î": "i", "û": "u"})
APOS_SUFFIX = re.compile(r"(\w)['’]\w+")
TOKEN_RE = re.compile(r"\w+")
STOPWORDS = set("""
ve veya ile ya da de ki mi mı mu mü bir bu şu o bunu şunu onu bunun onun bunlar onlar için gibi kadar daha çok en
ama fakat ancak ise eğer hem ne neden niçin nasıl her hiç olan olarak olup oldu olduğu olduğunu var yok değil
ben biz sen siz benim bizim sizin sayın değerli teşekkür ederim efendim yani şey zaman sonra önce
""".split())


def bm25_tokens(text, stem="prefix5", stemmer=None):
    """Turkish-aware tokens: İ→i, I→ı lowercasing, circumflex folding, apostrophe suffixes dropped, stopwords removed,
    then stem = "prefix5" (keep the first 5 characters), "snowball" (needs a PyStemmer turkish stemmer) or "none"."""
    text = APOS_SUFFIX.sub(r"\1", text)
    toks = [t for t in TOKEN_RE.findall(tr_lower(text).translate(FOLD)) if t not in STOPWORDS and t != "_"]
    toks = [("hükümet" + t[7:]) if t.startswith("hükumet") else t for t in toks]
    if stem == "prefix5":
        return [t[:5] for t in toks]
    if stem == "snowball":
        return stemmer.stemWords(toks)
    return toks


# ---------------------------------------------------------------- loading
ID_RE = re.compile(r"^(?P<prefix>tbmm-\d{4}-\d{2}-\d{2})sit(?P<sit>\d+)spe(?P<spe>\d+)par(?P<par>\d+)$")


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def apply_party_corrections(df, path=ROOT / "configs" / "party_corrections.yaml"):
    """Replace party and side for the speakers and dates in configs/party_corrections.yaml (metadata the speaker's own
    words contradict). Party_status stays as the record has it. Returns (df, number of rows changed)."""
    with open(path, encoding="utf-8") as f:
        entries = (yaml.safe_load(f) or {}).get("corrections") or []
    changed = 0
    for e in entries:
        rows = (df.speaker_name == e["speaker_name"]) & (df.date >= e["date_from"]) & (df.date <= e["date_to"])
        for col in ("party", "party_name_tr", "party_name_en", "side"):
            if col in e and col in df.columns:
                df.loc[rows, col] = e[col]
        changed += int(rows.sum())
    return df, changed


def load_chunks(cols, cfg=None):
    """Read chunks.parquet columns. index/chunk_ids.parquet fixes the row order shared by all indexes; it is written
    on first use and checked afterwards, so a changed chunks.parquet can never be paired with old index rows."""
    import pandas as pd
    cfg = cfg or load_config()
    index = ROOT / cfg["paths"]["index"]
    ch = pd.read_parquet(ROOT / cfg["paths"]["processed"] / "chunks.parquet", columns=["chunk_id"] + cols)
    ids = index / "chunk_ids.parquet"
    if ids.exists():
        order = pd.read_parquet(ids).chunk_id
        assert order.equals(ch.chunk_id), "chunks.parquet changed since the index was built; rebuild everything"
    else:
        index.mkdir(parents=True, exist_ok=True)
        ch[["chunk_id"]].to_parquet(ids, index=False)
    return ch


def display_name(name):
    """'Aydın, Ahmet' -> 'Ahmet Aydın'."""
    if "," in name:
        surname, given = name.split(",", 1)
        return f"{given.strip()} {surname.strip()}"
    return name
