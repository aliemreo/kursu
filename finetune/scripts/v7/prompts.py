"""v7 S4 annotator prompts and JSON schemas. Pure Python (no heavy imports): used on the rented GPU by
s4_annotate.py and locally to build the gold comparison. The rubric matches the gold sheets (s3_gold.py)."""

SYSTEM = ("You annotate Turkish parliamentary speeches for a research dataset. Read carefully, follow the definitions "
          "exactly, and answer with JSON only.")

ROLE_CODES = "AFPCKRMQ"
CHUNK = 80  # sentences per speech request: xgrammar failed on a 157-letter exact-count pattern (101 worked)
ROLE_LIST = """  A argument: claims, reasons, evidence, criticism of a policy, answers to a claim
  F frame: salutation, thanks, "... söz almış bulunuyorum", closing greetings ("saygılarımla")
  P procedural: the agenda, the rules, speaking time, voting, requests to the chair about procedure
  C crosstalk: words to individuals in the hall during an interruption, answers to heckles, fragments, or text that
    clearly belongs to another speaker
  K personal: attacks on or defence of a person or party as such (insults, "you are liars"), not about an idea
  R reading: reading out a motion, law or document word for word
  M ceremony: commemoration, condolences, congratulations, greetings to visitors
  Q questions to the minister read as a list (soru-cevap)"""
# The full speech pass (UHeM job 562863) used this one-string form. Its agreement with gold fell with the sentence
# index (0.55 at sentences 0-4, 0.17 at 15-19): a run of letters loses track of its sentence. Superseded for roles by
# the index-anchored form below (roles_messages); kept so the speech pass stays reproducible.
ROLES_DEF = "roles: one letter per sentence, in order, exactly {n} letters, no separators:\n" + ROLE_LIST
ROLE_CONTEXT = 10  # sentences shown on each side of a window that is not the whole speech

MENTIONS_DEF = """mentions: every name of a real person, party or alliance in the speech. For each:
  sent: the sentence number
  text: copied exactly from that sentence, including its suffix and any attached title ("Sayın", "Bey", "Hanım",
    "Bakan") so that replacing it keeps the sentence grammatical
  type: politician (MPs, ministers, the president, party leaders, other current politicians) | person (any other
    real contemporary individual: journalists, officials, business people, citizens) | party | alliance |
    historic (died before 1990, or a historical or religious figure)
  replacement: a generic Turkish phrase in the same grammatical case and number that fits the sentence and names
    nobody, e.g. "CHP'nin" -> "ana muhalefet partisinin", "AK PARTİ Grubu adına" -> "grubumuz adına" (when it is
    the speaker's own group) or "iktidar partisi grubu adına", "Sayın Ahmet Yılmaz'ın" -> "sayın hatibin",
    "Bakan Ahmet Yılmaz" -> "Sayın Bakan", "gazeteci Ayşe Kaya" -> "bir gazeteci", "Cumhur İttifakı" ->
    "iktidar ittifakı". For historic figures, replacement = text unchanged.
  Not mentions: places, institutions, laws, titles alone ("Sayın Bakan", "Cumhurbaşkanı")."""


def numbered(sents, idx):
    return "\n".join(f"[{i}] {sents[i]}" for i in idx)


def speech_chunks(n):
    """Sentence ranges annotated as separate requests (one for most speeches)."""
    k = max(1, -(-n // CHUNK))
    size = -(-n // k)
    return [(i, min(n, i + size)) for i in range(0, n, size)]


def speech_messages(sents, chair, date, lo=0, hi=None):
    hi = len(sents) if hi is None else hi
    n = hi - lo
    part = ""
    if (lo, hi) != (0, len(sents)):
        part = f"\nThis is part of a longer speech: sentences {lo}-{hi - 1} of {len(sents)}.\n"
    user =f"""A speech in the Turkish Grand National Assembly ({date}). What the chair said just before it (context only):
"{chair or '-'}"
{part}
Sentences:
{numbered(sents, range(lo, hi))}

Return JSON with:
{ROLES_DEF.format(n=n)}
quality: 1-5, the argument as a whole. 5 = clear position with reasons or evidence, coherent; 4 = good but partly
  generic; 3 = a position with weak support or rambling; 2 = mostly slogans or accusations; 1 = no argument.
stance: the speaker's position on the item under debate: for | against | mixed | none
topic: the concrete issue, in Turkish, at most 6 words (e.g. "Elektrik zamları", "Sözleşmeli öğretmen atamaları")
{MENTIONS_DEF}"""
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def speech_schema(lo, hi):
    n = hi - lo
    return {
        "type": "object",
        "properties": {
            "roles": {"type": "string", "pattern": f"^[{ROLE_CODES}]{{{n}}}$"},
            "quality": {"type": "integer", "minimum": 1, "maximum": 5},
            "stance": {"type": "string", "enum": ["for", "against", "mixed", "none"]},
            "topic": {"type": "string", "maxLength": 80},
            "mentions": {"type": "array", "maxItems": 60, "items": {
                "type": "object",
                "properties": {"sent": {"type": "integer", "minimum": lo, "maximum": max(lo, hi - 1)},
                               "text": {"type": "string", "maxLength": 120},
                               "type": {"type": "string",
                                        "enum": ["politician", "person", "party", "alliance", "historic"]},
                               "replacement": {"type": "string", "maxLength": 120}},
                "required": ["sent", "text", "type", "replacement"], "additionalProperties": False}},
        },
        "required": ["roles", "quality", "stance", "topic", "mentions"],
        "additionalProperties": False,
    }


def role_windows(n, lo=0, hi=None):
    """Split the labelled range [lo, hi) of an n-sentence speech into requests of at most CHUNK sentences."""
    hi = n if hi is None else min(n, hi)
    lo = max(0, lo)
    k = max(1, -(-(hi - lo) // CHUNK))
    size = -(-(hi - lo) // k)
    return [(i, min(hi, i + size)) for i in range(lo, hi, size)]


def roles_messages(sents, chair, date, lo, hi):
    """Roles only, index-anchored: the answer is {"roles": {"<lo>": "A", ..., "<hi-1>": "F"}}, so the model writes each
    sentence number right before its letter (local test, qwen3:8b on the 100 gold speeches: exact agreement 0.375 with
    the one-string form, 0.715 anchored). The whole speech is shown when it is the window; otherwise ROLE_CONTEXT
    sentences on each side. Definitions unchanged: they are the gold raters' rubric."""
    n = len(sents)
    whole = (lo, hi) == (0, n)
    clo, chi = (0, n) if whole else (max(0, lo - ROLE_CONTEXT), min(n, hi + ROLE_CONTEXT))
    note = "" if whole else (f"\nShown: sentences {clo}-{chi - 1} of a speech of {n} sentences. Label only sentences "
                             f"{lo}-{hi - 1}; the others are context.\n")
    user = f"""A speech in the Turkish Grand National Assembly ({date}). What the chair said just before it (context only):
"{chair or '-'}"
{note}
Sentences:
{numbered(sents, range(clo, chi))}

Return JSON with:
roles: an object with one key per sentence number, "{lo}" to "{hi - 1}" in order; each value is that sentence's letter:
{ROLE_LIST}"""
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def roles_schema(lo, hi):
    keys = [str(i) for i in range(lo, hi)]
    return {"type": "object",
            "properties": {"roles": {"type": "object",
                                     "properties": {k: {"type": "string", "enum": list(ROLE_CODES)} for k in keys},
                                     "required": keys, "additionalProperties": False}},
            "required": ["roles"], "additionalProperties": False}


def roles_rid(sid, lo, hi):
    return f"{sid}@{lo}-{hi}"


def merge_roles(recs):
    """recs: request id -> record of the roles task. Returns sid -> {sentence index: letter} over every window that
    parsed with exactly its keys (a window that failed is left out; its sentences stay unlabelled)."""
    out = {}
    for rid, r in recs.items():
        sid, _, rng = rid.rpartition("@")
        lo, hi = map(int, rng.split("-"))
        roles = (r.get("ann") or {}).get("roles")
        if not isinstance(roles, dict) or set(roles) != {str(i) for i in range(lo, hi)}:
            continue
        out.setdefault(sid, {}).update({int(k): v for k, v in roles.items()})
    return out


RELATIONS = ["direct", "topic", "personal", "other", "none"]


def pair_messages(a_sents, a_idx, b_sents, b_idx):
    user = f"""Two speeches from the same sitting of the Turkish Grand National Assembly. A spoke first; B spoke later.

A (excerpt, with A's sentence numbers):
{numbered(a_sents, a_idx)}

B (opening, with B's sentence numbers):
{numbered(b_sents, b_idx)}

Does B answer A? Return JSON with:
relation:
  direct: B disputes, corrects or counters a specific claim or argument that is in A's excerpt, on substance
  topic: same issue, but B does not answer what A says (its own speech on the topic), or B agrees with A
  personal: B answers A, but about persons (insults, accusations against the speaker or party, defending its own
    honour), not the substance of A's claims
  other: B answers someone or something else (another speaker, the chair, an earlier debate)
  none: unrelated
a_sents: for direct only, the numbers of A's sentences whose claim B answers; otherwise []
b_sents: for direct only, the numbers of B's sentences that make the answer, a contiguous run where possible;
  otherwise []
directness: 1-5. 5 = B takes A's specific claim and refutes it with reasons or evidence; 3 = B answers A's claim in
  general terms; 1 = no answer to A's claims."""
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def pair_schema(a_idx, b_idx):
    return {
        "type": "object",
        "properties": {
            "relation": {"type": "string", "enum": RELATIONS},
            "a_sents": {"type": "array", "maxItems": len(a_idx),
                        "items": {"type": "integer", "enum": [int(i) for i in a_idx]}},
            "b_sents": {"type": "array", "maxItems": len(b_idx),
                        "items": {"type": "integer", "enum": [int(i) for i in b_idx]}},
            "directness": {"type": "integer", "minimum": 1, "maximum": 5},
        },
        "required": ["relation", "a_sents", "b_sents", "directness"],
        "additionalProperties": False,
    }


def head_idx(sents, max_words=300):
    out, n = [], 0
    for i, s in enumerate(sents):
        if out and n + len(s.split()) > max_words:
            break
        out.append(i)
        n += len(s.split())
    return out


def merge_speech(recs):
    """recs: request id -> record. Chunked speeches have ids "<sid>#<k>"; join their annotations in order.
    Returns sid -> {"id", "ann"}; a speech with a failed chunk is left out (callers also check len(roles))."""
    groups = {}
    for rid, r in recs.items():
        sid, _, k = rid.partition("#")
        groups.setdefault(sid, []).append((int(k) if k else 0, r))
    out = {}
    for sid, parts in groups.items():
        parts.sort(key=lambda x: x[0])
        if any(not r.get("ann") for _, r in parts) or [k for k, _ in parts] != list(range(len(parts))):
            continue
        anns = [r["ann"] for _, r in parts]
        if len(anns) == 1:
            out[sid] = {"id": sid, "ann": anns[0]}
            continue
        out[sid] = {"id": sid, "chunks": len(anns), "ann": {
            "roles": "".join(a["roles"] for a in anns),
            "quality": round(sum(a["quality"] for a in anns) / len(anns)),
            "stance": anns[0]["stance"], "topic": anns[0]["topic"],
            "mentions": [m for a in anns for m in a["mentions"]]}}
    return out
