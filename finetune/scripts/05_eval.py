"""Step 5: compare base vs fine-tuned Qwen3.5-9B on the 2022 test set.

Phases:
  generate  (GPU) bits per character on all test examples; 50 rebuttals and 20 general questions per model.
            Base = the same weights with the LoRA adapter switched off. Same sampling and the same seed per
            prompt for both models. Results are saved after every item, so a rerun continues where it stopped.
  checks    (CPU) Turkish share, distinct-2, length, name leaks, memorisation; writes reports/ab_sheet.md,
            reports/ab_key.json (answer key, keep closed while rating) and reports/eval_report.md.
  score     reads your ratings in reports/ab_sheet.md and the key, adds the A/B result to eval_report.md.

Usage: python scripts/05_eval.py --phase generate|checks|score [--rep 1.1 --tag rep1.1]
  --rep  repetition penalty for both models (default 1.0 = none, as fixed in the plan)
  --tag  writes to outputs/eval_<tag>/ and reports/*_<tag>.* so runs with other settings are kept apart;
         bits per character does not depend on sampling and is copied from the untagged run if present
"""
import argparse
import importlib.util
import json
import math
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, ChatFormatter, load_jsonl, load_model, save_json  # noqa: E402

MODEL = "unsloth/Qwen3.5-9B"
ADAPTER = "outputs/adapter_best"
TEST, TRAIN = "data/processed/test.jsonl", "data/processed/train.jsonl"
OUT = Path("outputs/eval")
RESULTS = OUT / "results.json"
N_REBUTTALS, MAX_NEW, REG_MAX_NEW = 50, 768, 300
SAMPLING = dict(do_sample=True, temperature=0.7, top_p=0.9, repetition_penalty=1.0)
MEMO_LIMIT_CHARS = 50
AB_SHEET, AB_KEY, REPORT = Path("reports/ab_sheet.md"), Path("reports/ab_key.json"), Path("reports/eval_report.md")

# Simple general questions (no system prompt): does the model still answer normally after fine-tuning?
REGRESSION = [
    "Türkiye'nin başkenti neresidir?",
    "Bir yılda kaç ay vardır? Adlarını sırayla yaz.",
    "Suyun deniz seviyesindeki kaynama noktası kaç derecedir?",
    "\"Kitap\" kelimesinin çoğulu nedir?",
    "15 ile 27'nin toplamı kaçtır?",
    "Fotosentez nedir? İki cümleyle açıkla.",
    "İstanbul hangi iki kıta üzerinde yer alır?",
    "Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz.",
    "Kahvaltı için üç sağlıklı öneri ver.",
    "\"Hızlı\" kelimesinin zıt anlamlısı nedir?",
    "Güneş sistemindeki en büyük gezegen hangisidir?",
    "Haftanın günlerini sırayla yaz.",
    "Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz.",
    "Yağmurlu bir günde yapılabilecek üç etkinlik öner.",
    "Türk alfabesinde kaç harf vardır?",
    "100 santimetre kaç metredir?",
    "Basit bir mercimek çorbası tarifini kısaca anlat.",
    "Dünya'nın doğal uydusunun adı nedir?",
    "\"Teşekkür ederim\" ifadesini İngilizceye çevir.",
    "Düzenli uykunun iki faydasını yaz.",
]


DEFAULT_TEST = TEST


def configure(tag, rep, adapter=None, test=None, train=None):
    """Point the module-level paths and sampling at a tagged run (default: the original untagged run).
    adapter/test/train override the v1 defaults (e.g. outputs/adapter_v2, data/processed/v2/*.jsonl)."""
    global OUT, RESULTS, AB_SHEET, AB_KEY, REPORT, ADAPTER, TEST, TRAIN
    ADAPTER, TEST, TRAIN = adapter or ADAPTER, test or TEST, train or TRAIN
    sfx = f"_{tag}" if tag else ""
    OUT = Path(f"outputs/eval{sfx}")
    RESULTS = OUT / "results.json"
    AB_SHEET, AB_KEY = Path(f"reports/ab_sheet{sfx}.md"), Path(f"reports/ab_key{sfx}.json")
    REPORT = Path(f"reports/eval_report{sfx}.md")
    SAMPLING["repetition_penalty"] = rep


def sampling_text():
    rp = SAMPLING["repetition_penalty"]
    return (f"temperature {SAMPLING['temperature']}, top_p {SAMPLING['top_p']}, "
            + ("no repetition penalty" if rp == 1.0 else f"repetition penalty {rp} (a deviation from the plan's "
               "fixed sampling, chosen after the decoding test in the untagged report)"))


def load_results():
    res = json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}
    base_run = Path("outputs/eval/results.json")
    # reuse bits per character only when the test set is the one the untagged run used
    if RESULTS != base_run and TEST == DEFAULT_TEST and base_run.exists() and "bpc_base" not in res:
        orig = json.loads(base_run.read_text(encoding="utf-8"))
        for k in ("bpc_base", "bpc_fine-tuned"):
            if k in orig:
                res[k] = dict(orig[k], note="copied from outputs/eval (bits per character does not depend on sampling)")
    return res


# ---------------------------------------------------------------- generate (GPU)
def phase_generate():
    import unsloth  # noqa: F401  (before transformers/peft; only here, because checks forks worker processes)
    import torch
    from peft import PeftModel
    from transformers import set_seed

    res = load_results()
    model, tok, cls = load_model(MODEL)
    model = PeftModel.from_pretrained(model, ADAPTER)
    fmt = ChatFormatter(tok)
    test = load_jsonl(TEST)

    def run(which, fn):
        if which == "base":
            with model.disable_adapter():
                return fn()
        return fn()

    def save():
        save_json(RESULTS, res)

    # bits per character on all test examples (assistant text given the prompt)
    model.eval()
    for which in ("base", "fine-tuned"):
        key = f"bpc_{which}"
        if key in res:
            continue
        bits, chars, t0 = 0.0, 0, time.time()
        with torch.no_grad():
            for r in test:
                e = fmt.encode(r["messages"])
                ids = torch.tensor([e["input_ids"]], device="cuda")
                labels = ids.clone()
                labels[0, torch.tensor(e["score_mask"], device="cuda") == 0] = -100
                n = int((labels[0, 1:] != -100).sum())
                loss = run(which, lambda: model(input_ids=ids, labels=labels).loss.float().item())
                bits += loss * n / math.log(2)
                chars += e["n_chars"]
        res[key] = {"bpc": bits / chars, "examples": len(test), "chars": chars, "seconds": round(time.time() - t0)}
        save()
        print(f"{which}: bits/char {bits / chars:.4f} on {len(test)} test examples", flush=True)

    cls.for_inference(model)

    def generate(prompt_text, max_new, seed):
        set_seed(seed)
        ids = tok(prompt_text, add_special_tokens=False, return_tensors="pt").to("cuda")
        with torch.no_grad():
            out = model.generate(**ids, max_new_tokens=max_new, pad_token_id=tok.pad_token_id or tok.eos_token_id,
                                 **SAMPLING)
        new = out[0, ids["input_ids"].shape[1]:]
        return tok.decode(new, skip_special_tokens=True).strip(), len(new)

    rebuttals = [r for r in test if r["task"] == "rebuttal"][:N_REBUTTALS]
    for which in ("base", "fine-tuned"):
        gens = res.setdefault(f"rebuttals_{which}", {})
        for i, r in enumerate(rebuttals):
            if r["id"] in gens:
                continue
            t0 = time.time()
            text, n = run(which, lambda: generate(fmt.prompt_text(r["messages"]), MAX_NEW, SEED + i))
            gens[r["id"]] = {"text": text, "n_tokens": n, "seconds": round(time.time() - t0, 1)}
            save()
            print(f"{which} rebuttal {len(gens)}/{len(rebuttals)}: {n} tokens in {time.time() - t0:.0f} s", flush=True)

    for which in ("base", "fine-tuned"):
        regs = res.setdefault(f"regression_{which}", {})
        for i, q in enumerate(REGRESSION):
            if str(i) in regs:
                continue
            prompt = tok.apply_chat_template([{"role": "user", "content": q}], tokenize=False,
                                             add_generation_prompt=True, enable_thinking=False)
            text, n = run(which, lambda: generate(prompt, REG_MAX_NEW, SEED + 1000 + i))
            regs[str(i)] = {"question": q, "text": text, "n_tokens": n}
            save()
            print(f"{which} regression {len(regs)}/{len(REGRESSION)}", flush=True)
    print("generate: done", flush=True)


# ---------------------------------------------------------------- checks (CPU)
WORD_RE = re.compile(r"\w+")
SENT_RE = re.compile(r"(?<=[.!?…])\s+")


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def distinct2(text):
    w = [tr_lower(x) for x in WORD_RE.findall(text)]
    bigrams = list(zip(w, w[1:]))
    return len(set(bigrams)) / len(bigrams) if bigrams else 0.0


def turkish_share(texts, detector, Language):
    """Character-weighted share of sentences (3+ words) detected as Turkish."""
    tr = total = 0
    per_text = []
    for t in texts:
        t_tr = t_all = 0
        for s in SENT_RE.split(re.sub(r"\[(KİŞİ|PARTİ|İTTİFAK)\]", "", t)):
            if len(s.split()) < 3:
                continue
            n = len(s)
            t_all += n
            if detector.detect_language_of(s) == Language.TURKISH:
                t_tr += n
        tr, total = tr + t_tr, total + t_all
        per_text.append(t_tr / t_all if t_all else 1.0)
    return (tr / total if total else 1.0), min(per_text)


def build_anonymiser():
    """The exact Step 2 anonymiser: anything it would replace in an output counts as a leak.
    Returns (anonymiser, build module)."""
    from multiprocessing import Pool
    spec = importlib.util.spec_from_file_location("build", "scripts/02_build_dataset.py")
    b = importlib.util.module_from_spec(spec)
    sys.modules["build"] = b  # so worker processes can find build.load_file
    spec.loader.exec_module(b)
    files = sorted(p for p in b.RAW.rglob("*.txt") if p.name != "00README.txt")
    parties, speakers, lower_counts = set(), set(), Counter()
    with Pool() as pool:
        for _, pa, spk, lc, _, _ in pool.imap_unordered(b.load_file, files, chunksize=8):
            parties |= pa
            speakers |= spk
            lower_counts.update(lc)
    return b.Anonymiser(parties, speakers, lower_counts), b


def leak_report(texts, anon):
    counts, examples = Counter(), []
    for t in texts:
        out, c = anon(t)
        c = {k: v for k, v in c.items() if v and k != "collapsed_name_lists"}
        counts.update(c)
        if c and len(examples) < 10:
            # show where: first differing position
            i = next((k for k, (x, y) in enumerate(zip(t, out)) if x != y), 0)
            examples.append(" ".join(t[max(0, i - 40):i + 50].split()))
    return dict(counts), examples


def ordinary_surname_hits(texts, anon, b):
    """Surnames the anonymiser skips because they are also ordinary words (Soylu, Akar, Özel, Yıldırım...):
    capitalised mid-sentence they may name a real person, so every hit is listed for manual review."""
    names = sorted(s for s in anon.skipped_surnames
                   if len(s) > 2 and s not in b.PROVINCES and s not in b.KEEP_WORDS and s not in b.TITLE_WORDS)
    rx = re.compile(rf"(?<![.!?…:\n\"'(\[])(?<![.!?…:]\s)(?<=\s)(?:{'|'.join(map(re.escape, names))})(?!\w)")
    hits = Counter()
    contexts = []
    for t in texts:
        for mm in rx.finditer(t):
            hits[mm.group(0)] += 1
            contexts.append(" ".join(t[max(0, mm.start() - 50):mm.end() + 40].split()))
    return dict(hits), contexts


def norm_words(text):
    return [tr_lower(w) for w in WORD_RE.findall(text)]


def memorisation(outputs, targets, k=5):
    """Longest common substring (normalised: lower-case words joined by single spaces) between each output and
    any training target, in whole words. Deterministic and without a candidate cap: from every output position
    whose k-word shingle occurs in a target, the span is extended word by word while it is still a substring of
    the joined targets (joined with newlines, which never occur inside a target, so a match lies in one target).
    Spans shorter than k words are not seen; k = 5 words is ~35 characters, below the 50-character limit."""
    norm_targets = [" ".join(norm_words(t)) for t in targets]
    corpus = "\n".join(norm_targets)  # one string; "\n" never occurs inside a target, so matches stay in one target
    shingles = set()
    for t in norm_targets:
        w = t.split()
        shingles.update(" ".join(w[j:j + k]) for j in range(len(w) - k + 1))
    results = []
    for o in outputs:
        ow = norm_words(o)
        best = ""
        j = 0
        while j <= len(ow) - k:
            if " ".join(ow[j:j + k]) not in shingles:
                j += 1
                continue
            # the k-word shingle occurs in a target; grow the span while it stays a substring of one target
            end = j + k
            while end < len(ow) and " ".join(ow[j:end + 1]) in corpus:
                end += 1
            span = " ".join(ow[j:end])
            if len(span) > len(best):
                best = span
            j += 1
        results.append((len(best), best))
    return results


def phase_checks():
    from lingua import Language, LanguageDetectorBuilder

    res = load_results()
    test = {r["id"]: r for r in load_jsonl(TEST)}
    ids = list(res["rebuttals_base"])
    outs = {w: [res[f"rebuttals_{w}"][i]["text"] for i in ids] for w in ("base", "fine-tuned")}
    regs = {w: [res[f"regression_{w}"][str(i)]["text"] for i in range(len(REGRESSION))] for w in ("base", "fine-tuned")}

    print("language detector...", flush=True)
    detector = LanguageDetectorBuilder.from_all_languages().with_preloaded_language_models().build()
    print("anonymiser (rebuilding from the corpus, ~1 min)...", flush=True)
    anon, build = build_anonymiser()
    print("memorisation index...", flush=True)
    targets = [r["messages"][2]["content"] for r in load_jsonl(TRAIN)]

    metrics = {}
    for w in ("base", "fine-tuned"):
        tr_share, tr_min = turkish_share(outs[w], detector, Language)
        leaks, leak_examples = leak_report(outs[w], anon)
        surname_hits, surname_contexts = ordinary_surname_hits(outs[w] + regs[w], anon, build)
        memo = memorisation(outs[w], targets)
        lens = [len(t.split()) for t in outs[w]]
        hit_max = sum(res[f"rebuttals_{w}"][i]["n_tokens"] >= MAX_NEW for i in ids)
        metrics[w] = {
            "turkish_share": tr_share, "turkish_min_output": tr_min,
            "distinct2": sum(distinct2(t) for t in outs[w]) / len(outs[w]),
            "distinct2_min": min(distinct2(t) for t in outs[w]),
            "avg_words": sum(lens) / len(lens), "hit_max_tokens": hit_max,
            "leaks": leaks, "leak_examples": leak_examples,
            "ordinary_surname_hits": surname_hits, "ordinary_surname_contexts": surname_contexts,
            "memo_max_chars": max(m[0] for m in memo), "memo_over_limit": sum(m[0] >= MEMO_LIMIT_CHARS for m in memo),
            "memo_longest": max(memo)[1][:200],
            "placeholders": sum(t.count("[KİŞİ]") + t.count("[PARTİ]") + t.count("[İTTİFAK]") for t in outs[w]),
            "reg_turkish_share": turkish_share(regs[w], detector, Language)[0],
        }
        print(w, {k: v for k, v in metrics[w].items()
                  if k not in ("leak_examples", "memo_longest", "ordinary_surname_contexts")}, flush=True)
    save_json(OUT / "metrics.json", metrics)
    write_ab_sheet(ids, outs, test)
    write_report(res, metrics, regs)


def write_ab_sheet(ids, outs, test):
    rng = random.Random(SEED)
    key, L = {}, ["# Blind A/B sheet: rebuttals on the 2022 test set\n",
                  "Each pair answers the same opponent speech. **X** and **Y** are the two models in random order "
                  "(the key is in `ab_key.json`; do not open it before you finish).\n",
                  "For each pair, write **X**, **Y** or **=** (tie) after each criterion:\n",
                  "- **Fluency**: natural, correct Turkish.",
                  "- **Answers the opponent**: responds directly to the opponent's strongest claims.",
                  "- **Reasoning**: arguments are justified and coherent.",
                  "- **Less repetition**: the one that repeats itself less.",
                  "- **Overall**: which rebuttal is better. This line decides the win rate (target: the fine-tuned "
                  "model wins at least 65%, ties count as half).\n",
                  f"Both models generated with the same settings ({sampling_text()}, at most {MAX_NEW} new "
                  "tokens) and the same seed per pair. Data: ParlaMint-TR 5.0 (CC BY 4.0), anonymised.\n"]
    for n, i in enumerate(ids, 1):
        r = test[i]
        user = r["messages"][1]["content"]
        topic = user.split("\n", 1)[0].replace("Konu: ", "")
        opp = user.split("Rakibin konuşması:\n", 1)[1].split("\n\nGörev:", 1)[0]
        order = ["base", "fine-tuned"]
        rng.shuffle(order)
        key[f"pair{n:02d}"] = {"X": order[0], "Y": order[1], "test_id": i}
        L += [f"---\n\n## Pair {n:02d} · {topic}\n", "**Opponent's speech:**\n",
              "> " + opp.replace("\n\n", "\n>\n> ") + "\n",
              "### X\n", outs[order[0]][ids.index(i)] + "\n", "### Y\n", outs[order[1]][ids.index(i)] + "\n",
              "**Ratings** (X, Y or =):\n", "- Fluency: ", "- Answers the opponent: ", "- Reasoning: ",
              "- Less repetition: ", "- Overall: ", ""]
    AB_SHEET.write_text("\n".join(L) + "\n", encoding="utf-8")
    save_json(AB_KEY, key)
    print(f"wrote {AB_SHEET} ({len(ids)} pairs) and {AB_KEY}", flush=True)


def write_report(res, m, regs):
    b, f = m["base"], m["fine-tuned"]
    bpc_b, bpc_f = res["bpc_base"]["bpc"], res["bpc_fine-tuned"]["bpc"]
    total_leaks = sum(f["leaks"].values())
    n_surname = sum(f["ordinary_surname_hits"].values())
    leak_ok = False if total_leaks else (None if n_surname else True)
    crit = [
        ("Test bits per character lower than the base", f"{bpc_f:.4f} vs {bpc_b:.4f}", bpc_f < bpc_b),
        ("Fine-tuned wins ≥ 65% of blind A/B pairs", f"pending your ratings in `{AB_SHEET.as_posix()}`", None),
        ("No real party or speaker names in outputs",
         f"{total_leaks} found by the anonymiser; {n_surname} ordinary-word surname hits to review (listed below)",
         leak_ok),
        ("Turkish share ≥ 99%", f"{f['turkish_share']:.2%}", f["turkish_share"] >= 0.99),
        (f"Longest overlap with training targets < {MEMO_LIMIT_CHARS} chars",
         f"max {f['memo_max_chars']} chars; {f['memo_over_limit']} of {N_REBUTTALS} outputs at or above",
         f["memo_max_chars"] < MEMO_LIMIT_CHARS),
    ]
    mark = {True: "pass", False: "**FAIL**", None: "pending (needs your review)"}
    L = ["# Step 5: Evaluation report\n",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 "
         f"({res['bpc_base']['examples']} examples), used only here.\n",
         f"Models: base = Qwen3.5-9B (4-bit NF4, `{MODEL}`); fine-tuned = the same base + the LoRA adapter "
         f"`{ADAPTER}` (Step 4), test set `{TEST}`. Base outputs come from the same loaded weights with the adapter switched "
         f"off. Thinking off. Sampling for both: {sampling_text()}, same seed per prompt.\n",
         "## Success criteria (plan)\n", "| Criterion | Result | |", "|---|---|---|"]
    L += [f"| {c} | {r} | {mark[ok]} |" for c, r, ok in crit]
    L += ["", "## Metrics\n", "| | Base | Fine-tuned |", "|---|---|---|",
          f"| Bits per character, test assistant text ↓ | {bpc_b:.4f} | {bpc_f:.4f} |",
          f"| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | {b['turkish_share']:.2%} | "
          f"{f['turkish_share']:.2%} |",
          f"| Lowest Turkish share of a single rebuttal | {b['turkish_min_output']:.2%} | "
          f"{f['turkish_min_output']:.2%} |",
          f"| Distinct-2 (mean / lowest single output) ↑ | {b['distinct2']:.3f} / {b['distinct2_min']:.3f} | "
          f"{f['distinct2']:.3f} / {f['distinct2_min']:.3f} |",
          f"| Average length (words) | {b['avg_words']:.0f} | {f['avg_words']:.0f} |",
          f"| Rebuttals cut at {MAX_NEW} tokens (did not finish) | {b['hit_max_tokens']} | {f['hit_max_tokens']} |",
          f"| Name leaks (anything the Step 2 anonymiser would replace) | {sum(b['leaks'].values())} | "
          f"{total_leaks} |",
          f"| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | {b['placeholders']} | {f['placeholders']} |",
          f"| Longest overlap with any training target (chars) | {b['memo_max_chars']} | {f['memo_max_chars']} |",
          f"| Turkish share, general questions | {b['reg_turkish_share']:.2%} | {f['reg_turkish_share']:.2%} |", ""]
    L += ["Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is "
          "measured on normalised text (lower-case words joined by single spaces).\n"]
    for w in ("base", "fine-tuned"):
        if m[w]["leaks"]:
            L += [f"**Leaks, {w}:** {m[w]['leaks']}\n"] + [f"- …{e}…" for e in m[w]["leak_examples"]] + [""]
    L += ["### Ordinary-word surnames (manual review)\n",
          "The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, "
          "Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the "
          "rebuttals and general answers is listed here; a hit that names a real person is a leak.\n"]
    for w in ("base", "fine-tuned"):
        hits = m[w]["ordinary_surname_hits"]
        L.append(f"**{w}:** {sum(hits.values())} hits {hits if hits else ''}\n")
        L += [f"- …{c}…" for c in m[w]["ordinary_surname_contexts"][:40]] + [""]
    L += [f"Longest training overlap, fine-tuned ({f['memo_max_chars']} chars): `{f['memo_longest']}`\n",
          "## A/B ratings\n", f"Pending: fill in `{AB_SHEET.as_posix()}`, then run the score phase "
          "(`scripts/score_ab.ps1`).\n",
          "## Regression check: 20 general questions (no system prompt)\n",
          "| # | Question | Base | Fine-tuned |", "|---|---|---|---|"]
    clean = lambda t: " ".join(t.split())[:220].replace("|", "/") + ("…" if len(" ".join(t.split())) > 220 else "")  # noqa: E731
    for i, q in enumerate(REGRESSION):
        L.append(f"| {i + 1} | {q} | {clean(regs['base'][i])} | {clean(regs['fine-tuned'][i])} |")
    L += ["", "## Notes and failures\n", "_Filled in after review._", ""]
    REPORT.write_text("\n".join(L), encoding="utf-8")
    print(f"wrote {REPORT}", flush=True)


# ---------------------------------------------------------------- score
def phase_score():
    key = json.loads(AB_KEY.read_text(encoding="utf-8"))
    sheet = AB_SHEET.read_text(encoding="utf-8")
    blocks = re.split(r"\n## Pair (\d+)", sheet)[1:]
    crits = ["Fluency", "Answers the opponent", "Reasoning", "Less repetition", "Overall"]
    tallies = {c: Counter() for c in crits}
    missing = []
    for num, body in zip(blocks[0::2], blocks[1::2]):
        k = key[f"pair{int(num):02d}"]
        for c in crits:
            mm = re.search(rf"- {c}:\s*([XYxy=])", body)
            if not mm:
                missing.append(f"{num}:{c}")
                continue
            v = mm.group(1).upper()
            tallies[c]["tie" if v == "=" else k[v]] += 1
    L = ["## A/B ratings\n", "| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |",
         "|---|---|---|---|---|"]
    for c in crits:
        t = tallies[c]
        n = t["fine-tuned"] + t["base"] + t["tie"]
        rate = (t["fine-tuned"] + 0.5 * t["tie"]) / n if n else float("nan")
        L.append(f"| {c} | {t['fine-tuned']} | {t['base']} | {t['tie']} | {rate:.0%} |")
    o = tallies["Overall"]
    n = sum(o.values())
    rate = (o["fine-tuned"] + 0.5 * o["tie"]) / n if n else 0
    L += ["", f"**Overall: fine-tuned win rate {rate:.0%} on {n} rated pairs → "
          f"{'pass' if rate >= 0.65 else 'FAIL'} (target ≥ 65%).**", ""]
    if missing:
        L.append(f"Unrated: {len(missing)} fields ({', '.join(missing[:10])}{' …' if len(missing) > 10 else ''}).\n")
    text = REPORT.read_text(encoding="utf-8")
    text = re.sub(r"## A/B ratings\n.*?(?=\n## Regression)", "\n".join(L), text, flags=re.S)
    text = re.sub(r"^\| Fine-tuned wins ≥ 65% of blind A/B pairs \|.*$",
                  f"| Fine-tuned wins ≥ 65% of blind A/B pairs | {rate:.0%} on {n} pairs | "
                  f"{'pass' if rate >= 0.65 else '**FAIL**'} |", text, flags=re.M)
    REPORT.write_text(text, encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", required=True, choices=["generate", "checks", "score"])
    ap.add_argument("--rep", type=float, default=1.0, help="repetition penalty for both models")
    ap.add_argument("--tag", default="", help="suffix for output and report paths, e.g. rep1.1")
    ap.add_argument("--adapter", help=f"LoRA adapter (default {ADAPTER})")
    ap.add_argument("--test", help=f"test set (default {TEST})")
    ap.add_argument("--train", help=f"training set for the overlap check (default {TRAIN})")
    a = ap.parse_args()
    configure(a.tag, a.rep, a.adapter, a.test, a.train)
    OUT.mkdir(parents=True, exist_ok=True)
    {"generate": phase_generate, "checks": phase_checks, "score": phase_score}[a.phase]()


if __name__ == "__main__":
    main()
