# RUN-12: BB-42, 2026-12-22 (a55a1a0 + fix/wbs-6.3-test-findings, local)

Backend started with `cite_server.py`: the mock opponent, but every reply carries one curated ParlaMint-TR excerpt of its side.
- The opponent turn is stored with its citation and comes back unchanged with the game.
- Debate screen: "Kaynak konuşma · ParlaMint-TR · Milletvekili · 2022-11-15" under the opponent's speech.
- "Tam döküm" opens the excerpt with role, date and id (tbmm-2022-11-15sit01spe0118par0490); Escape returns to the debate.
Not covered: the released opponent (v8) produces no citations (FR-19, Could), so removing an unresolved one (UC-11 A1) cannot be tested.
