# 0012: Study room (Çalışma Salonu) and speakers by name

- **Status:** proposed
- **Date:** 2026-12-13

## Context

ADR 0011 built a hybrid retrieval index over all of ParlaMint-TR and named a possible use: a
page where players read what was said in parliament on a topic before a debate. That page would
need a contract change, a decision on which configuration runs where, and a decision on how
speakers are shown. ADR 0006 shows the game's curated excerpts by role only (Milletvekili,
Bakan), never by name or party, and leaves out excerpts that name a party (NFR-10). A search
over the whole record cannot follow that rule: its passages are verbatim, and many name people
and parties. No requirement covers the page yet; FR-19 (Could) covers citations in opponent
turns, which this change does not touch.

## Decision

- **A study room in the application.** `/calisma` is a public cover page; search
  (`GET /research/search`), the whole speech (`GET /research/speeches/{speech_id}`) and the
  player's saved evidence cards need a login. `GET /research/overview` (public) gives the
  topics, the coverage and, per catalog topic, its suggested searches and its curated
  excerpts. Contract 0.5.0.
- **Retrieval stays in `rag/`.** `rag/app/api.py` wraps the Retriever as an HTTP service on
  port 8092; the backend calls it through an adapter (`RESEARCH_PROVIDER=http`,
  `RESEARCH_BASE_URL`, `RESEARCH_TIMEOUT_SECONDS`) and answers 503 `RESEARCH_UNAVAILABLE`
  when it is down, slow or has no data. The torch stack never enters `backend/` (ADR 0011).
- **Staging searches the real record in bm25 mode.** The service runs as the `kursu-research`
  compose service with `RAG_MODE=bm25`: BM25 alone, no torch, no models, no GPU, reading a 418 MB serve
  bundle mounted read-only (`rag/scripts/build_serve.sh` builds it from the corpus on any CPU).
  It has no authentication, so it listens on 127.0.0.1 outside a container and publishes no
  port inside one; only the backend reaches it, at `http://kursu-research:8092`. Hybrid mode (dense
  model and reranker, better recall) needs a GPU host, for example Modal where the opponent
  already runs, and stays optional; its contract and response shape are the same.
  `RESEARCH_PROVIDER=mock` stays for CI and the frontend's mock mode.
- **Both sides in equal number.** The record leans to the opposition (71% of passages), so
  each side is searched on its own (`Retriever.search_by_side`): up to `k` passages per side,
  one per speech, shown side by side as İktidar and Muhalefet. These are the speaker's side in
  parliament on that date, not a side of the game's motion; a player who comes from a game sees
  the topic's curated excerpts under "Tezini destekleyen" and "Rakibin kullanabileceği"
  (Lehinde/Aleyhinde) above the search results.
- **Speakers by name and party (chosen option).** Every passage and card shows
  "Ad Soyad (Parti) · Milletvekili|Bakan · İktidar|Muhalefet|Diğer", with the display name and
  the party abbreviation from the record (several parties as in the record, `BDP;DBP` shown as
  `BDP/DBP`); without a name, the role. Reasons: the record is public (ParlaMint-TR, CC BY
  4.0), and a name makes every quote easy to check. `RESEARCH_SHOW_SPEAKER_NAMES` (default
  `true`) turns names and parties off: the backend then returns null for both and the page
  shows the role.
- **The boundary.** Names and parties appear only in the study room. Nothing from the research
  index reaches the opponent's or the judge's prompts, and the game's curated excerpts keep
  their role labels (ADR 0006 unchanged). NFR-10 forbids the opponent speaking for a party;
  showing the record verbatim is not that. The study room never shows model-written text
  attributed to a real person: it shows retrieved passages, and (ADR 0013) a short summary
  written from them, which reports what speakers said in the third person, never in their
  voice, with every quote checked against the record.
- **Evidence cards in the browser for now.** Cards are kept in `localStorage` per user behind
  one service interface (`frontend/src/services/evidenceCards.ts`); the contract has no card
  endpoints yet. Moving them to the database later changes that service only.

## Alternatives

- **Role only, as in ADR 0006** (not taken). Consistent with the game, but a quote without its
  speaker cannot be checked, and the label "Milletvekili · Muhalefet" hides which of five
  opposition parties spoke. The switch-off setting keeps this option one setting away.
- **Overall top k** (not taken). Simpler, but about 70% of results would come from the
  opposition and some searches would show one side only.

## Consequences

- **Risk R-01** (topics or AI output cause controversy) grows: real politicians' words, with
  names and parties, appear in the application. Mitigations: passages are verbatim and never
  shortened inside a quote (a cut is marked "(…)" outside the text); both sides appear in
  equal number, and the page says the record leans to the opposition; every quote carries its
  source id and copies with its source line; the switch-off setting; and the boundary above.
  The team or the instructor may still choose the role-only option.
- bm25 mode trades recall for cost. On the 45 contested gold questions with five passages per
  side it finds a judged relevant speech for 76% of the questions (hit@10 0.756, recall@10
  0.240), against 87% (0.867, 0.298) for hybrid with the CPU reranker settings; both sides are
  present for every question in both modes. A search takes about 10 ms in the service, so it
  meets the provisional 1 s target of NFR-11, which hybrid does only on a GPU (about 1 s; 7 s on
  a CPU). It needs about 1.8 GB of RAM and loads in about 3 s (`rag/README.md`, "Serving").
- Names, parties and sides come from ParlaMint-TR's metadata, and that metadata can be wrong. A
  scan of the speeches for speakers who name their own party found one speaker on the wrong
  side: Mehmet Metanet Çulhaoğlu, labelled MHP · İktidar for 2018-2022, who speaks as İYİ Parti
  and against the government. Such errors are corrected in `rag/configs/party_corrections.yaml`
  (step 1, with evidence, confirmed by a team member), never patched in the page; the serve
  bundle carries this correction, the hybrid index gets it when it is rebuilt.
- The compose service is named `kursu-research`, not `research`: a one-word name can be a public
  top-level domain, and while the container is down Docker's DNS resolves it on the internet, so
  the backend would send searches to an outside host. Keep a hyphen in any rename.
- The bundle holds ParlaMint-TR text (CC BY 4.0) and is never committed; the deploy builds or
  copies it, and the page attributes the source on every screen (NFR-09).
- The study room has no requirement yet. The next revision of the Requirements Specification
  should add one (Could), with NFR-09 attribution and NFR-01 ownership for stored cards.
- A new or renamed catalog topic needs a research preset in `app/research/topics.py`; a test
  checks it.
