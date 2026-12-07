# 0006: Curated ParlaMint-TR subset

- **Status:** proposed
- **Date:** 2026-12-07

## Context

WBS-4.2 loads a curated ParlaMint-TR subset that covers the playable topics; indexing it for
retrieval is optional. The Requirements Specification left the import format to the design
phase. Datasets are not committed to the repository (CONTRIBUTING.md).

## Decision

- **Source.** ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004, CC BY 4.0), the plain-text
  edition with its metadata. The corpus stays outside the repository; only short excerpts are
  committed.
- **Format.** A reviewed Python module, `app/speeches.py`, like the topic catalog. Each excerpt
  has its topic, side, corpus speech id, date and speaker role, which map to the `Citation`
  fields of the API contract.
- **Selection.** At least two excerpts per side of every catalog topic, chosen by hand. `side`
  means that the excerpt gives an argument for that position, not that its speaker took a
  position on the game's motion.
- **Neutrality.** Speakers appear by role (Milletvekili, Bakan), never by name or party, and
  excerpts that name a party are not used (NFR-10).
- **Checks.** `scripts/parlamint.py verify` compares every excerpt, date and role with the
  corpus. CI has no corpus, so it checks coverage and format only.

## Consequences

- A new or renamed catalog topic (WBS-3.4) needs its excerpts in the same pull request;
  otherwise the coverage test fails.
- Nothing uses the excerpts in the game yet. Retrieval and citations (FR-19) stay optional and
  can build on `speeches_for` or on their own index.
