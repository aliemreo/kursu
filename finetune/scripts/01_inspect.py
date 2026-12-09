"""Step 1: inspect ParlaMint-TR plain-text + TSV files and write reports/01_inspect.md.

Prints only counts and short samples, never whole speeches.
Usage: python scripts/01_inspect.py [--raw data/raw/ParlaMint-TR.txt] [--out reports/01_inspect.md]
"""
import argparse
import csv
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

csv.field_size_limit(sys.maxsize if sys.maxsize < 2**31 else 2**31 - 1)

ID_RE = re.compile(r"^(?P<prefix>.+?)sit(?P<sit>\d+)spe(?P<spe>\d+)par(?P<par>\d+)$")
COMMENT_RE = re.compile(r"\[\[(.*?)\]\]")
PAREN_RE = re.compile(r"\(([^()]{1,120})\)")
PAREN_NOTE_RE = re.compile(r"alkış|gürültü|sıralarından|mikrofon|karşılıklı laf atmalar|kapatıldı", re.I)
IGNORED_TOPICS = {"Other", "Mix"}


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def read_txt(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            pid, _, text = line.partition("\t")
            rows.append((pid, text))
    return rows


def pct(values, ps=(5, 10, 25, 50, 75, 90, 95, 99)):
    if not values:
        return {}
    s = sorted(values)
    return {p: s[min(len(s) - 1, int(round(p / 100 * (len(s) - 1))))] for p in ps}


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw/ParlaMint-TR.txt")
    ap.add_argument("--out", default="reports/01_inspect.md")
    args = ap.parse_args()
    raw = Path(args.raw)

    files_per_year = Counter()
    rows_per_year = Counter()
    speeches_per_year = Counter()
    regular_speeches_per_year = Counter()
    role_c, status_c, role_status_c = Counter(), Counter(), Counter()
    topic_rows = Counter()
    topic_speech_raw = Counter()      # majority topic ignoring Other/Mix, else Genel
    comments = Counter()
    paren_notes = Counter()
    sitting_vals, agenda_vals, lang_vals = Counter(), Counter(), Counter()
    party_en, party_tr = Counter(), Counter()
    topic_en_tr = defaultdict(Counter)
    problems = Counter()
    regular_words = []
    inrange_topic, inrange_status = Counter(), Counter()
    interleaved = 0
    mixed_role_speeches = 0
    mixed_status_speeches = 0
    columns_seen = None
    total_speeches = 0

    txt_files = sorted(p for p in raw.rglob("*.txt") if p.name != "00README.txt")
    for i, txt in enumerate(txt_files, 1):
        base = txt.with_suffix("")
        meta_en = read_tsv(Path(str(base) + "-meta-en.tsv"))
        meta_tr = read_tsv(Path(str(base) + "-meta.tsv"))
        rows = read_txt(txt)
        if columns_seen is None:
            columns_seen = list(meta_en[0].keys())
        elif list(meta_en[0].keys()) != columns_seen:
            problems["column set differs"] += 1

        year = txt.parent.name
        files_per_year[year] += 1
        rows_per_year[year] += len(rows)

        en_by_id = {r["ID"]: r for r in meta_en}
        tr_by_id = {r["ID"]: r for r in meta_tr}
        if len(meta_en) != len(rows):
            problems["meta-en row count != txt row count"] += 1
        if [r["ID"] for r in meta_en] != [pid for pid, _ in rows]:
            problems["meta-en row order != txt row order"] += 1

        speeches = {}  # spe -> dict
        for idx, (pid, text) in enumerate(rows):
            m = ID_RE.match(pid)
            meta = en_by_id.get(pid)
            if not m:
                problems["ID does not match sit/spe/par pattern"] += 1
                continue
            if meta is None:
                problems["txt row without meta-en row"] += 1
                continue
            if meta["Text_ID"] != txt.stem:
                problems["Text_ID != file name"] += 1
            tr = tr_by_id.get(pid)
            role, status, topic = meta["Speaker_role"], meta["Party_status"], meta["Topic"]
            role_c[role] += 1
            status_c[status] += 1
            role_status_c[(role, status)] += 1
            topic_rows[topic] += 1
            sitting_vals[meta["Sitting"]] += 1
            agenda_vals[meta["Agenda"]] += 1
            lang_vals[meta["Lang"]] += 1
            party_en[(meta["Speaker_party"], meta["Speaker_party_name"])] += 1
            if tr:
                party_tr[(tr["Speaker_party"], tr["Speaker_party_name"])] += 1
                topic_en_tr[topic][tr["Topic"]] += 1
            for c in COMMENT_RE.findall(text):
                comments[c.strip()] += 1
            for c in PAREN_RE.findall(COMMENT_RE.sub(" ", text)):
                if PAREN_NOTE_RE.search(c):
                    paren_notes[c.strip()] += 1

            key = (m["sit"], m["spe"])
            sp = speeches.setdefault(key, {"idx": [], "roles": set(), "status": set(),
                                           "topics": Counter(), "words": 0})
            sp["idx"].append(idx)
            sp["roles"].add(role)
            sp["status"].add(status)
            sp["st"] = status
            clean = COMMENT_RE.sub(" ", text)
            n = len(clean.split())
            sp["words"] += n
            if topic not in IGNORED_TOPICS:
                sp["topics"][topic] += n

        for sp in speeches.values():
            total_speeches += 1
            speeches_per_year[year] += 1
            idx = sp["idx"]
            if idx[-1] - idx[0] + 1 != len(idx):
                interleaved += 1
            if len(sp["roles"]) > 1:
                mixed_role_speeches += 1
            if len(sp["status"]) > 1:
                mixed_status_speeches += 1
            t = sp["topics"].most_common(1)[0][0] if sp["topics"] else "Genel"
            topic_speech_raw[t] += 1
            if sp["roles"] == {"Regular"}:
                regular_speeches_per_year[year] += 1
                regular_words.append(sp["words"])
                if 80 <= sp["words"] <= 1500:
                    inrange_topic[t] += 1
                    inrange_status[sp["st"]] += 1
        if i % 200 == 0:
            print(f"{i}/{len(txt_files)} files", flush=True)

    # ---- report ----
    years = sorted(files_per_year)
    total_rows = sum(rows_per_year.values())
    in_range = sum(80 <= w <= 1500 for w in regular_words)
    bins = [0, 20, 50, 80, 150, 300, 500, 800, 1500, 3000, 10**9]
    hist = Counter()
    for w in regular_words:
        for lo, hi in zip(bins, bins[1:]):
            if lo <= w < hi:
                hist[(lo, hi)] += 1
                break
    p = pct(regular_words)
    topic_map = {en: c.most_common(1)[0][0] for en, c in topic_en_tr.items()}

    md = []
    md.append("# Step 1: Corpus inspection\n")
    md.append("Data: ParlaMint-TR 5.0, http://hdl.handle.net/11356/2004, licence CC BY 4.0.\n")
    md.append(f"Files: {len(txt_files)} sittings, {total_rows:,} rows (paragraphs), "
              f"{total_speeches:,} reconstructed speeches.\n")
    md.append("## Structural checks\n")
    md.append(f"- Columns ({len(columns_seen)}): `{', '.join(columns_seen)}`")
    md.append(f"- Problems: {dict(problems) if problems else 'none'}")
    md.append(f"- `Sitting` values: {dict(sitting_vals.most_common(3))}; `Agenda` values: {dict(agenda_vals.most_common(3))}")
    md.append(f"- `Lang` values: {dict(lang_vals)}")
    md.append(f"- Speeches whose paragraphs are interleaved with other rows: {interleaved:,} "
              f"({interleaved / total_speeches:.1%})")
    md.append(f"- Speeches with more than one `Speaker_role`: {mixed_role_speeches}; "
              f"with more than one `Party_status`: {mixed_status_speeches}\n")

    md.append("## Per year\n")
    md.append(table(["Year", "Files", "Rows", "Speeches", "Regular speeches"],
                    [(y, files_per_year[y], f"{rows_per_year[y]:,}", f"{speeches_per_year[y]:,}",
                      f"{regular_speeches_per_year[y]:,}") for y in years]) + "\n")

    md.append("## Rows by speaker role and party status\n")
    md.append(table(["Role", "Party_status", "Rows", "Share"],
                    [(r, s, f"{n:,}", f"{n / total_rows:.1%}") for (r, s), n in role_status_c.most_common()]) + "\n")
    md.append(f"Totals by role: {dict(role_c)}; by status: {dict(status_c)}\n")

    md.append("## Topics\n")
    md.append("Speech-level topic = most common paragraph topic weighted by words, ignoring `Other`/`Mix`, else `Genel`. "
              "Turkish label = most frequent label in `-meta.tsv` for the same rows.\n")
    tot_sp = sum(topic_speech_raw.values())
    names = sorted(set(topic_rows) | set(topic_speech_raw), key=lambda t: -topic_rows.get(t, 0))
    md.append(table(["Topic", "Turkish label (meta.tsv)", "Rows", "Row share", "Speeches", "Speech share"],
                    [(t, topic_map.get(t, "-"), f"{topic_rows.get(t, 0):,}", f"{topic_rows.get(t, 0) / total_rows:.1%}",
                      f"{topic_speech_raw.get(t, 0):,}", f"{topic_speech_raw.get(t, 0) / tot_sp:.1%}") for t in names]) + "\n")

    md.append("## Word counts of reconstructed regular speeches\n")
    md.append(f"After removing `[[...]]` only. n = {len(regular_words):,}; mean {statistics.mean(regular_words):.0f}; "
              f"in 80–1,500 words: {in_range:,} ({in_range / len(regular_words):.1%})\n")
    md.append(table(["Percentile"] + [str(k) for k in p], [["Words"] + [str(v) for v in p.values()]]) + "\n")
    md.append(table(["Words", "Speeches", "Share"],
                    [(f"{lo}–{hi - 1}" if hi < 10**9 else f"{lo}+", f"{hist[(lo, hi)]:,}",
                      f"{hist[(lo, hi)] / len(regular_words):.1%}") for lo, hi in zip(bins, bins[1:])]) + "\n")

    md.append("### Regular speeches with 80–1,500 words\n")
    md.append(f"By party status: {dict(inrange_status)}\n")
    md.append(table(["Topic", "Speeches", "Share"],
                    [(t, f"{n:,}", f"{n / in_range:.1%}") for t, n in inrange_topic.most_common()]) + "\n")

    md.append("## Most frequent `[[...]]` comments\n")
    md.append(f"{sum(comments.values()):,} comments, {len(comments):,} distinct.\n")
    md.append(table(["Comment (first 80 chars)", "Count"],
                    [(c[:80].replace("|", "/"), f"{n:,}") for c, n in comments.most_common(30)]) + "\n")
    md.append("## Parenthesised notes left outside `[[...]]` that match the cleaning words\n")
    md.append(f"{sum(paren_notes.values()):,} notes, {len(paren_notes):,} distinct.\n")
    md.append(table(["Note (first 80 chars)", "Count"],
                    [(c[:80].replace("|", "/"), f"{n:,}") for c, n in paren_notes.most_common(15)]) + "\n")

    md.append("## Parties in metadata\n")
    md.append(table(["Speaker_party", "English name", "Rows"],
                    [(a, b, f"{n:,}") for (a, b), n in party_en.most_common()]) + "\n")
    md.append(table(["Speaker_party (meta.tsv)", "Turkish name", "Rows"],
                    [(a, b, f"{n:,}") for (a, b), n in party_tr.most_common()]) + "\n")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md), encoding="utf-8")
    Path("reports/01_topic_labels_from_meta.json").write_text(
        json.dumps(topic_map, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
