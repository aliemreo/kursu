"""v7 S5: replace names with the annotator's generic phrases, then verify that no real name survives.

Input: data/processed/v7/_work/cand_examples.jsonl from `s6_build.py candidates`. Each record holds text parts as
lists of sentence refs [{"sid", "i", "text"}]; the speech annotations (S4) give the mentions of each sentence.

1. Replace (diff-confined): each non-historic mention is located in its sentence and only its spans (every
   occurrence of the mention text there) are replaced by its generic phrase. Matching folds I/İ/ı/i and apostrophes.
   - Wrong sentence numbers: about 70% of the mentions the annotator could not place are off by one or more
     sentences (S4 run 2026-11-15). A mention missing from its sentence moves to the nearest sentence within ±3
     that contains it.
   - A mention none of whose words is in its sentence (a name the annotator inferred, e.g. "bir partinin" -> the
     party's full name) names nothing there and is ignored.
   - A mention that is partly there (another suffix or spelling) makes the sentence unusable.
   - Nested mentions ("Sayın Ali Veli" and "Ali Veli"): the longest is replaced. A partial overlap makes the sentence
     unusable.
   - Only names are replaced. The annotator also lists titles ("Sayın Başbakan"), descriptions ("millî
     güreşçimize"), places typed as persons ("Aladağ'da") and institutions typed as parties ("TRT", "OHAL'i").
     A mention counts as a name if the anonymiser's lists match it, or a title/honorific stands next to a rarely
     ordinary capitalised word ("Sayın Soyad", "İdris Bey"), or it has 2+ such words (person/politician
     types), or the NER finds a PER entity on it (score >= NER_NAME_SCORE). Other mentions stay as spoken.
   The detectors below check every result either way.
2. Verify the result with three independent detectors; any hit drops the example:
   - the Step 2 name-list anonymiser (MPs from the metadata, party names and abbreviations, alliances);
   - a Turkish BERT NER model (PER entities), ignoring historic figures;
   - a given-name heuristic: a speaker's given name that is rare as an ordinary word, followed by a capitalised word.
3. No [KİŞİ]/[PARTİ] placeholders are produced.

  python scripts/v7/s5_deidentify.py --ann data/processed/v7/uhem/out/full
Output: _work/deid_examples.jsonl (kept, with the de-identified text), _work/s5_log.json
"""
import argparse
import json
import pickle
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import WORK, load_build, write_json  # noqa: E402

b = load_build()
NER_MODEL = "akdeniz27/bert-base-turkish-cased-ner"
NER_MIN_SCORE = 0.80
# Historic figures stay (the annotator's "historic" type). Whole phrases only, so a living "Mehmet Ali" is not
# excused by a common given name; DISTINCT words are excused alone.
HISTORIC_PHRASES = ["Mustafa Kemal Atatürk", "Gazi Mustafa Kemal", "Mustafa Kemal", "Atatürk", "İsmet İnönü",
                    "Mehmet Akif Ersoy", "Mehmet Akif", "Fatih Sultan Mehmet", "Yavuz Sultan Selim",
                    "Kanuni Sultan Süleyman", "Hz. Muhammed", "Hazreti Muhammed", "Hz. Ali", "Hz. Ömer", "Hz. Osman",
                    "Hz. Ebubekir", "Hz. Hüseyin", "Yunus Emre", "Hacı Bektaş-ı Veli", "Hacı Bektaş", "Nasreddin Hoca",
                    "Nâzım Hikmet", "Nazım Hikmet", "Adnan Menderes", "Fevzi Çakmak", "Kâzım Karabekir", "Sütçü İmam",
                    "Hasan Tahsin", "Ömer Seyfettin", "Sultan Abdülhamid", "Sultan Abdülhamit", "Sultan Alparslan",
                    "Osman Gazi", "Orhan Gazi", "Şeyh Edebali", "Mimar Sinan", "Piri Reis", "Evliya Çelebi"]
DISTINCT = {"Atatürk", "İnönü", "Menderes", "Mevlana", "Mevlânâ", "Karabekir", "Abdülhamid", "Abdülhamit"}
HISTORIC_RX = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, sorted(HISTORIC_PHRASES, key=len, reverse=True)))
                         + r")(?!\w)")


def historic_spans(text):
    return [m.span() for m in HISTORIC_RX.finditer(text)]


def in_spans(span, spans):
    return any(s <= span[0] < e or s < span[1] <= e for s, e in spans)


def is_historic_entity(word):
    w = word.replace("’", "'").split("'")[0].strip()
    return bool(HISTORIC_RX.fullmatch(w)) or all(x in DISTINCT for x in w.split())


NAME_TITLE = r"(?:Bey|Hanım|Beyefendi|Hanımefendi|Paşa)"
# Given names of some speaker that open institution names far more often than they name a person: 4,862 of the
# heuristic's matches on the S5 candidates (2026-11-15) were "Türkiye Büyük Millet Meclisi", "Türkiye Cumhuriyeti",
# "Türkiye İstatistik Kurumu"; every other frequent match was a real name.
NOT_GIVEN = {"Türkiye"}


def tr_cap(s):
    return b.tr_capitalize_first(s)


FOLD = str.maketrans({"İ": "i", "I": "i", "ı": "i", "’": "'", "‘": "'", "`": "'"})


def fold(s):
    """Case- and dot-insensitive form with the same length as s (character for character)."""
    return "".join((c.translate(FOLD).lower()[:1] or c) for c in s)


APOS = str.maketrans({"’": "'", "‘": "'", "`": "'"})


def _whole(fs, ft):
    out, i = [], fs.find(ft) if ft else -1
    while i >= 0:
        before = fs[i - 1] if i else " "
        after = fs[i + len(ft)] if i + len(ft) < len(fs) else " "
        # an apostrophe after the match means a suffix the mention lacks ("Özel" in "Özel'in"): replacing would
        # leave "sayın hatip'in", so it does not count
        if not before.isalnum() and not after.isalnum() and after != "'":
            out.append(i)
        i = fs.find(ft, i + 1)
    return out


def occurrences(sent, text):
    """Start indices of every whole-word occurrence of the mention text in the sentence: case-sensitive (apostrophes
    normalised) first, so the surname "Özel" never takes the adjective "özel"; folded (I/İ/ı/i, case) only when that
    finds nothing (the annotator writes "Idris" for "İdris")."""
    t = text.strip()
    return _whole(sent.translate(APOS), t.translate(APOS)) or _whole(fold(sent), fold(t))


def partly_present(sent, text):
    """True if any capitalised word of the mention (its stem before an apostrophe) is in the sentence."""
    fs = fold(sent)
    words = [w.replace("’", "'").split("'")[0] for w in text.split()]
    return any(fold(w) in fs for w in words if len(w) >= 3 and w[:1].isupper())


def locate(sent, text):
    """First occurrence (index, length) or (-1, 0)."""
    occ = occurrences(sent, text)
    return (occ[0], len(text.strip())) if occ else (-1, 0)


# Title stems (lowercase): "Sayın Başbakan", "Sayın Cumhurbaşkanımız" name an office, not a person.
TITLE_STEMS = ("bakan", "başbakan", "başkan", "cumhurbaşkan", "milletvekil", "vekil", "vali", "müsteşar", "genel",
               "grup", "hatip", "hatib", "komisyon", "divan", "kâtip", "katip", "üye", "sözcü", "hükûmet", "hükümet",
               "meclis", "kaymakam", "rektör", "başsavcı", "savcı", "hâkim", "hakim", "yargıç", "büyükelçi", "elçi",
               "müdür", "dekan", "profesör", "doktor", "hoca", "muhtar", "belediye")
HONORIFIC_RX = re.compile(r"^(?:Sayın|Değerli|Sevgili|Muhterem)\s+(\S+)|(\S+)\s+(?:Bey|Hanım|Beyefendi|Hanımefendi|Paşa)\b")
NER_NAME_SCORE = 0.50  # deciding that a mention is a person (more inclusive than the 0.80 drop threshold)


def stem(word):
    return word.translate(APOS).split("'")[0].strip(".,;:!?\"()")


def rare_proper(word, lower):
    """A capitalised word that is rarely an ordinary word, not a title, province or keep-word (Türk, Meclis...)."""
    w = stem(word)
    if len(w) < 3 or not w[:1].isupper() or w.isupper() or w in b.PROVINCES or w in b.KEEP_WORDS:
        return False
    lw = b.tr_lower(w)
    return not lw.startswith(TITLE_STEMS) and lower.get(lw, 0) < 50


def name_by_rules(m, ver):
    """True if the mention is a name by the lists, a title/honorific + rare proper word, or 2+ rare proper words.
    None: undecided (the NER decides, if the mention is in the sentence)."""
    t = m["text"].strip()
    if any(ver.anon(t)[1].values()):
        return True
    h = HONORIFIC_RX.search(t)
    if h and rare_proper(h.group(1) or h.group(2), ver.lower):
        return True
    caps = [w for w in t.split() if rare_proper(w, ver.lower)]
    if m["type"] in ("person", "politician") and len(caps) >= 2:
        return True
    return None


def replace_mentions(sent, mentions, is_name=None):
    """Diff-confined replacement. Returns (new_sentence, n_replaced) or (None, reason). is_name(m) -> bool filters
    the annotator's mentions to real names (S5 main); None keeps every mention."""
    spans = []
    for m in mentions:
        if m["type"] == "historic" or not m["text"].strip():
            continue
        if is_name is not None and not is_name(m):
            continue
        occ = occurrences(sent, m["text"])
        if not occ:
            return None, "mention_not_found"
        if not case_agrees(m["text"], m["replacement"]):
            return None, "replacement_case_mismatch"
        n = len(m["text"].strip())
        spans += [(i, i + n, m["replacement"].strip()) for i in occ]
    spans.sort(key=lambda s: (s[0], -(s[1] - s[0])))
    kept = []
    for s in spans:
        if kept and s[0] < kept[-1][1]:
            if s[1] <= kept[-1][1]:
                continue  # nested in (or equal to) a longer mention: that one is replaced
            return None, "overlapping_mentions"
        kept.append(s)
    spans = kept
    out, last = [], 0
    for s, e, rep in spans:
        if s == 0 or sent[:s].rstrip().endswith((".", "!", "?", ":", '"')):
            rep = tr_cap(rep)
        out.append(sent[last:s] + rep)
        last = e
    out.append(sent[last:])
    return harmonise_clitics("".join(out), [rep for _, _, rep in spans]), len(spans)


# Case agreement between a name and its generic phrase (agent read 2026-11-15: "iktidar partisinin tarafından"
# for "AK PARTİ tarafından", "iktidar partisinin olarak"). The case is read from the name's suffix (after the
# apostrophe, or the inflected ending of "Partisi/Grubu/İttifakı") and from the phrase's last word. Only clear
# endings are compared; ambiguous ones (a lone vowel) pass.
CASE_END = [("abl", r"(?:d|t)(?:a|e)n"), ("ins", r"(?:y)?l(?:a|e)"), ("loc", r"(?:n)?(?:d|t)(?:a|e)"),
            ("gen", r"(?:n)?(?:ı|i|u|ü)n"), ("dat", r"(?:y|n)?(?:a|e)"), ("acc", r"(?:y|n)?(?:ı|i|u|ü)")]
HEAD_RX = re.compile(r"(?:Parti(?:si)?|PARTİ(?:Sİ)?|Grubu|GRUBU|İttifakı|Hükûmeti|Hükümeti)(\w*)$")


def case_of(word_suffix):
    s = b.tr_lower(word_suffix)
    if not s:
        return "nom"
    for case, rx in CASE_END:
        if re.fullmatch(rf"\w*{rx}", s):
            return case
    return "other"


def mention_case(text):
    t = text.strip().translate(APOS)
    last = t.split()[-1] if t.split() else ""
    if "'" in last:
        return case_of(last.split("'", 1)[1])
    h = HEAD_RX.search(last)
    return case_of(h.group(1)) if h else "nom"


def phrase_case(rep):
    """Case of the generic phrase's last word, only when its ending is unambiguous; None otherwise."""
    w = b.tr_lower(rep.strip().split()[-1]) if rep.strip() else ""
    for case, rx in (("abl", r"(?:d|t)(?:a|e)n"), ("ins", r"(?:y)?l(?:a|e)"), ("loc", r"(?:n)?(?:d|t)(?:a|e)"),
                     ("gen", r"n(?:ı|i|u|ü)n"), ("dat", r"(?:y|n)(?:a|e)")):
        if len(w) > 4 and re.fullmatch(rf"\w+{rx}", w):
            return case
    return None


def case_agrees(text, rep):
    pc, mc = phrase_case(rep), mention_case(text)
    if mc == "other":  # "-li", "-ler", "-ki" and other derivations: the phrase cannot be checked; keep it strict
        return pc is None
    return pc is None or pc == mc


CLITIC_RX = re.compile(r"(\s+)(da|de|mı|mi|mu|mü)(?!\w)")
BACK, FRONT, ROUND = set("aıou"), set("eiöü"), set("ouöü")


def harmonise_clitics(sent, reps):
    """After a replaced phrase, the separate clitic "de/da" and the question particle "mı/mi/mu/mü" follow the new
    word's last vowel ("Sayın Özel de" -> "sayın milletvekili de", not "... da")."""
    for rep in set(reps):
        vowels = [c for c in b.tr_lower(rep) if c in BACK | FRONT]
        if not vowels:
            continue
        v = vowels[-1]

        def fix(m):
            c = m.group(2)
            if c in ("da", "de"):
                return m.group(1) + ("da" if v in BACK else "de")
            q = {("a", 0): "ı", ("ı", 0): "ı", ("o", 0): "u", ("u", 0): "u", ("e", 0): "i", ("i", 0): "i",
                 ("ö", 0): "ü", ("ü", 0): "ü"}[(v, 0)]
            return m.group(1) + "m" + q
        for variant in {rep, tr_cap(rep)}:
            pat = re.compile(re.escape(variant) + CLITIC_RX.pattern)
            sent = pat.sub(lambda m: variant + fix(m), sent)
    return sent


class Verifier:
    def __init__(self):
        with open(WORK / "names.pkl", "rb") as f:
            names = pickle.load(f)
        self.anon = b.Anonymiser(names["parties"], names["speakers"], names["lower_counts"])
        lower = self.lower = names["lower_counts"]
        given = set()
        for s in names["speakers"]:
            for g in s.partition(",")[2].split():
                if len(g) > 2 and lower.get(b.tr_lower(g), 0) < 50 and g not in b.PROVINCES and g not in NOT_GIVEN:
                    given.add(g)
        self.given_rx = re.compile(rf"(?<!\w)(?:{b.trie_regex(sorted(given))})\s+(?:[{b.UP}][a-zçğıöşüâîû]+|{NAME_TITLE})")
        self.ner = None

    def rules(self, text):
        hits = []
        _, counts = self.anon(text)
        hits += [f"anonymiser:{k}" for k, v in counts.items() if v]
        hs = historic_spans(text)
        if any(not in_spans(m.span(), hs) for m in self.given_rx.finditer(text)):
            hits.append("given_name")
        return hits

    def _pipe(self):
        if self.ner is None:
            from transformers import pipeline
            self.ner = pipeline("token-classification", model=NER_MODEL, aggregation_strategy="simple", device=0)
        return self.ner

    def per_spans(self, texts, bs=64):
        """Character spans of PER entities (score >= NER_NAME_SCORE, not historic) for each text."""
        out = []
        for i in range(0, len(texts), bs):
            for ents in self._pipe()(texts[i:i + bs], batch_size=bs):
                out.append([(e["start"], e["end"]) for e in ents if e["entity_group"] == "PER"
                            and e["score"] >= NER_NAME_SCORE and not is_historic_entity(e["word"])])
        return out

    def ner_hits(self, texts, bs=64):
        self._pipe()
        out = []
        for i in range(0, len(texts), bs):
            for ents in self.ner(texts[i:i + bs], batch_size=bs):
                bad = [e["word"] for e in ents if e["entity_group"] == "PER" and e["score"] >= NER_MIN_SCORE
                       and not is_historic_entity(e["word"])]
                out.append(bad)
        return out


def load_mentions(ann_dir, log, needed=None, lower=None):
    """sid -> sentence index -> mentions, re-anchored to the sentence that contains them (see the docstring)."""
    import pandas as pd
    from prompts import merge_speech
    recs = {}
    for p in sorted(Path(ann_dir).glob("speech_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            recs[r["id"]] = r
    sp = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "sents"])
    sents_of = {r.sid: list(r.sents) for r in sp.itertuples()}
    mentions = {}
    for sid, r in merge_speech(recs).items():
        sents, by = sents_of.get(sid, []), {}
        for m in r["ann"].get("mentions", []):
            j = int(m["sent"])
            if m["type"] != "historic" and m["text"].strip() and sents:
                if not (0 <= j < len(sents)) or not occurrences(sents[j], m["text"]):
                    near = [j + d for d in (-1, 1, -2, 2, -3, 3)
                            if 0 <= j + d < len(sents) and occurrences(sents[j + d], m["text"])]
                    if near:
                        log["mention_reanchored"] += 1
                        j = near[0]
                    elif not (0 <= j < len(sents)) or not partly_present(sents[j], m["text"]):
                        log["mention_absent_ignored"] += 1
                        continue
            key = (fold(m["text"].strip()), m["replacement"].strip())
            if any((fold(x["text"].strip()), x["replacement"].strip()) == key for x in by.get(j, [])):
                continue  # the same mention twice in one sentence: every occurrence is replaced anyway
            by.setdefault(j, []).append(m)
        if needed is None or sid in needed:
            propagate(sents, by, lower, log)
        mentions[sid] = by
    return mentions


def propagate(sents, by, lower, log):
    """The annotator often lists a name once and misses its repeats in the same speech (the detectors then drop the
    example). Copy each annotated form, with the replacement of its nearest annotated sentence, to every other
    sentence of the speech where the exact form occurs (case-sensitive, whole word). Forms that could be ordinary
    words are not copied: single words whose lowercase form is common in the corpus (the anonymiser's rule)."""
    forms = {}
    for j, ms in by.items():
        for m in ms:
            t = m["text"].strip()
            if m["type"] == "historic" or not t:
                continue
            if " " not in t and lower.get(b.tr_lower(t.translate(APOS).split("'")[0]), 0) >= 50:
                continue
            forms.setdefault(t.translate(APOS), []).append((j, m))
    for k, s in enumerate(sents):
        have = {fold(x["text"].strip()) for x in by.get(k, [])}
        s2 = s.translate(APOS)
        for t, src in forms.items():
            if fold(t) in have or not _whole(s2, t):
                continue
            j, m = min(src, key=lambda x: abs(x[0] - k))
            by.setdefault(k, []).append({**m, "sent": k})
            have.add(fold(t))
            log["mention_propagated"] += 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ann", required=True, help="folder with the S4 speech shards")
    ap.add_argument("--inp", default=str(WORK / "cand_examples.jsonl"))
    ap.add_argument("--out", default=str(WORK / "deid_examples.jsonl"))
    args = ap.parse_args()
    log, kept, texts = Counter(), [], []
    ver = Verifier()
    recs = [json.loads(line) for line in open(args.inp, encoding="utf-8")]
    needed = {ref["sid"] for r in recs for refs in r["parts"].values() for ref in refs}
    mentions = load_mentions(args.ann, log, needed, ver.lower)
    # Which annotated mentions are names? The annotator also lists titles ("Sayın Başbakan"), descriptions
    # ("millî güreşçimize"), places typed as persons ("Aladağ'da") and institutions typed as parties ("TRT", "OHAL'i");
    # replacing those changed the MPs' meaning (de-identification read, 2026-11-15). Rules first, then the NER on the
    # sentences with undecided mentions: a mention is a name if a PER entity overlaps it.
    rule_of, ner_sents = {}, {}
    for r in recs:
        for refs in r["parts"].values():
            for ref in refs:
                key = (ref["sid"], int(ref["i"]))
                for m in mentions.get(ref["sid"], {}).get(int(ref["i"]), []):
                    if m["type"] == "historic" or id(m) in rule_of:
                        continue
                    rule_of[id(m)] = name_by_rules(m, ver)
                    if rule_of[id(m)] is None and occurrences(ref["text"], m["text"]):
                        ner_sents[key] = ref["text"]
    keys = list(ner_sents)
    per = dict(zip(keys, ver.per_spans([ner_sents[k] for k in keys])))
    log["ner_sentences_for_names"] = len(keys)

    def name_filter(key, sent):
        def is_name(m):
            v = rule_of.get(id(m))
            if v is None:  # a PER entity overlaps one of the mention's occurrences
                n = len(m["text"].strip())
                v = any(s < o + n and o < e for o in occurrences(sent, m["text"]) for s, e in per.get(key, []))
            log["mention_name" if v else "mention_not_a_name_kept"] += 1
            return v
        return is_name

    for r in recs:
        log["candidates"] += 1
        ok, parts = True, {}
        for name, refs in r["parts"].items():
            out = []
            for ref in refs:
                key = (ref["sid"], int(ref["i"]))
                ms = mentions.get(ref["sid"], {}).get(int(ref["i"]), [])
                new, n = replace_mentions(ref["text"], ms, name_filter(key, ref["text"]))
                if new is None:
                    ok = False
                    log[f"drop:{n}"] += 1
                    break
                log["replacements"] += n
                out.append(new)
            if not ok:
                break
            parts[name] = out
        if not ok:
            continue
        # the annotator's topic label is shown in the prompt ("Konu: ..."): names there -> the CAP topic label
        if ver.rules(r["topic"]):
            log["topic_named_fallback_cap"] += 1
            r["topic"] = r["cap"]
        hits = [h for p in parts.values() for s in p for h in ver.rules(s)]
        if hits:
            log["drop:rules"] += 1
            for h in set(hits):
                log[f"hit:{h}"] += 1
            continue
        r["deid"] = parts
        kept.append(r)
        texts.append(r["topic"] + ". " + " ".join(s for p in parts.values() for s in p))
    ner = ver.ner_hits(texts)
    final = []
    for r, bad in zip(kept, ner):
        if bad:
            log["drop:ner"] += 1
            continue
        final.append(r)
    with open(args.out, "w", encoding="utf-8") as f:
        for r in final:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    log["kept"] = len(final)
    write_json(WORK / "s5_log.json", dict(log))
    print(dict(log))


if __name__ == "__main__":
    main()
