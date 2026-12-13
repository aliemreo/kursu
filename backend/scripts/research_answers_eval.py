"""Step 6 of rag/README.md: evaluate the study room's written answers (ADR 0012).

Runs the same pipeline as POST /research/answer (app.research.answer) on the 60 gold questions
of rag/eval/questions.jsonl and on the questions of rag/eval/refusal_questions.jsonl, which the
corpus cannot answer, with the configured search (RESEARCH_PROVIDER, normally http) and answer
model (RESEARCH_ANSWER_*). Checked automatically, against the targets of rag/README.md:

- citation validity: answers whose every source number exists (target 100%)
- quote accuracy: direct quotes found word for word in a passage their sentence cites (100%)
- sentences with a source (>= 90%)
- both sides cited in answers to contested questions (>= 90%)
- correct refusal of the questions without an answer (all), and answers to the gold questions
- latency of the whole pipeline (retrieval and writing), p50 and p95
Faithfulness (>= 90% on 20 answers) needs people: a rating sheet with the 20 answers and the
passages they cite is written to rag/review/ (ignored by git: it holds corpus text); the ratings
go into rag/eval/faithfulness_ratings.yaml and `--report-only` adds them to the report.

    cd backend
    python scripts/research_answers_eval.py                 # -> rag/reports/06_answer_eval.*
    python scripts/research_answers_eval.py --limit 5       # a quick check first
    python scripts/research_answers_eval.py --report-only   # rebuild the report, add ratings
    python scripts/research_answers_eval.py --name x        # 06_answer_eval_x.*: runs side by side

A free model quota allows few calls: --interval spaces the questions, and a question whose model
call fails is tried again after --backoff seconds, up to --tries times. Every finished question
is saved at once (rag/review/answer_eval_progress.jsonl); when the server says the daily quota is
used up, the run stops, and `--resume` continues with the questions not yet done.
"""

import argparse
import json
import random
import statistics
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config import settings  # noqa: E402
from app.research import ResearchUnavailable, SearchQuery, get_research  # noqa: E402
from app.research import answer as answers  # noqa: E402
from app.research.answer import AnswerUnavailable, comparable, quotes  # noqa: E402
from app.research.schemas import ResearchHit  # noqa: E402

RAG = Path(__file__).resolve().parents[2] / "rag"
OUT_JSON = RAG / "reports" / "06_answer_eval.json"
OUT_MD = RAG / "reports" / "06_answer_eval.md"
SHEET = RAG / "review" / "faithfulness_sheet.md"
PROGRESS = RAG / "review" / "answer_eval_progress.jsonl"  # rows and cited passages, not committed
RATINGS = RAG / "eval" / "faithfulness_ratings.yaml"
TARGETS = {"citation_validity": 1.0, "quote_accuracy": 1.0, "sentences_with_source": 0.9,
           "both_sides_contested": 0.9, "refusal_correct": 1.0, "faithfulness": 0.9}


class CountingWriter:
    """Counts the writer's calls, so the report can say how often a retry was needed."""

    def __init__(self, writer: answers.Writer) -> None:
        self.writer, self.calls = writer, 0
        self.name = writer.name

    def write(self, question, sources, feedback):
        self.calls += 1
        return self.writer.write(question, sources, feedback)


def load_questions(limit: int | None) -> list[dict]:
    gold = [json.loads(line) for line in open(RAG / "eval" / "questions.jsonl", encoding="utf-8")]
    refusal = [json.loads(line) for line in
               open(RAG / "eval" / "refusal_questions.jsonl", encoding="utf-8")]
    if limit:
        gold, refusal = gold[:limit], refusal[: max(1, limit // 3)]
    return gold + refusal


class DailyQuotaUsedUp(Exception):
    pass


def daily_quota(exc: BaseException) -> bool:
    """Whether a failed call was refused for a daily quota (waiting minutes would not help)."""
    cause = exc.__cause__
    body = getattr(cause, "body", None)
    return "PerDay" in json.dumps(body, default=str) if body else False


def run_one(question: dict, writer: CountingWriter, args) -> dict:
    query = SearchQuery(text=question["question"], sides=("government", "opposition"),
                        k=answers.PER_SIDE)
    for attempt in range(1, args.tries + 1):
        calls_before = writer.calls
        started = time.perf_counter()
        try:
            result = answers.answer(question["question"], query, get_research(), writer)
            return {"result": result, "seconds": time.perf_counter() - started,
                    "writer_calls": writer.calls - calls_before, "attempts": attempt}
        except AnswerUnavailable as exc:
            if daily_quota(exc):
                raise DailyQuotaUsedUp() from exc
            print(f"  {question['id']}: model unavailable ({exc}), try {attempt}/{args.tries}",
                  flush=True)
            if attempt < args.tries:
                time.sleep(args.backoff)
    return {"result": None, "seconds": None, "writer_calls": None, "attempts": args.tries}


def row(question: dict, run: dict) -> dict:
    out = {"id": question["id"], "type": question["type"], "question": question["question"],
           "seconds": run["seconds"], "writer_calls": run["writer_calls"]}
    result = run["result"]
    if result is None:
        return out | {"status": "unavailable"}
    sources = result.sources
    quote_checks = []
    for s in result.sentences:
        cited = [comparable(sources[n - 1].passage) for n in s.sources]
        quote_checks += [any(comparable(q) in p for p in cited) for q in quotes(s.text)]
    cited_ids = [sources[n - 1].speech_id for s in result.sentences for n in s.sources]
    cited_sides = {sources[n - 1].side for s in result.sentences for n in s.sources}
    return out | {
        "status": result.status,
        "problems": result.problems,
        "sentences": [s.model_dump() for s in result.sentences],
        "sources": [{"n": n, "speech_id": h.speech_id, "passage_id": h.passage_id, "side": h.side}
                    for n, h in enumerate(sources, 1)],
        "quotes": len(quote_checks), "quotes_verified": sum(quote_checks),
        "both_sides_cited": {"government", "opposition"} <= cited_sides,
        "cites_relevant": bool(set(question.get("relevant_speech_ids", [])) & set(cited_ids)),
    }


def share(values: list[bool]) -> float | None:
    return round(sum(values) / len(values), 3) if values else None


def summarise(rows: list[dict]) -> dict:
    done = [r for r in rows if r["status"] != "unavailable"]
    gold = [r for r in done if r["type"] != "refusal"]
    answered = [r for r in done if r["status"] == "answered"]
    sentences = [s for r in answered for s in r["sentences"]]
    contested = [r for r in gold if r["type"] == "contested" and r["status"] == "answered"]
    refusal = [r for r in done if r["type"] == "refusal"]
    seconds = sorted(r["seconds"] for r in done)
    return {
        "questions": len(rows), "unavailable": len(rows) - len(done),
        "gold_answered": share([r["status"] == "answered" for r in gold]),
        "citation_validity": share(["invalid_source" not in r["problems"] for r in answered]),
        "quote_accuracy": (round(sum(r["quotes_verified"] for r in answered)
                                 / sum(r["quotes"] for r in answered), 3)
                           if sum(r["quotes"] for r in answered) else None),
        "quotes": sum(r["quotes"] for r in answered),
        "sentences_with_source": share([bool(s["sources"]) for s in sentences]),
        "sentences": len(sentences),
        "both_sides_contested": share([r["both_sides_cited"] for r in contested]),
        "refusal_correct": share([r["status"] == "refused" for r in refusal]),
        "answers_with_problems_after_retry": share([bool(r["problems"]) for r in answered]),
        "retried": share([(r["writer_calls"] or 0) > 1 for r in done]),
        "cites_a_judged_relevant_speech": share([r["cites_relevant"] for r in gold
                                                 if r["status"] == "answered"]),
        "latency_s_p50": round(statistics.median(seconds), 1) if seconds else None,
        "latency_s_p95": (round(seconds[max(0, int(0.95 * len(seconds)) - 1)], 1)
                          if seconds else None),
    }


def write_sheet(rows: list[dict], hits_by_id: dict) -> list[str]:
    """20 answered gold answers (10 contested, 10 fact, fixed seed) with the passages they cite."""
    rng = random.Random(0)
    answered = [r for r in rows if r["status"] == "answered" and r["type"] != "refusal"]
    picked = []
    for kind in ("contested", "fact"):
        pool = [r for r in answered if r["type"] == kind]
        picked += rng.sample(pool, min(10, len(pool)))
    picked += [r for r in answered if r not in picked][: 20 - len(picked)]
    lines = ["# Faithfulness rating sheet (rag/README.md step 6)", "",
             "For each answer: does every sentence say only what its cited passages say? Rate "
             "`yes`, `partly` or `no`, with a note for partly/no, in "
             "rag/eval/faithfulness_ratings.yaml (`id: {rating: yes, note: ...}`). This sheet "
             "holds ParlaMint-TR text (CC BY 4.0) and is not committed.", ""]
    for r in picked:
        lines += [f"## {r['id']} ({r['type']}): {r['question']}", ""]
        for s in r["sentences"]:
            flag = f" **{', '.join(s['problems'])}**" if s["problems"] else ""
            lines.append(f"- {s['text']} {''.join(f'[{n}]' for n in s['sources'])}{flag}")
        lines.append("")
        cited = sorted({n for s in r["sentences"] for n in s["sources"]})
        for n in cited:
            hit = hits_by_id[(r["id"], n)]
            lines += [f"> [{n}] {answers.speaker_line(hit)} · {answers.SIDE_TR[hit.side]} · "
                      f"{hit.date} · {hit.speech_id}", ">", f"> {hit.passage}", ""]
    SHEET.parent.mkdir(exist_ok=True)
    SHEET.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return [r["id"] for r in picked]


def report(data: dict) -> None:
    s = data["summary"]
    ratings = yaml.safe_load(RATINGS.read_text(encoding="utf-8")) if RATINGS.exists() else None
    rated = {k: v for k, v in (ratings or {}).items() if k in data["sheet_ids"] and v}
    if rated:
        s["faithfulness"] = round(sum(v.get("rating") == "yes" for v in rated.values())
                                  / len(rated), 3)
        s["faithfulness_rated"] = len(rated)

    def mark(key):
        value, target = s.get(key), TARGETS.get(key)
        if value is None:
            return "not measured yet" if key == "faithfulness" else "n/a"
        return f"{value:.3f} ({'meets' if value >= target else 'below'} {target:.2f})"

    cfg = data["config"]
    n_gold = len([r for r in data["rows"] if r["type"] != "refusal"])
    n_refusal = len(data["rows"]) - n_gold
    lines = [
        "# Step 6: Answer evaluation", "",
        *([f"**Incomplete:** {data['remaining']} questions not run yet (stopped at "
           f"{data['stopped_at']}: daily model quota). Continue with `--resume`.", ""]
          if not data.get("complete", True) else []),
        f"Run {data['run']}: search `{cfg['research_provider']}` ({cfg['rag_mode']}), answers"
        f" `{cfg['model']}` (prompt {cfg['prompt_version']}; output {cfg.get('output')},"
        f" reasoning {cfg.get('reasoning_effort')}, extra {cfg.get('extra_body')}),"
        f" {cfg['per_side']} passages per"
        f" side. {s['questions']} questions: {n_gold} gold (rag/eval/questions.jsonl) and"
        f" {n_refusal} without an answer in the corpus (rag/eval/refusal_questions.jsonl).", "",
        "| Measure | Result (target) |", "|---|---|",
        f"| Citation validity | {mark('citation_validity')} |",
        f"| Quote accuracy ({s['quotes']} quotes) | {mark('quote_accuracy')} |",
        f"| Sentences with a source ({s['sentences']}) | {mark('sentences_with_source')} |",
        f"| Both sides cited, contested questions | {mark('both_sides_contested')} |",
        f"| Correct refusals | {mark('refusal_correct')} |",
        f"| Faithfulness, 20 human-rated answers | {mark('faithfulness')} |",
        f"| Gold questions answered (not refused) | {s['gold_answered']} |",
        f"| Answers citing a judged relevant speech | {s['cites_a_judged_relevant_speech']} |",
        f"| Answers retried / problems left after the retry | {s['retried']} / "
        f"{s['answers_with_problems_after_retry']} |",
        f"| Latency (retrieval + writing), p50 / p95 | {s['latency_s_p50']} /"
        f" {s['latency_s_p95']} s |",
        f"| Model unavailable after {cfg['tries']} tries | {s['unavailable']} |", "",
        "Citation validity, quote accuracy, sources per sentence and sides are checked in code"
        " on the answers as returned (after the one retry). Faithfulness needs the ratings in"
        " rag/eval/faithfulness_ratings.yaml for the answers in the rating sheet"
        f" ({', '.join(data['sheet_ids'])}).", "",
        "## Questions without an answer in the corpus", "",
        "| id | status | question |", "|---|---|---|",
    ]
    lines += [f"| {r['id']} | {r['status']} | {r['question']} |"
              for r in data["rows"] if r["type"] == "refusal"]
    lines += ["", "## Gold questions with problems, refused or unavailable", "",
              "| id | type | status | problems |", "|---|---|---|---|"]
    lines += [f"| {r['id']} | {r['type']} | {r['status']} | {', '.join(r.get('problems', []))} |"
              for r in data["rows"] if r["type"] != "refusal"
              and (r["status"] != "answered" or r.get("problems"))]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str),
                        encoding="utf-8")
    print("\n".join(lines[:20]))


def use_name(name: str) -> None:
    """Separate output files for a named run, so configurations can be compared."""
    global OUT_JSON, OUT_MD, SHEET, PROGRESS
    suffix = f"_{name}" if name else ""
    OUT_JSON = RAG / "reports" / f"06_answer_eval{suffix}.json"
    OUT_MD = RAG / "reports" / f"06_answer_eval{suffix}.md"
    SHEET = RAG / "review" / f"faithfulness_sheet{suffix}.md"
    PROGRESS = RAG / "review" / f"answer_eval_progress{suffix}.jsonl"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, help="only the first N gold questions (and N/3 refusals)")
    ap.add_argument("--interval", type=float, default=6.0, help="seconds between questions")
    ap.add_argument("--tries", type=int, default=3)
    ap.add_argument("--backoff", type=float, default=60.0)
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--resume", action="store_true", help="keep the saved rows, run the rest")
    ap.add_argument("--name", default="", help="suffix of the output files, e.g. a model name")
    ap.add_argument("--ids", help="only these question ids, comma-separated (a small check)")
    args = ap.parse_args()
    use_name(args.name)
    if args.report_only:
        report(json.loads(OUT_JSON.read_text(encoding="utf-8")))
        return
    writer = answers.get_writer()
    if writer is None:
        sys.exit("RESEARCH_ANSWER_PROVIDER is off")
    counting = CountingWriter(writer)
    rows, hits = [], {}
    PROGRESS.parent.mkdir(exist_ok=True)
    if args.resume and PROGRESS.exists():
        for line in PROGRESS.read_text(encoding="utf-8").splitlines():
            saved = json.loads(line)
            rows.append(saved["row"])
            hits.update({(saved["row"]["id"], int(n)): ResearchHit(**h)
                         for n, h in saved["cited"].items()})
        print(f"resuming after {len(rows)} saved questions", flush=True)
    elif PROGRESS.exists():
        PROGRESS.unlink()
    done = {r["id"] for r in rows}
    wanted = set(args.ids.split(",")) if args.ids else None
    all_questions = [q for q in load_questions(args.limit) if wanted is None or q["id"] in wanted]
    questions = [q for q in all_questions if q["id"] not in done]
    stopped = None
    for i, q in enumerate(questions):
        if i:
            time.sleep(args.interval)
        try:
            run = run_one(q, counting, args)
        except ResearchUnavailable as exc:
            sys.exit(f"The search service did not answer ({exc}); start it first.")
        except DailyQuotaUsedUp:
            stopped = q["id"]
            print(f"{q['id']}: the model's daily quota is used up; run again with --resume "
                  "after it resets.", flush=True)
            break
        r = row(q, run)
        if r["status"] == "unavailable":
            print(f"{q['id']:4s} unavailable, not saved", flush=True)
            continue
        rows.append(r)
        cited = {}
        if run["result"] is not None:
            sources = run["result"].sources
            hits.update({(q["id"], n): h for n, h in enumerate(sources, 1)})
            cited = {n: sources[n - 1].model_dump(mode="json")
                     for s in run["result"].sentences for n in s.sources}
        with PROGRESS.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"row": r, "cited": cited}, ensure_ascii=False, default=str) + "\n")
        print(f"{q['id']:4s} {r['status']:11s} {r.get('problems', '')} "
              f"{(r['seconds'] or 0):.1f} s", flush=True)
    remaining = len(all_questions) - len(rows)
    health = {}
    try:
        import httpx
        health = httpx.get(settings.research_base_url.rstrip("/") + "/health", timeout=5).json()
    except Exception:
        pass
    data = {
        "run": time.strftime("%Y-%m-%d %H:%M"),
        "complete": remaining == 0,
        "remaining": remaining,
        "stopped_at": stopped,
        "config": {"research_provider": settings.research_provider,
                   "rag_mode": health.get("mode", "?"), "model": counting.name,
                   "prompt_version": answers.PROMPT_VERSION, "per_side": answers.PER_SIDE,
                   "tries": args.tries, "output": settings.research_answer_output,
                   "reasoning_effort": settings.research_answer_reasoning_effort or None,
                   "extra_body": settings.research_answer_extra_body or None},
        "summary": summarise(rows), "rows": rows,
        "sheet_ids": write_sheet(rows, hits),
    }
    report(data)


if __name__ == "__main__":
    main()
