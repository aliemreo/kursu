"""Step 2: clean, anonymise, deduplicate, pair and split ParlaMint-TR into chat-format JSONL.

Stages (cached in data/processed/_cache so later stages can be rerun quickly):
  speeches  2.1-2.4: join, rebuild, filter, clean, anonymise, deduplicate  -> speeches.pkl
  examples  2.5-2.7: pairs, position speeches, token lengths, split, sample -> train/val/test.jsonl
  card      2.8: reports/data_card.md (also written at the end of `examples`)

Usage (WSL venv):  python scripts/02_build_dataset.py [--stage all|speeches|examples] [--review N]
Prints counts and short samples only, never whole speeches.
"""
import argparse
import csv
import hashlib
import json
import pickle
import random
import re
import unicodedata
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

csv.field_size_limit(2**31 - 1)

RAW = Path("data/raw/ParlaMint-TR.txt")
OUT = Path("data/processed")
CACHE = OUT / "_cache"
REPORTS = Path("reports")
SEED = 3407

SYSTEM_PROMPT = ("Sen bir meclis münazarasında konuşan bir milletvekilisin. Resmî ve anlaşılır Türkçe kullan, "
                 "iddialarını gerekçelendir, kişilere değil fikirlere yanıt ver.")
TOKENIZERS = {"qwen3.5-9b": "unsloth/Qwen3.5-9B",
              "gemma-4-12b": "unsloth/gemma-4-12b-it",
              "gemma-4-e4b": "unsloth/gemma-4-E4B-it"}
MAX_TOKENS = 2048
MIN_WORDS, MAX_WORDS, TRIM_WORDS = 80, 1500, 450
TRAIN_END, VAL_START, VAL_END, TEST_START = "2021-06-30", "2021-07-01", "2021-12-31", "2022-01-01"
TRAIN_CAP, VAL_N, TEST_N = 24000, 500, 300
TASK_A_SHARE, TOPIC_CAP, GENEL_CAP = 0.70, 0.15, 0.29
PAIR_WINDOW = 3
MIN_CONTINUATION_WORDS = 60
PAIRING = "v1"  # v1: next 3 speeches + topic rule (2.5); v2: real rebuttals only (see build_candidates)
# v2 rebuttal cues, searched in the lower-cased first 150 words of B. Label check (reports/rebuttal_labels.md):
# STRONG + A directly before B -> 82% real replies to A, 0% non-replies; "biraz önce/evvel" ~73%.
STRONG_CUE = re.compile(
    r"sayın hatip|değerli hatip|hatibin|hatip arkadaş|konuşmacı|benden önce (konuşan|söz alan)|"
    r"\b(dediniz|söylediniz|ifade ettiniz|iddia ettiniz|bahsettiniz|belirttiniz|buyurdunuz|dile getirdiniz|"
    r"ithamda bulundunuz|itham ettiniz)\b|sataş|şahsıma|grubumuza (yönelik|dönük)|69'a göre|"
    r"cevap vermek istiyorum|cevaben|"
    r"(hatip|konuşmacı|\[kişi\]|arkadaşımız|vekil|bakan)[^.]{0,60}"
    r"\b(dedi|söyledi|iddia etti|ifade etti|itham etti|ithamda bulundu|bahsetti)\b")
BIRAZ_CUE = re.compile(r"biraz önce|biraz evvel")
CUE_WORDS = 150

ID_RE = re.compile(r"^(?P<prefix>.+?)sit(?P<sit>\d+)spe(?P<spe>\d+)par(?P<par>\d+)$")
WORD_RE = re.compile(r"\w+")
IGNORED_TOPICS = {"Other", "Mix"}

# ---------------------------------------------------------------- Turkish text helpers
UP = "A-ZÇĞİÖŞÜÂÎÛ"


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def tr_capitalize_first(s):
    """Upper-case the first letter, unless the text starts with a digit (keeps "2'nci")."""
    for i, c in enumerate(s):
        if c.isdigit():
            return s
        if c.isalpha():
            return s[:i] + tr_upper(c) + s[i + 1:]
    return s


def n_words(s):
    return len(s.split())


# ---------------------------------------------------------------- 2.1 procedural filter
PROCEDURAL = [
    r"oylarınıza sunuyorum", r"kabul edenler", r"kabul etmeyenler", r"yoklama", r"birleşimi kapatıyorum",
    r"birleşimi açıyorum", r"söz talebi", r"karar yeter sayısı",
]
NUMBER_TOKEN = re.compile(r"^[\W_]*\d[\d.,%/:+\-–]*(?:['’]\w+)?[\W_]*$")

# ---------------------------------------------------------------- 2.2 cleaning
COMMENT_RE = re.compile(r"\[\[.*?\]\]")
PAREN_NOTE_RE = re.compile(
    r"\((?:[^()]|\([^()]*\))*?(?:alkış|gürültü|sıralarından|mikrofon|karşılıklı laf atmalar|kapatıldı)"
    r"(?:[^()]|\([^()]*\))*?\)", re.I)
QUOTES = str.maketrans({"“": '"', "”": '"', "„": '"', "«": '"', "»": '"', "‘": "'", "’": "'", "‚": "'",
                        "`": "'", "´": "'", "\u00ad": None, "\u200b": None, "\ufeff": None})
HYPHEN_BREAK = re.compile(r"(\w)-\s*\n\s*(\w)")
GREETING_WORDS = set("""
sayın başkan başkanım başkanımız değerli kıymetli saygıdeğer muhterem sevgili aziz yüce çok
milletvekilleri milletvekili milletvekillerimiz milletvekili̇ arkadaşlarım arkadaşlarımız arkadaşlar üyeleri
meclisin meclisimizin genel kurulun kurulu kurulumuzun heyeti heyetini heyetinizi heyetimizi
teşekkür teşekkürler ederim ediyorum hepinizi sizleri sizi saygıyla saygılarımla sevgiyle selamlıyorum
selamlarım selam sunuyorum ve ile de da bakanım bakan bakanlar hükûmet hükümet üyeleri
ekranları ekranı başında bizleri bizi izleyen izleyenler takip eden aziz milletimizi milletimiz
vatandaşlarımızı vatandaşlarımız türk milletini milletini halkımızı değerli̇ hanımefendi beyefendi efendim
""".split())
SENT_SPLIT = re.compile(rf"(?:(?<=[.!?…])|(?<=[.!?…][\"')]))\s+(?=[\"'(]*[{UP}0-9\[])")
LEAD_SEG = re.compile(r"^\s*([^.;:!?…]*[.;:!?…]+)\s*")


def strip_salutation(text):
    """Drop up to 3 leading segments (ending in . ; : ! ?) made only of greeting words."""
    for _ in range(3):
        m = LEAD_SEG.match(text)
        if not m:
            break
        words = [tr_lower(w) for w in WORD_RE.findall(m.group(1))]
        if words and all(w in GREETING_WORDS for w in words):
            text = text[m.end():]
        else:
            break
    return tr_capitalize_first(text)


def clean_paragraph(p):
    p = COMMENT_RE.sub(" ", p)
    p = PAREN_NOTE_RE.sub(" ", p)
    p = unicodedata.normalize("NFC", p).translate(QUOTES)
    p = HYPHEN_BREAK.sub(r"\1\2", p)
    p = re.sub(r"\s+", " ", p).strip()
    p = re.sub(r"\s+([,.;:!?])", r"\1", p)
    return p


# ---------------------------------------------------------------- 2.3 anonymisation
def trie_regex(words):
    trie = {}
    for w in words:
        node = trie
        for ch in w:
            node = node.setdefault(ch, {})
        node[""] = {}

    def build(node):
        alts = [re.escape(ch) + build(sub) for ch, sub in sorted(node.items()) if ch]
        if not alts:
            return ""
        body = alts[0] if len(alts) == 1 else "(?:" + "|".join(alts) + ")"
        return f"(?:{body})?" if "" in node else body

    return build(trie)


PARTY_FULL_EXTRA = [
    "Adalet ve Kalkınma Partisi", "Adalet Kalkınma Partisi", "Cumhuriyet Halk Partisi", "Milliyetçi Hareket Partisi",
    "Halkların Demokratik Partisi", "Hakların Demokratik Partisi", "Barış ve Demokrasi Partisi",
    "Demokratik Bölgeler Partisi", "Demokratik Toplum Partisi", "Türkiye İşçi Partisi", "Saadet Partisi",
    "Emek Partisi", "Büyük Birlik Partisi", "Memleket Partisi", "Demokrat Parti", "Anavatan Partisi",
    "Demokrasi ve Atılım Partisi", "DEVA Partisi", "Gelecek Partisi", "Zafer Partisi", "Doğru Yol Partisi",
    "Elektronik Demokrasi Partisi", "Refah Partisi", "Yeniden Refah Partisi", "Fazilet Partisi", "Adalet Partisi",
    "Demokratik Sol Parti", "Sosyaldemokrat Halkçı Parti", "Halk Partisi", "Vatan Partisi", "Yeşil Sol Parti",
    "Bağımsız Türkiye Partisi", "Milli Selamet Partisi", "Millî Selamet Partisi", "Milli Nizam Partisi",
    "Halkın Demokrasi Partisi", "Demokratik Halk Partisi", "Cumhuriyetçi Köylü Millet Partisi",
    "AK Parti", "Ak Parti", "İYİ Parti", "İyi Parti", "HAS Parti", "Sosyal Demokrat Halkçı Parti",
    "Ezilenlerin Sosyalist Partisi", "Halkların Demokrasi Partisi", "Millet Partisi",
    # short and historical forms that still name a party
    "Adalet ve Kalkınma", "Milliyetçi Hareket", "Cumhuriyet Halk Fırkası",
    "Cumhuriyet Halk Patisi",  # transcript typo seen in the v2 leak scan
]
PARTY_ABBREV = ["AKP", "CHP", "MHP", "HDP", "BDP", "DBP", "DTP", "TİP", "EMEP", "BBP", "ANAP", "DSP", "SHP", "DYP",
                "DEVA", "ÖDP", "HADEP", "DEHAP", "YSP", "BTP"]
ALLIANCE_RE = re.compile(r"(?<!\w)(?:Cumhur|CUMHUR|Millet|MİLLET)\s+(?:İttifak|İTTİFAK)(\w*)(?:'(\w+))?")
PROVINCES = set("""Adana Adıyaman Afyonkarahisar Ağrı Amasya Ankara Antalya Artvin Aydın Balıkesir Bilecik Bingöl Bitlis
Bolu Burdur Bursa Çanakkale Çankırı Çorum Denizli Diyarbakır Edirne Elazığ Erzincan Erzurum Eskişehir Gaziantep Giresun
Gümüşhane Hakkâri Hakkari Hatay Isparta Mersin İstanbul İzmir Kars Kastamonu Kayseri Kırklareli Kırşehir Kocaeli Konya
Kütahya Malatya Manisa Kahramanmaraş Mardin Muğla Muş Nevşehir Niğde Ordu Rize Sakarya Samsun Siirt Sinop Sivas
Tekirdağ Tokat Trabzon Tunceli Şanlıurfa Uşak Van Yozgat Zonguldak Aksaray Bayburt Karaman Kırıkkale Batman Şırnak
Bartın Ardahan Iğdır Yalova Karabük Kilis Osmaniye Düzce""".split())
# Capitalised common words that are also surnames: nationalities, religions, institutions. Kept like place names.
KEEP_WORDS = set("""Türk Türkmen Kürt Arap Ermeni Rum Laz Çerkez Alevi Sünni Osmanlı Anadolu Avrupa Allah Tanrı
Cumhuriyet Meclis Millet Devlet Hükûmet Atatürk Kemal Mustafa""".split())
# Surnames that are also titles after "Sayın" ("Sayın Başkan" is the chair, not an MP named Başkan).
TITLE_WORDS = {"Başkan", "Bakan", "Vekil", "Hatip", "Üye", "Sözcü"}
KISI_RUN = re.compile(r"\[KİŞİ\](?:\s+\[KİŞİ\]){2,}")


class Anonymiser:
    def __init__(self, party_names, speakers, lower_counts, ordinary_min=20):
        # Full names: multi-word only. Single-word metadata codes (Zafer, Saadet, Memleket, DEVA) are ordinary
        # words too, so abbreviations come only from the curated PARTY_ABBREV list.
        stems = set()
        for name in set(PARTY_FULL_EXTRA) | set(party_names):
            name = re.sub(r"\s+", " ", name.strip())
            if " " not in name:
                continue
            base = re.sub(r"(?:si|sı)$", "", name) if re.search(r"Parti(?:si)?$", name) else name
            stems.update({base, tr_upper(base)})
            if base.endswith("Parti"):  # "Cumhuriyet Halk partili"
                stems.add(base[:-5] + "parti")
        self.party_full = re.compile(rf"(?<!\w)(?:{trie_regex(sorted(stems))})(\w*)(?:'(\w+))?")
        abbrevs = sorted(PARTY_ABBREV)
        self.party_abbr = re.compile(rf"(?<!\w)(?:{trie_regex(abbrevs)})(?!\w)(?:'(\w+))?")

        full, sayin_sur, bare, given_names = set(), set(), set(), set()
        self.skipped_surnames = Counter()
        for sname in speakers:
            sur, _, given = sname.partition(",")
            sur, given = sur.strip(), given.strip()
            if not sur or not given:
                continue
            g = given.split()
            given_names.update(x for x in g if len(x) > 2 and x not in PROVINCES)
            last = sur.split()[-1]
            full.add(f"{given} {sur}")
            for gi in g:
                full.add(f"{gi} {sur}")
                full.add(f"{gi} {last}")
            full.add(f"{given} {last}")
            sayin_sur.update({sur, last} - TITLE_WORDS)
            if " " in sur:
                bare.add(sur)
            for cand in {last}:
                lc = lower_counts.get(tr_lower(cand), 0)
                if len(cand) <= 2 or cand in PROVINCES or cand in KEEP_WORDS or lc >= ordinary_min:
                    self.skipped_surnames[cand] = lc
                else:
                    bare.add(cand)
        self.person_full = re.compile(rf"(?<!\w)(?:Sayın\s+)?(?:{trie_regex(sorted(full))})(?!\w)(?:'(\w+))?")
        self.person_sayin = re.compile(rf"(?<!\w)Sayın\s+(?:{trie_regex(sorted(sayin_sur))})(?!\w)(?:'(\w+))?")
        self.person_bare = re.compile(rf"(?<!\w)(?:{trie_regex(sorted(bare))})(?!\w)(?:'(\w+))?")
        self.bare_surnames = bare
        # Ordinary-word surnames (Soylu, Akar, Özel) are still names when they take an apostrophe suffix
        # ("Soylu'nun"): Turkish writes suffixes on ordinary words without one. Places stay.
        proper = sorted(s for s in self.skipped_surnames
                        if len(s) > 2 and s not in PROVINCES and s not in KEEP_WORDS and s not in TITLE_WORDS)
        self.person_apos = re.compile(rf"(?<!\w)(?:{trie_regex(proper)})'(\w+)")
        # ...and when followed by an honorific ("Yıldırım Bey'in"): the honorific is kept.
        self.person_honorific = re.compile(
            rf"(?<!\w)(?:{trie_regex(proper)})(?=\s+(?:Bey|Hanım|Beyefendi|Hanımefendi|Paşa)(?!\w)|\s+(?:Bey|Hanım)')")
        # Speakers' given names before an honorific ("Zeyid Bey", "Ayşe Hanım'ın") name a person: the name goes,
        # the honorific stays (found in the v2 rebuttal labelling).
        self.person_given = re.compile(
            rf"(?<!\w)(?:{trie_regex(sorted(given_names))})"
            rf"(?=\s+(?:Bey|Hanım|Beyefendi|Hanımefendi)(?!\w)|\s+(?:Bey|Hanım)')")

    @staticmethod
    def _tag(tag, suffix):
        return f"{tag}'{suffix}" if suffix else tag

    def _party_full(self, m):
        direct, apos = m.group(1) or "", m.group(2) or ""
        if tr_lower(direct).startswith(("si", "sı")):
            direct = direct[2:]
        return self._tag("[PARTİ]", direct + apos)

    def _alliance(self, m):
        direct, apos = m.group(1) or "", m.group(2) or ""
        if tr_lower(direct)[:1] in ("ı", "i"):
            direct = direct[1:]
        return self._tag("[İTTİFAK]", direct + apos)

    def __call__(self, text):
        counts = Counter()

        def sub(rx, fn, key, t):
            t, n = rx.subn(fn, t)
            counts[key] += n
            return t

        text = sub(ALLIANCE_RE, self._alliance, "alliance", text)
        text = sub(self.party_full, self._party_full, "party_full", text)
        text = sub(self.party_abbr, lambda m: self._tag("[PARTİ]", m.group(1)), "party_abbrev", text)
        text = sub(self.person_full, lambda m: self._tag("[KİŞİ]", m.group(1)), "person_full", text)
        text = sub(self.person_sayin, lambda m: self._tag("[KİŞİ]", m.group(1)), "person_sayin", text)
        text = sub(self.person_bare, lambda m: self._tag("[KİŞİ]", m.group(1)), "person_bare", text)
        text = sub(self.person_apos, lambda m: self._tag("[KİŞİ]", m.group(1)), "person_apostrophe", text)
        text = sub(self.person_honorific, "[KİŞİ]", "person_honorific", text)
        text = sub(self.person_given, "[KİŞİ]", "person_given_honorific", text)
        text = sub(KISI_RUN, "[KİŞİ]", "collapsed_name_lists", text)
        return text, counts


# ---------------------------------------------------------------- 2.1 loading
def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def load_file(txt):
    """Return (regular speeches with >= MIN_WORDS raw words, party names, speaker names, lowercase word counts,
    count of all speeches, count of regular speeches)."""
    meta_en = {r["ID"]: r for r in read_tsv(str(txt.with_suffix("")) + "-meta-en.tsv")}
    meta_tr = read_tsv(str(txt.with_suffix("")) + "-meta.tsv")
    parties = set()
    for r in list(meta_en.values()) + meta_tr:
        for col in ("Speaker_party", "Speaker_party_name"):
            parties.update(x.strip() for x in r[col].split(";"))
    speakers = {r["Speaker_name"] for r in meta_tr if r["Speaker_name"] != "-"}
    lower_counts = Counter()
    speeches = {}
    with open(txt, encoding="utf-8") as f:
        idx = 0
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            pid, _, text = line.partition("\t")
            m = ID_RE.match(pid)
            meta = meta_en[pid]
            text_nc = COMMENT_RE.sub(" ", text)
            lower_counts.update(w for w in WORD_RE.findall(text_nc) if w[:1].islower())
            key = (m["sit"], m["spe"])
            sp = speeches.get(key)
            if sp is None:
                sp = speeches[key] = {
                    "text_id": meta["Text_ID"], "sit": m["sit"], "spe": m["spe"], "pos": idx,
                    "date": meta["Date"], "role": meta["Speaker_role"], "status": meta["Party_status"],
                    "speaker": meta["Speaker_name"], "paras": [], "topic_w": Counter()}
            sp["paras"].append(text)
            if meta["Topic"] not in IGNORED_TOPICS:
                sp["topic_w"][meta["Topic"]] += len(text_nc.split())
            idx += 1
    out = []
    for sp in speeches.values():
        if sp["role"] != "Regular":
            continue
        if sum(n_words(COMMENT_RE.sub(" ", p)) for p in sp["paras"]) < MIN_WORDS:
            continue
        sp["topic"] = sp["topic_w"].most_common(1)[0][0] if sp["topic_w"] else "Genel"
        del sp["topic_w"]
        out.append(sp)
    n_regular = sum(sp["role"] == "Regular" for sp in speeches.values())
    return out, parties, speakers, lower_counts, len(speeches), n_regular


# ---------------------------------------------------------------- worker functions
_ANON = None


def _init_worker(anon):
    global _ANON
    _ANON = anon


def clean_speech(sp):
    paras = [clean_paragraph(p) for p in sp["paras"]]
    paras = [p for p in paras if p]
    if paras:
        paras[0] = strip_salutation(paras[0])
        paras = [p for p in paras if p.strip(" .,;:")]
    sp["text"] = "\n\n".join(paras)
    del sp["paras"]
    return sp


def check_filters(sp):
    """Return the name of the first filter that rejects the cleaned speech, or None."""
    words = sp["text"].split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        return "length"
    low = tr_lower(sp["text"])
    for pat in PROCEDURAL:
        if re.search(pat, low):
            return f"procedural:{pat}"
    if sum(bool(NUMBER_TOKEN.match(w)) for w in words) > 0.30 * len(words):
        return "numbers"
    return None


def process_speech(sp):
    sp = clean_speech(sp)
    sp["reject"] = check_filters(sp)
    if sp["reject"] is None:
        sp["text"], sp["anon"] = _ANON(sp["text"])
    return sp


# ---------------------------------------------------------------- 2.4 dedup
def shingles(text, k=5):
    w = [tr_lower(x) for x in WORD_RE.findall(text)]
    return {" ".join(w[i:i + k]) for i in range(max(1, len(w) - k + 1))}


def minhash_worker(text):
    from datasketch import MinHash
    sh = shingles(text)
    m = MinHash(num_perm=128, seed=SEED)
    m.update_batch([s.encode("utf-8") for s in sh])
    return m


def dedup(speeches, log):
    from datasketch import MinHashLSH
    speeches.sort(key=lambda s: (s["date"], s["text_id"], int(s["sit"]), s["pos"]))
    seen, kept = set(), []
    for sp in speeches:
        h = hashlib.sha1(re.sub(r"\s+", " ", tr_lower(sp["text"])).encode()).hexdigest()
        if h not in seen:
            seen.add(h)
            kept.append(sp)
    log["exact_duplicates_removed"] = len(speeches) - len(kept)
    with Pool() as pool:
        hashes = pool.map(minhash_worker, [s["text"] for s in kept], chunksize=200)
    lsh = MinHashLSH(threshold=0.9, num_perm=128)
    out, near = [], 0
    for i, (sp, mh) in enumerate(zip(kept, hashes)):
        dup = False
        for j in lsh.query(mh):
            a, b = shingles(sp["text"]), shingles(kept[j]["text"])
            if len(a & b) / len(a | b) >= 0.9:
                dup = True
                break
        if dup:
            near += 1
            continue
        lsh.insert(i, mh)
        out.append(sp)
    log["near_duplicates_removed"] = near
    return out


# ---------------------------------------------------------------- stage: speeches
def stage_speeches(args):
    files = sorted(p for p in RAW.rglob("*.txt") if p.name != "00README.txt")
    log = {"sittings_files": len(files)}
    with Pool() as pool:
        loaded = pool.map(load_file, files, chunksize=4)
    speeches, parties, speakers, lower_counts = [], set(), set(), Counter()
    n_all = n_regular = 0
    for sp, pa, spk, lc, na, nr in loaded:
        speeches += sp
        parties |= pa
        speakers |= spk
        lower_counts.update(lc)
        n_all += na
        n_regular += nr
    del loaded
    log.update(all_speeches=n_all, regular_speeches=n_regular, regular_ge80_raw_words=len(speeches))
    print(f"speeches: {n_all:,} all, {n_regular:,} regular, {len(speeches):,} regular with >= {MIN_WORDS} raw words")

    anon = Anonymiser(parties, speakers, lower_counts)
    with Pool(initializer=_init_worker, initargs=(anon,)) as pool:
        processed = pool.map(process_speech, speeches, chunksize=100)
    rejects = Counter(sp["reject"] for sp in processed if sp["reject"])
    log["rejected"] = dict(rejects)
    review = defaultdict(list)
    for sp in processed:
        if sp["reject"] and sp["reject"] != "length":
            review[sp["reject"]].append(sp["text"])
    kept = [sp for sp in processed if sp["reject"] is None]
    log["after_filters"] = len(kept)
    anon_counts = Counter()
    for sp in kept:
        anon_counts.update(sp.pop("anon"))
    log["anonymisation_replacements"] = dict(anon_counts)
    print(f"after cleaning + filters: {len(kept):,}; rejects: {dict(rejects)}")

    kept = dedup(kept, log)
    log["after_dedup"] = len(kept)
    print(f"after dedup: {len(kept):,} (exact -{log['exact_duplicates_removed']}, near -{log['near_duplicates_removed']})")

    # residual party-like phrases after anonymisation, for the data card
    resid = Counter()
    rx = re.compile(rf"(?<!\w)((?:[{UP}]\w*\s+){{1,3}})(?:Partisi|Parti|PARTİSİ|PARTİ)(?!\w)")
    for sp in kept:
        for m in rx.finditer(sp["text"]):
            resid[m.group(0)] += 1
    log["residual_party_phrases"] = resid.most_common(25)
    log["skipped_surnames"] = sorted(anon.skipped_surnames.items(), key=lambda x: -x[1])
    log["bare_surnames_replaced"] = len(anon.bare_surnames)
    log["parties_from_metadata"] = sorted(p for p in parties if p and p != "-")

    CACHE.mkdir(parents=True, exist_ok=True)
    with open(CACHE / "speeches.pkl", "wb") as f:
        pickle.dump({"speeches": kept, "log": log, "speakers": sorted(speakers),
                     "parties": sorted(parties)}, f)
    with open(CACHE / "rejected_review.pkl", "wb") as f:
        pickle.dump(dict(review), f)
    (CACHE / "speeches_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- 2.5 examples
def sentences(text):
    """Split into sentences, remembering paragraph breaks: list of (sentence, starts_paragraph)."""
    out = []
    for para in text.split("\n\n"):
        for i, s in enumerate(SENT_SPLIT.split(para)):
            if s.strip():
                out.append((s.strip(), i == 0))
    return out


def join_sents(sents):
    text = ""
    for s, new_para in sents:
        text += ("\n\n" if new_para else " ") + s if text else s
    return text


def trim_words(text, limit=TRIM_WORDS):
    if n_words(text) <= limit:
        return text
    sents, out, total = sentences(text), [], 0
    for s, p in sents:
        n = n_words(s)
        if total + n > limit:
            break
        out.append((s, p))
        total += n
    if not out:  # first sentence alone is too long: hard cut at a word boundary
        return " ".join(text.split()[:limit])
    return join_sents(out)


def rebuttal_messages(topic_tr, a_text, b_text):
    user = (f"Konu: {topic_tr}\n\nRakibin konuşması:\n{trim_words(a_text)}\n\n"
            "Görev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt ver.")
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user},
            {"role": "assistant", "content": trim_words(b_text)}]


def position_messages(topic_tr, text):
    sents = sentences(text)
    if len(sents) < 3:
        return None
    intro = join_sents(sents[:2])
    rest = join_sents([(s, p if i else False) for i, (s, p) in enumerate(sents[2:])])
    if n_words(rest) < MIN_CONTINUATION_WORDS:
        return None
    user = (f"Konu: {topic_tr}\n\nKonuşmanın girişi:\n{intro}\n\n"
            "Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.")
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user},
            {"role": "assistant", "content": trim_words(rest)}]


def split_of(date):
    if date >= TEST_START:
        return "test"
    if VAL_START <= date <= VAL_END:
        return "val"
    if date <= TRAIN_END:
        return "train"
    return None


def content_words(sp):
    """Lower-cased words of 6+ letters (a cheap stand-in for content words), cached on the speech."""
    if "_cw" not in sp:
        sp["_cw"] = {w for w in (tr_lower(x) for x in WORD_RE.findall(sp["text"])) if len(w) >= 6 and w.isalpha()}
    return sp["_cw"]


def content_overlap(a, b):
    x, y = content_words(a), content_words(b)
    return len(x & y) / len(x | y) if x or y else 0.0


def build_candidates(speeches, topics_tr):
    by_sitting = defaultdict(list)
    for i, sp in enumerate(speeches):
        sp["uid"] = f"{sp['text_id']}|{sp['sit']}|{sp['spe']}"
        by_sitting[(sp["text_id"], sp["sit"])].append(sp)
    cands, n_pairs = [], 0
    pair_stats = Counter()
    pairs, mismatched, same_overlaps = [], [], []
    if PAIRING == "v2":
        # Real rebuttals only: A is the kept speech directly before B (other side, other speaker) and B's first
        # CUE_WORDS words address the previous speaker or what they said. No topic rule: the cue links B to A.
        for group in by_sitting.values():
            group.sort(key=lambda s: s["pos"])
            for a, b in zip(group, group[1:]):
                if {a["status"], b["status"]} != {"Coalition", "Opposition"} or a["speaker"] == b["speaker"]:
                    continue
                n_pairs += 1
                head = tr_lower(" ".join(b["text"].split()[:CUE_WORDS]))
                if STRONG_CUE.search(head):
                    pair_stats["strong_cue"] += 1
                elif BIRAZ_CUE.search(head):
                    pair_stats["biraz_cue_only"] += 1
                else:
                    continue
                pairs.append((a, b))
        pair_stats["kept"] = len(pairs)
    else:
        for group in by_sitting.values():
            group.sort(key=lambda s: s["pos"])
            for i, a in enumerate(group):
                for b in group[i + 1:i + 1 + PAIR_WINDOW]:
                    if {a["status"], b["status"]} != {"Coalition", "Opposition"} or a["speaker"] == b["speaker"]:
                        continue
                    n_pairs += 1
                    both = a["topic"] != "Genel" and b["topic"] != "Genel"
                    pair_stats["both_topics_known"] += both
                    pair_stats["same_topic"] += both and a["topic"] == b["topic"]
                    pair_stats["gundem_disi"] += any("gündem dışı" in tr_lower(s["text"][:400]) for s in (a, b))
                    if both and a["topic"] != b["topic"]:  # agreed rule: known topics must match ...
                        mismatched.append((a, b))
                        continue
                    if both:
                        same_overlaps.append(content_overlap(a, b))
                    pairs.append((a, b))
        # ... unless the words overlap at least as much as in a typical same-topic pair (agreed fallback).
        threshold = sorted(same_overlaps)[len(same_overlaps) // 2]
        rescued = [(a, b) for a, b in mismatched if content_overlap(a, b) >= threshold]
        pair_stats.update(overlap_threshold=round(threshold, 4), dropped_topic_mismatch=len(mismatched) - len(rescued),
                          rescued_by_overlap=len(rescued), same_topic_or_genel=len(pairs))
        pairs += rescued
        pair_stats["kept"] = len(pairs)
    for a, b in pairs:
        topic = a["topic"] if a["topic"] != "Genel" else b["topic"]
        cands.append({"task": "rebuttal", "topic": topic, "date": b["date"], "split": split_of(b["date"]),
                      "source": a["uid"], "target": b["uid"],
                      "messages": rebuttal_messages(topics_tr[topic], a["text"], b["text"])})
    n_pos = 0
    for sp in speeches:
        msgs = position_messages(topics_tr[sp["topic"]], sp["text"])
        if msgs:
            n_pos += 1
            cands.append({"task": "position", "topic": sp["topic"], "date": sp["date"], "split": split_of(sp["date"]),
                          "source": sp["uid"], "target": sp["uid"], "messages": msgs})
    return cands, n_pairs, n_pos, dict(pair_stats)


def add_token_lengths(cands):
    from transformers import AutoTokenizer
    for key, repo in TOKENIZERS.items():
        tok = AutoTokenizer.from_pretrained(repo)
        kwargs = {"enable_thinking": False} if "qwen" in key else {}
        texts = [tok.apply_chat_template(c["messages"], tokenize=False, **kwargs) for c in cands]
        lens = []
        for i in range(0, len(texts), 2000):
            enc = tok(texts[i:i + 2000], add_special_tokens=False)["input_ids"]
            lens += [len(x) for x in enc]
        for c, n in zip(cands, lens):
            c.setdefault("n_tokens", {})[key] = n
        print(f"tokenised with {key}: median {sorted(lens)[len(lens) // 2]}, max {max(lens)}")


def sample(cands, n_target, rng):
    """Greedy sample keeping the task ratio, topic caps and each target speech at most once."""
    by_task = {t: [c for c in cands if c["task"] == t] for t in ("rebuttal", "position")}
    for lst in by_task.values():
        rng.shuffle(lst)
    n = n_target
    while True:
        quota = {"rebuttal": round(n * TASK_A_SHARE)}
        quota["position"] = n - quota["rebuttal"]
        chosen, used, filled = [], set(), {}
        for task in ("rebuttal", "position"):
            cap = {t: int((GENEL_CAP if t == "Genel" else TOPIC_CAP) * quota[task]) for t in
                   {c["topic"] for c in by_task[task]}}
            per_topic, got = Counter(), 0
            for c in by_task[task]:
                if got >= quota[task]:
                    break
                if c["target"] in used or per_topic[c["topic"]] >= cap[c["topic"]]:
                    continue
                chosen.append(c)
                used.add(c["target"])
                per_topic[c["topic"]] += 1
                got += 1
            filled[task] = got
        short = [t for t in quota if filled[t] < quota[t]]
        if not short:
            return chosen, n
        n = min(int(filled["rebuttal"] / TASK_A_SHARE), int(filled["position"] / (1 - TASK_A_SHARE)), n - 1)


def stage_examples(args):
    with open(CACHE / "speeches.pkl", "rb") as f:
        data = pickle.load(f)
    speeches, log = data["speeches"], data["log"]
    labels = json.loads((REPORTS / "01_topic_labels_from_meta.json").read_text(encoding="utf-8"))
    topics_tr = {en: tr for en, tr in labels.items() if en not in IGNORED_TOPICS}
    topics_tr["Social Welfare"] = "Sosyal Refah"  # only casing differs from the other labels in meta.tsv
    topics_tr["Genel"] = "Genel"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "topics_tr.json").write_text(json.dumps(topics_tr, ensure_ascii=False, indent=2), encoding="utf-8")

    cands, n_pairs, n_pos, pair_stats = build_candidates(speeches, topics_tr)
    log.update(rebuttal_pairs_found=n_pairs, position_candidates=n_pos, pair_stats=pair_stats)
    print(f"pair stats: {pair_stats}")
    print(f"candidates: {n_pairs:,} rebuttal pairs, {n_pos:,} position speeches")
    cands = [c for c in cands if c["split"]]
    add_token_lengths(cands)
    over = [c for c in cands if max(c["n_tokens"].values()) > MAX_TOKENS]
    log["dropped_over_2048_tokens"] = {t: sum(c["task"] == t for c in over) for t in ("rebuttal", "position")}
    log["over_2048_by_tokenizer"] = {k: sum(c["n_tokens"][k] > MAX_TOKENS for c in cands) for k in TOKENIZERS}
    cands = [c for c in cands if max(c["n_tokens"].values()) <= MAX_TOKENS]
    pools = {s: [c for c in cands if c["split"] == s] for s in ("train", "val", "test")}
    log["pools"] = {s: dict(Counter(c["task"] for c in p)) for s, p in pools.items()}

    rng = random.Random(SEED)
    final = {}
    for split, n in (("train", TRAIN_CAP), ("val", VAL_N), ("test", TEST_N)):
        final[split], got = sample(pools[split], n, rng)
        rng.shuffle(final[split])
        print(f"{split}: {got:,} examples")
    for split, rows in final.items():
        with open(OUT / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for i, c in enumerate(rows):
                rec = {"id": f"{split}-{i:05d}", "task": c["task"], "topic": c["topic"], "date": c["date"],
                       "source": c["source"], "target": c["target"], "n_tokens": c["n_tokens"],
                       "messages": c["messages"]}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with open(CACHE / "examples_log.json", "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=1)
    write_data_card(log, final, topics_tr)


# ---------------------------------------------------------------- 2.8 data card
def pct(vals, ps=(50, 90, 95, 99, 100)):
    s = sorted(vals)
    return [s[min(len(s) - 1, int(round(p / 100 * (len(s) - 1))))] for p in ps]


def short(text, n=60):
    w = text.split()
    return (" ".join(w[:n]) + (" …" if len(w) > n else "")).replace("\n", " ").replace("|", "/")


def pair_summary(ps):
    if PAIRING == "v2":
        return (f"Pairing v2: {ps.get('strong_cue', 0) + ps.get('biraz_cue_only', 0):,} of the consecutive "
                f"other-side pairs have a rebuttal cue in B's first {CUE_WORDS} words ({ps.get('strong_cue', 0):,} "
                f"strong, {ps.get('biraz_cue_only', 0):,} only `biraz önce/evvel`); pairs kept: {ps['kept']:,}.")
    return (f"Pair relatedness (all pairs): {ps['both_topics_known']:,} have a known topic on both "
            f"sides, of which {ps['same_topic']:,} share the topic; "
            f"{ps['gundem_disi']:,} pairs involve an off-agenda (`gündem dışı`) speech. "
            f"Pairs with the same topic or a `Genel` side: {ps['same_topic_or_genel']:,}. "
            f"Pairs with different known topics rescued by word overlap (content-word Jaccard ≥ "
            f"{ps['overlap_threshold']}, the median of same-topic pairs): "
            f"{ps['rescued_by_overlap']:,}; dropped: {ps['dropped_topic_mismatch']:,}. Pairs kept: {ps['kept']:,}.")


PAIRING_V1_NOTE = (
    "- **Rebuttal relatedness (agreed after review)**: when both A and B have a known topic, it must be the "
    "same; pairs with a `Genel` side are kept. Before this rule only 33% of such pairs shared a topic. "
    "Fallback (agreed): same-topic pairs alone gave too few training rebuttals for the 70% share, so a pair "
    "with different topics is kept when its content-word overlap (Jaccard of lower-cased 6+ letter words) "
    "is at least the median overlap of same-topic pairs.")
PAIRING_V2_NOTE = (
    "- **Rebuttal pairs v2 (agreed after the v1 evaluation)**: replaces plan step 2.5's 'B within the next 3 kept "
    "speeches'. A is the kept speech directly before B (other side, other speaker), and B's first 150 words "
    "address the previous speaker or what they said (`sayın hatip`, `konuşmacı`, `dediniz`, `iddia etti`, "
    "`sataş`, `69'a göre`, `cevap vermek istiyorum`, ... or `biraz önce`). On 100 labelled training-year pairs "
    "(`reports/rebuttal_labels.md`), this rule gave 82% real replies to A (14/17) and no non-replies; "
    "`biraz önce` alone ~73%. No topic rule: the cue links B to A. The v1 pairs answered the opponent in only "
    "about 22% of cases (calibration in `reports/eval_report_rep1.1.md`).\n"
    "- **Given name + honorific (v2)**: a speaker's given name directly before `Bey/Hanım` (`Zeyid Bey`) is "
    "replaced by `[KİŞİ]`; found while labelling.")


def write_data_card(log, final, topics_tr):
    L = ["# Data card: Kürsü fine-tune dataset\n",
         "**Source:** ParlaMint-TR 5.0, Turkish parliamentary corpus (http://hdl.handle.net/11356/2004), "
         "licence **CC BY 4.0**. Derived data: cleaned, anonymised and re-structured as chat examples.\n",
         "## Counts after each filter (speech level)\n", "| Stage | Speeches |", "|---|---|"]
    rej = log["rejected"]
    proc = sum(v for k, v in rej.items() if k.startswith("procedural"))
    rows = [("All reconstructed speeches", log["all_speeches"]),
            ("Speaker_role = Regular", log["regular_speeches"]),
            (f"≥ {MIN_WORDS} raw words (pre-filter)", log["regular_ge80_raw_words"]),
            (f"{MIN_WORDS}–{MAX_WORDS} words after cleaning", log["regular_ge80_raw_words"] - rej.get("length", 0)),
            ("Not procedural", log["regular_ge80_raw_words"] - rej.get("length", 0) - proc),
            ("≤ 30% number tokens", log["after_filters"]),
            (f"Exact dedup (−{log['exact_duplicates_removed']})", log["after_filters"] - log["exact_duplicates_removed"]),
            (f"Near dedup, Jaccard ≥ 0.9 (−{log['near_duplicates_removed']})", log["after_dedup"])]
    L += [f"| {a} | {b:,} |" for a, b in rows]
    L += ["", "Procedural matches (first matching pattern):", ""]
    L += [f"- `{k.split(':', 1)[1]}`: {v:,}" for k, v in sorted(rej.items(), key=lambda x: -x[1]) if k.startswith("procedural")]
    L += ["", "## Anonymisation\n", f"Replacements in kept speeches: {log['anonymisation_replacements']}\n",
          f"Bare surnames replaced (rare as ordinary words): {log['bare_surnames_replaced']:,}. "
          f"Skipped surnames (ordinary word, province, nationality/institution word or ≤ 2 letters), "
          f"with lowercase corpus count: " +
          ", ".join(f"{s} ({c})" for s, c in log["skipped_surnames"]) + "\n",
          "Most frequent remaining `… Parti(si)` phrases (should be generic, not real parties): " +
          ", ".join(f"`{p}` ({c})" for p, c in log["residual_party_phrases"]) + "\n",
          "## Examples\n",
          f"Rebuttal pairs found: {log['rebuttal_pairs_found']:,}; position-speech candidates: "
          f"{log['position_candidates']:,}.\n",
          pair_summary(log["pair_stats"]) + "\n",
          f"Dropped for > {MAX_TOKENS} tokens with any candidate tokenizer: {log['dropped_over_2048_tokens']} "
          f"(per tokenizer: {log['over_2048_by_tokenizer']}).\n",
          f"Pools after the token filter: {log['pools']}\n",
          "| Split | Examples | Rebuttal | Position | Date range |", "|---|---|---|---|---|"]
    for s, rows_ in final.items():
        tc = Counter(c["task"] for c in rows_)
        dates = sorted(c["date"] for c in rows_)
        L.append(f"| {s} | {len(rows_):,} | {tc['rebuttal']:,} | {tc['position']:,} | {dates[0]} – {dates[-1]} |")
    L += ["", "## Topic distribution (train)\n", "| Topic | Turkish | Examples | Share |", "|---|---|---|---|"]
    tr = final["train"]
    for t, n in Counter(c["topic"] for c in tr).most_common():
        L.append(f"| {t} | {topics_tr[t]} | {n:,} | {n / len(tr):.1%} |")
    L += ["", "## Token length percentiles (train, full chat format)\n",
          "| Tokenizer | p50 | p90 | p95 | p99 | max |", "|---|---|---|---|---|---|"]
    for k in TOKENIZERS:
        L.append(f"| {k} | " + " | ".join(str(v) for v in pct([c["n_tokens"][k] for c in tr])) + " |")
    rng = random.Random(SEED)
    for task in ("rebuttal", "position"):
        L += ["", f"## Samples: {task} (shortened)\n"]
        for c in rng.sample([c for c in tr if c["task"] == task], 3):
            L += [f"- **Topic:** {c['messages'][1]['content'].split(chr(10))[0]}",
                  f"  - **User:** {short(c['messages'][1]['content'].split(chr(10), 2)[2])}",
                  f"  - **Assistant:** {short(c['messages'][2]['content'])}"]
    L += ["", "## Decisions and deviations from the plan\n",
          "- **Speech key** is (`Text_ID`, `sit`, `spe`), and rebuttal pairs are built within one sitting (`sit`). "
          "Files hold 1–11 sittings each, so pairing across a whole file would mix sittings.",
          "- **Word count** is measured after cleaning (2.2), so cleaning runs before the 80–1,500 filter.",
          "- **Procedural list not extended.** Candidate patterns (`sataşma`, `söz istiyorum`, `usul tartışması`, "
          "`grup önerisinin`, `tutanaklara geç`) were reviewed on samples. They match argued speeches, and replies "
          "to personal attacks (`sataşma`) are good rebuttal material. The fixed list also drops some argued speeches "
          "that only mention a vote (e.g. `yoklama`); this costs about 1.6% of speeches.",
          "- **Opening salutation**: up to 3 leading segments made only of greeting words are removed, and the next "
          "letter is upper-cased (unless the text starts with a digit).",
          "- **Alliances** (`Cumhur İttifakı`, `Millet İttifakı`) become `[İTTİFAK]`, because they name real party "
          "blocs. The plan does not mention them.",
          "- **Titles**: `Başkan`, `Bakan` and similar are MP surnames, but `Sayın Başkan` is the chair. Title words "
          "are excluded from the `Sayın + surname` rule.",
          "- **Ordinary-word threshold**: a surname is ordinary if its lowercase form occurs ≥ 20 times in the corpus "
          "(50M words). With 3, real leaders such as Bahçeli (11) and Babacan (14) stayed in the text.",
          "- **Apostrophe rule (beyond the plan)**: an ordinary-word surname followed by an apostrophe suffix "
          "(`Soylu'nun`, `Akar'ın`) is replaced. Turkish writes suffixes on ordinary words without an apostrophe, "
          "so this form is always a name. The same surnames are also replaced before an honorific "
          "(`Yıldırım Bey`, `Soylu Hanım`). Provinces and nationality words are excluded.",
          "- **Known limit**: an ordinary-word surname used bare with no suffix or honorific (e.g. `Soylu diyor`) "
          "stays, as the plan requires. Step 5 should count these in its leak check.",
          "- **Name lists**: runs of 3+ `[KİŞİ]` (read-out signatory lists) are collapsed to one.",
          "- **One target per speech**: each speech is the assistant answer in at most one example per split.",
          PAIRING_V2_NOTE if PAIRING == "v2" else PAIRING_V1_NOTE,
          *([f"- **Topic cap {TOPIC_CAP:.0%} (agreed for v2)**: Plan step 2.7 caps each CAP topic at 15%. Real "
             "rebuttals cluster in Civil Rights and Law and Crime, so 15% dropped ~950 of 4,654 real training "
             "rebuttals; we chose to relax the cap to keep them."] if TOPIC_CAP != 0.15 else []),
          "- **Rebuttal topic**: the topic of speech A, or of B when A is `Genel`.",
          "- **Token filter**: an example is kept only if it fits 2,048 tokens with every candidate tokenizer "
          f"({', '.join(TOKENIZERS.values())}), so the data stays valid whichever model wins Step 3.",
          "- **Topic labels** come from the corpus's own Turkish metadata (`-meta.tsv`); only `Sosyal refah` was "
          "re-cased.",
          "", "## Licence\n", "ParlaMint-TR 5.0 is distributed under CC BY 4.0. Cite: Erjavec, T. et al., "
          "ParlaMint 5.0, CLARIN.SI, http://hdl.handle.net/11356/2004. Changes: cleaning, anonymisation, "
          "deduplication, pairing into chat examples."]
    card = REPORTS / ("data_card.md" if OUT == Path("data/processed") else f"data_card_{OUT.name}.md")
    card.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {card}")


# ---------------------------------------------------------------- review helper
def review_samples(n):
    """Short samples of kept and rejected speeches to tune the procedural list."""
    with open(CACHE / "speeches.pkl", "rb") as f:
        data = pickle.load(f)
    with open(CACHE / "rejected_review.pkl", "rb") as f:
        rejected = pickle.load(f)
    rng = random.Random(1)
    print("== kept: speeches whose first 25 words look procedural-ish")
    cue = re.compile(r"oylama|önerge|okutuyorum|madde|teklif|gündem|tutanak|usul|söz isti|sataşma|kürsüye", re.I)
    kept = data["speeches"]
    hits = [s for s in kept if cue.search(" ".join(s["text"].split()[:25]))]
    print(f"{len(hits):,} of {len(kept):,} kept speeches start with a procedural cue")
    for s in rng.sample(hits, min(n, len(hits))):
        print("  -", short(s["text"], 30), f"[{n_words(s['text'])}w]")
    for k, texts in rejected.items():
        print(f"== rejected by {k}: {len(texts):,}")
        for t in rng.sample(texts, min(3, len(texts))):
            print("  -", short(t, 25))


def main():
    global OUT, CACHE, PAIRING, TOPIC_CAP
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all", choices=["all", "speeches", "examples"])
    ap.add_argument("--review", type=int, default=0, help="print N short samples to tune filters, then exit")
    ap.add_argument("--pairing", default="v1", choices=["v1", "v2"], help="rebuttal pairing rule (see PAIRING)")
    ap.add_argument("--out", default="data/processed", help="output folder (its _cache/ holds the stage caches)")
    ap.add_argument("--topic-cap", type=float, default=TOPIC_CAP, help="max share of one CAP topic per task")
    args = ap.parse_args()
    OUT, PAIRING, TOPIC_CAP = Path(args.out), args.pairing, args.topic_cap
    CACHE = OUT / "_cache"
    if args.review:
        return review_samples(args.review)
    if args.stage in ("all", "speeches"):
        stage_speeches(args)
    if args.stage in ("all", "examples"):
        stage_examples(args)


if __name__ == "__main__":
    main()
