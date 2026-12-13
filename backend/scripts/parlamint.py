"""Search the ParlaMint-TR corpus and check the curated excerpts against it (WBS-4.2).

Download ParlaMint-TR.tgz from http://hdl.handle.net/11356/2004 to a folder outside the
repository. The archive is read in place and nothing is extracted from it.

    python scripts/parlamint.py search ParlaMint-TR.tgz "okul yemeği|ücretsiz yemek"
    python scripts/parlamint.py verify ParlaMint-TR.tgz
"""

import argparse
import csv
import io
import re
import sys
import tarfile
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@dataclass(frozen=True)
class CorpusSpeech:
    id: str
    date: str
    role: str  # Chairperson, Regular or Guest
    minister: bool
    # government, opposition or other, as rag/ derives it (rag/README.md, Step 0 decision a)
    bloc: str
    text: str


def fold(text: str) -> str:
    """Lower case with the Turkish dotted and dotless i."""
    return text.replace("İ", "i").replace("I", "ı").lower()


def read_corpus(archive: Path) -> Iterator[CorpusSpeech]:
    """Every speech in the archive. A sitting's text and metadata are separate members that may
    come in either order, so the first one waits for the other."""
    waiting: dict[str, str] = {}
    with tarfile.open(archive, "r|gz") as tar:
        for member in tar:
            name = member.name
            if not name.startswith("ParlaMint-TR.txt/"):
                continue
            if name.endswith("-meta-en.tsv"):
                sitting, is_text = name.removesuffix("-meta-en.tsv"), False
            elif name.endswith(".txt"):
                sitting, is_text = name.removesuffix(".txt"), True
            else:
                continue
            content = tar.extractfile(member).read().decode("utf-8")
            if sitting not in waiting:
                waiting[sitting] = content
                continue
            other = waiting.pop(sitting)
            text, meta = (content, other) if is_text else (other, content)
            yield from join_sitting(text, meta)


# From 2018 MHP has party status "-" but sides with the government (Cumhur İttifakı).
GOVERNMENT_WHEN_STATUS_DASH = {"MHP"}


def bloc_of(row: dict[str, str]) -> str:
    status = row.get("Party_status", "-")
    if row.get("Speaker_minister") == "Minister" or status == "Coalition":
        return "government"
    if status == "-" and row.get("Speaker_party", "-") in GOVERNMENT_WHEN_STATUS_DASH:
        return "government"
    return "opposition" if status == "Opposition" else "other"


def join_sitting(text: str, meta: str) -> Iterator[CorpusSpeech]:
    texts = dict(line.split("\t", 1) for line in text.splitlines() if "\t" in line)
    for row in csv.DictReader(io.StringIO(meta), delimiter="\t", quoting=csv.QUOTE_NONE):
        if row["ID"] in texts:
            yield CorpusSpeech(
                id=row["ID"],
                date=row["Date"],
                role=row["Speaker_role"],
                minister=row["Speaker_minister"] == "Minister",
                bloc=bloc_of(row),
                text=texts[row["ID"]].strip(),
            )


def search(archive: Path, pattern: str, context: int) -> None:
    """Print every passage that matches, without the chair's announcements."""
    regex = re.compile(fold(pattern))
    for speech in read_corpus(archive):
        if speech.role == "Chairperson":
            continue
        shown_to = 0
        for match in regex.finditer(fold(speech.text)):
            if match.start() < shown_to:
                continue
            start, shown_to = max(0, match.start() - context), match.end() + context
            role = "minister" if speech.minister else speech.role.lower()
            print(f"{speech.id} {speech.date} {role}\n  {speech.text[start:shown_to]}\n")


def verify(archive: Path) -> int:
    """Check that every curated excerpt is verbatim, with the right date, role and bloc."""
    from app.speeches import SPEECHES

    wanted = {speech.speech_id for speech in SPEECHES}
    corpus = {speech.id: speech for speech in read_corpus(archive) if speech.id in wanted}
    problems = []
    for speech in SPEECHES:
        source = corpus.get(speech.speech_id)
        if source is None:
            problems.append(f"{speech.speech_id}: not in the corpus")
            continue
        if speech.excerpt not in source.text:
            problems.append(f"{speech.speech_id}: the excerpt is not verbatim")
        if speech.date.isoformat() != source.date:
            problems.append(f"{speech.speech_id}: the date is {source.date}")
        if (speech.speaker_role == "Bakan") != source.minister:
            problems.append(f"{speech.speech_id}: wrong speaker role")
        if speech.bloc != source.bloc:
            problems.append(f"{speech.speech_id}: the bloc is {source.bloc}")
    print("\n".join(problems) or f"All {len(SPEECHES)} excerpts match the corpus")
    return 1 if problems else 0


def main() -> int:
    # Windows consoles often default to a code page without Turkish letters.
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("search", help="print passages that match a regular expression")
    find.add_argument("archive", type=Path)
    find.add_argument("pattern")
    find.add_argument("--context", type=int, default=400, help="characters around a match")
    check = commands.add_parser("verify", help="check the curated excerpts against the corpus")
    check.add_argument("archive", type=Path)
    args = parser.parse_args()
    if args.command == "search":
        search(args.archive, args.pattern, args.context)
        return 0
    return verify(args.archive)


if __name__ == "__main__":
    sys.exit(main())
