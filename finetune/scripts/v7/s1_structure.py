"""v7 S1: rebuild speeches with their debate structure (2011-2021 only).

Differences from Step 2 (scripts/02_build_dataset.py, whose loaders and cleaners are reused):
- The chair's turn before each speech is kept as context, and each speech gets a slot label (grup adına,
  şahsı adına, önerge, grup önerisi lehinde/aleyhinde, gündem dışı, sataşma, yerinden/60, soru-cevap...)
  from that turn and from the speech's own opening.
- Speaker headers embedded inside a paragraph ("AD SOYAD (Devamla) –", "... BAKANI X (Kocaeli) -") start
  another speaker's text; only the segments owned by the speech's own speaker are kept.
- Text is kept as a sentence list (sentence index = the unit later stages label and align). No anonymisation
  here: names are replaced by generic phrases in S5, after the annotator has found them.
- Nothing is filtered on content; procedural and number-heavy speeches are only flagged.

Usage (WSL venv, from the project root):  python scripts/v7/s1_structure.py
Output: data/processed/v7/_work/speeches.parquet, _work/names.pkl, reports/v7_s1_structure.md
"""
import pickle
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import ATTRIBUTION, LAST_DATE, RAW, REPORTS, ROOT, WORK, load_build, md_table, write_json  # noqa: E402

b = load_build()
MIN_WORDS = 40          # short replies can be the best rebuttals; S2 decides what reaches the annotator
MAX_WORDS = 2000
CHAIR_ROWS = 3          # contiguous chair rows read before a speech
OPEN_WORDS = 60         # opening words searched for the slot
CUE_WORDS = b.CUE_WORDS

UPW = r"[A-ZÇĞİÖŞÜÂÎÛ][A-ZÇĞİÖŞÜÂÎÛ'’.\-]+"
HEADER = re.compile(rf"((?:{UPW}[ ,]+){{1,12}}{UPW})\s*\(([^()]{{2,40}})\)\s*[-–—]")

# Slot rules in priority order, searched in the lower-cased chair turn and opening.
SLOT_RULES = [
    ("satasma", r"sataş|69['’]?\s*(?:uncu|'uncu)?\s*madde|69['’]?a göre|çarpıtma\w* (?:dolayı|nedeniyle)"),
    ("yerinden_60", r"\b60['’]?\s*(?:ıncı)?\s*madde|60['’]?a göre|yerinden|(?:bir|1) dakika"),
    ("soru_cevap", r"soru[- ]cevap|soru ve cevap|sorulara (?:cevap|yanıt)"),
    ("gundem_disi", r"gündem dışı"),
    ("oneri_lehinde", r"öneri\w* (?:lehinde|lehte)"),
    ("oneri_aleyhinde", r"öneri\w* (?:aleyhinde|aleyhte)"),
    ("lehinde", r"lehinde|lehte söz"),
    ("aleyhinde", r"aleyhinde|aleyhte söz"),
    ("grup_onerisi", r"grup öneri|grubu(?:nun)? öneri|grubumuzun öneri"),
    ("onerge", r"önerge"),
    ("grup_adina", r"grubu(?:muz)? adına|grubum adına|grup adına"),
    ("sahsi_adina", r"şahsı adına|şahsım adına|şahısları adına"),
    ("arastirma", r"araştırma"),
    ("butce", r"bütçe|kesin hesap"),
    ("kanun", r"kanun teklif|kanun tasarı|sıra sayılı|madde\w* (?:üzerinde|hakkında)|tümü üzerinde"),
]
SLOT_RX = [(n, re.compile(p)) for n, p in SLOT_RULES]
RECENT_CUE = re.compile(r"az önce|az evvel|biraz önce|biraz evvel|demin")


def slot_flags(text):
    low = b.tr_lower(text)
    return [n for n, rx in SLOT_RX if rx.search(low)]


def own_segments(text, surname_up):
    """Keep the parts of a paragraph owned by its speaker. Text after an embedded header belongs to the person
    the header names; it is kept only when that is the same speaker (e.g. 'X (Devamla) –' for X)."""
    ms = list(HEADER.finditer(text))
    if not ms:
        return text, 0
    segs, owner_self, start = [], True, 0
    for m in ms:
        if owner_self:
            segs.append(text[start:m.start()])
        owner_self = bool(surname_up) and surname_up in m.group(1)
        start = m.end()
    if owner_self:
        segs.append(text[start:])
    return " ".join(segs), len(ms)


def process_file(txt):
    meta_en = {r["ID"]: r for r in b.read_tsv(str(txt.with_suffix("")) + "-meta-en.tsv")}
    meta_tr = {r["ID"]: r for r in b.read_tsv(str(txt.with_suffix("")) + "-meta.tsv")}
    stats = Counter()
    parties, speakers, lower_counts = set(), set(), Counter()
    rows = []
    with open(txt, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line:
                pid, _, text = line.partition("\t")
                rows.append((pid, text))
    speeches = OrderedDict()
    for idx, (pid, text) in enumerate(rows):
        m, me, mt = b.ID_RE.match(pid), meta_en[pid], meta_tr[pid]
        for col in ("Speaker_party", "Speaker_party_name"):
            parties.update(x.strip() for x in me[col].split(";"))
            parties.update(x.strip() for x in mt[col].split(";"))
        if mt["Speaker_name"] != "-":
            speakers.add(mt["Speaker_name"])
        lower_counts.update(w for w in b.WORD_RE.findall(b.COMMENT_RE.sub(" ", text)) if w[:1].islower())
        key = (m["sit"], m["spe"])
        sp = speeches.get(key)
        if sp is None:
            sp = speeches[key] = {"key": key, "first": idx, "rows": [], "role": me["Speaker_role"], "me": me,
                                  "speaker_tr": mt["Speaker_name"], "topic_w": Counter()}
        sp["rows"].append(idx)
        if me["Topic"] not in b.IGNORED_TOPICS:
            sp["topic_w"][me["Topic"]] += len(b.COMMENT_RE.sub(" ", text).split())
    row_role = [meta_en[pid]["Speaker_role"] for pid, _ in rows]
    stats["all_speeches"] = len(speeches)
    out = []
    for order, sp in enumerate(speeches.values()):
        if sp["role"] != "Regular":
            continue
        stats["regular"] += 1
        me = sp["me"]
        sur = sp["speaker_tr"].partition(",")[0].strip()
        surname_up = b.tr_upper(sur.split()[-1]) if sur else ""
        paras, n_hdr = [], 0
        for i in sp["rows"]:
            t = b.COMMENT_RE.sub(" ", rows[i][1])
            t, h = own_segments(t, surname_up)
            n_hdr += h
            t = b.clean_paragraph(t)
            if t.strip(" .,;:…"):
                paras.append(t)
        text = "\n\n".join(paras)
        nw = b.n_words(text)
        if nw >= 80:
            stats["regular_ge80_clean"] += 1
        if not MIN_WORDS <= nw <= MAX_WORDS:
            continue
        stats["kept"] += 1
        stats["paragraphs_with_header"] += sum(bool(HEADER.search(rows[i][1])) for i in sp["rows"])
        # chair turn(s) right before the first paragraph
        chair, j = [], sp["first"] - 1
        while j >= 0 and len(chair) < CHAIR_ROWS and row_role[j] == "Chairperson":
            seg = HEADER.split(b.COMMENT_RE.sub(" ", rows[j][1]))[0]
            chair.insert(0, b.clean_paragraph(seg))
            j -= 1
        chair_text = " ".join(chair)[-400:]
        opening = " ".join(text.split()[:OPEN_WORDS])
        sl_chair, sl_open = slot_flags(chair_text), slot_flags(opening)
        slot = next((n for n, _ in SLOT_RULES if n in sl_chair or n in sl_open), "unlabelled")
        head_low = b.tr_lower(" ".join(text.split()[:CUE_WORDS]))
        low = b.tr_lower(text)
        sents = b.sentences(text)
        words = text.split()
        out.append({
            "sid": f"{me['Text_ID']}|{sp['key'][0]}|{sp['key'][1]}",
            "text_id": me["Text_ID"], "date": me["Date"], "year": int(me["Date"][:4]),
            "term": me["Term"], "sit": sp["key"][0], "spe": sp["key"][1], "order": order, "pos": sp["first"],
            "status": me["Party_status"], "minister": me["Speaker_minister"] == "Minister",
            "speaker": sp["speaker_tr"], "party": me["Speaker_party"],
            "topic": sp["topic_w"].most_common(1)[0][0] if sp["topic_w"] else "Genel",
            "chair_before": chair_text, "slot": slot, "slot_chair": sl_chair, "slot_open": sl_open,
            "cue_strong": bool(b.STRONG_CUE.search(head_low)), "cue_recent": bool(RECENT_CUE.search(head_low)),
            "interleaved": sp["rows"][-1] - sp["rows"][0] + 1 != len(sp["rows"]),
            "headers_cut": n_hdr,
            "proc": next((p for p in b.PROCEDURAL if re.search(p, low)), ""),
            "num_share": round(sum(bool(b.NUMBER_TOKEN.match(w)) for w in words) / max(1, len(words)), 3),
            "n_words": nw, "sents": [s for s, _ in sents], "para_start": [p for _, p in sents],
        })
    return out, stats, parties, speakers, lower_counts


def year_of(path):
    return int(path.parent.name) if path.parent.name.isdigit() else 0


def main():
    import pandas as pd
    files = sorted(p for p in RAW.rglob("*.txt") if p.name != "00README.txt")
    files = [p for p in files if 2011 <= year_of(p) <= int(LAST_DATE[:4])]
    print(f"S1: {len(files)} sitting files, 2011-{LAST_DATE[:4]}")
    with Pool() as pool:
        res = pool.map(process_file, files, chunksize=4)
    recs, stats, parties, speakers, lower = [], Counter(), set(), set(), Counter()
    for o, s, pa, spk, lc in res:
        recs += o
        stats.update(s)
        parties |= pa
        speakers |= spk
        lower.update(lc)
    del res
    recs = [r for r in recs if r["date"] <= LAST_DATE]
    WORK.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(recs)
    df.to_parquet(WORK / "speeches.parquet", index=False)
    with open(WORK / "names.pkl", "wb") as f:
        pickle.dump({"parties": sorted(parties), "speakers": sorted(speakers), "lower_counts": lower}, f)
    print(f"speeches: {stats['all_speeches']:,} all, {stats['regular']:,} regular, "
          f"{stats['kept']:,} kept ({MIN_WORDS}-{MAX_WORDS} clean words)")
    write_report(df, stats, len(files))


def write_report(df, stats, n_files):
    import pickle as pk
    lines = ["# v7 S1: speeches with debate structure", "", ATTRIBUTION, "",
             "Generated by `scripts/v7/s1_structure.py`. Years 2011-2021 only (2022 is the final test set and is "
             "not read). No content filter yet: procedural and number-heavy speeches are only flagged.", ""]
    ge80 = df[df.n_words >= 80]
    lines += ["## Counts", "", md_table(["Stage", "Speeches"], [
        ["Sitting files", f"{n_files:,}"],
        ["All speeches (any role)", f"{stats['all_speeches']:,}"],
        ["Regular speeches", f"{stats['regular']:,}"],
        ["Regular, ≥ 80 clean words", f"{stats['regular_ge80_clean']:,}"],
        [f"Kept: {MIN_WORDS}-{MAX_WORDS} clean words", f"{len(df):,}"],
        ["  of which ≥ 80 words", f"{len(ge80):,}"],
        ["  flagged procedural (Step 2 regex)", f"{(df.proc != '').sum():,}"],
        ["  > 30% number tokens", f"{(df.num_share > 0.3).sum():,}"],
        ["  interleaved with other speakers", f"{df.interleaved.sum():,}"],
        ["  with an embedded speaker header cut", f"{(df.headers_cut > 0).sum():,}"],
        ["Ministers among kept", f"{df.minister.sum():,}"],
    ]), ""]
    # comparison with the v2 cache (80-1500 words, not procedural, not numbers, dedup), 2011-2021 only
    v2 = ROOT / "data/processed/v2/_cache/speeches.pkl"
    if v2.exists():
        with open(v2, "rb") as f:
            v2s = pk.load(f)["speeches"]
        n_v2 = sum(s["date"] <= LAST_DATE for s in v2s)
        same = df[(df.n_words >= 80) & (df.n_words <= 1500) & (df.proc == "") & (df.num_share <= 0.3)]
        lines += ["## Agreement with the v2 speech cache", "",
                  f"v2 (`data/processed/v2/_cache/speeches.pkl`), 2011-2021, after its filters and dedup: "
                  f"**{n_v2:,}**. v7 with the same word range, procedural and number filters (before dedup): "
                  f"**{len(same):,}**. The difference comes from the header cut (text of other speakers removed), "
                  "v2's salutation stripping, and v2's dedup.", ""]
    slots = df.slot.value_counts()
    years = sorted(df.year.unique())
    rows = []
    for s in list(slots.index):
        sub = df[df.slot == s]
        rows.append([s, f"{len(sub):,}", f"{len(sub) / len(df):.1%}", int(sub.n_words.median())]
                    + [int((sub.year == y).sum()) for y in years])
    lines += ["## Slot labels", "",
              "First match in priority order, from the chair's turn before the speech or the speech's first "
              f"{OPEN_WORDS} words.", "",
              md_table(["Slot", "Speeches", "Share", "Median words"] + [str(y) for y in years], rows), ""]
    lines += ["## Reply cues and side", "", md_table(["", "Speeches", "Share"], [
        ["Strong reply cue in first 150 words (v2 rule)", f"{df.cue_strong.sum():,}", f"{df.cue_strong.mean():.1%}"],
        ["'az önce / biraz önce / demin' in first 150 words", f"{df.cue_recent.sum():,}",
         f"{df.cue_recent.mean():.1%}"],
        ["Opposition", f"{(df.status == 'Opposition').sum():,}", f"{(df.status == 'Opposition').mean():.1%}"],
        ["Coalition", f"{(df.status == 'Coalition').sum():,}", f"{(df.status == 'Coalition').mean():.1%}"],
        ["No status (-)", f"{(df.status == '-').sum():,}", f"{(df.status == '-').mean():.1%}"],
    ]), ""]
    q = df.n_words.quantile([.1, .25, .5, .75, .9, .99]).astype(int).tolist()
    lines += ["## Length (clean words)", "", md_table(["p10", "p25", "p50", "p75", "p90", "p99"], [q]), ""]
    (REPORTS / "v7_s1_structure.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_json(WORK / "s1_stats.json", dict(stats))
    print("report: reports/v7_s1_structure.md")


if __name__ == "__main__":
    main()
