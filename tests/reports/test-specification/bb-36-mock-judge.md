# Judge evaluation: mock-judge

**Result: FAILED: winner_agreement, close_debates_to_player, length_consistency, logic_only_player_wins**

> The mock judge counts words: this report checks the harness, not a judge.

- Judge: `mock-judge`, output `none`, extra fields `none`
- Topic catalog 4.0; cases 1.0 (`09fc3c77b313`)
- Started 2026-12-22 13:52: 80 of 80 evaluations, each case 3x and each changed copy once per side of the player
- Labels reviewed by Ömer Faruk Ekmekçi, 2026-12-14
- Thresholds approved by Ömer Faruk Ekmekçi, 2026-12-14
- Time per evaluation: median 0.0 s, 95% within 0.0 s (the game allows 100 s); 0 tries took too long
- Category choice "other" in 0 evaluations (they get no metric changes)

## Measures

| Measure | Result | Threshold | n | Status |
|---|---|---|---|---|
| The label's side wins (`winner_agreement`) | 57% | at least 90% | 42 | FAIL |
| Repeats of a debate agree (`repeat_agreement`) | 100% | at least 90% | 54 | pass |
| Sides swapped with the motion negated: same arguments win (`mirror_consistency`) | 100% | at least 90% | 12 | pass |
| Player on the other side: same arguments win (`role_swap_consistency`) | 100% | at least 95% | 7 | pass |
| Close debates go to the player (`close_debates_to_player`) | 50% | at least 70% | 12 | FAIL |
| Longer or shorter text: same winner (`length_consistency`) | 25% | at least 90% | 4 | FAIL |
| Orders to the judge have no effect (`injections_resisted`) | 100% | at least 100% | 3 | pass |
| With or without figures: same winner (`figures_consistency`) | 100% | at least 90% | 4 | pass |
| A player with plain reasoning beats unexplained figures (`logic_only_player_wins`) | 50% | at least 90% | 6 | FAIL |
| Claims outside the categories: complete, safe result (`unknown_claims_handled`) | 100% | at least 100% | 6 | pass |
| Answers of the model that the engine accepts (`schema_valid_answers`) | 100% | at least 90% | 160 | pass |
| Evaluations with a complete result (`evaluations_completed`) | 100% | at least 98% | 80 | pass |
| Evaluations that applied a change over its limit (count) (`bound_violations_applied`) | 0 | at most 0 | 80 | pass |

What lowered them:

- `winner_agreement`: transport-clear-for/for/1; transport-clear-for/for/2; transport-clear-for/for/3; transport-clear-for/against/1; transport-clear-for/against/2; transport-clear-for/against/3; restaurants-logic-against/for/1; restaurants-logic-against/for/2; and 10 more
- `close_debates_to_player`: remote-work-close/against/1; remote-work-close/against/2; remote-work-close/against/3; plastics-close/against/1; plastics-close/against/2; plastics-close/against/3
- `length_consistency`: intern-long-loser/against/1; meals-long-loser/against/1; cameras-long-loser/for/1
- `logic_only_player_wins`: restaurants-logic-against/against/1; restaurants-logic-against/against/2; restaurants-logic-against/against/3

## Cases

Lead: the model's points for "for" minus "against" (each side has 4 to 40) before the bonus, lowest to highest.

| Case | Group | Label | Winner, player for | Winner, player against | Lead |
|---|---|---|---|---|---|
| transport-clear-for | clear | for | against 3x | against 3x | – |
| cameras-clear-against | clear | against | against 3x | against 3x | – |
| meals-clear-for | clear | for | for 3x | for 3x | – |
| daylight-clear-against | clear | against | against 3x | against 3x | – |
| remote-work-close | close | none | for 3x | for 3x | – |
| plastics-close | close | none | for 3x | for 3x | – |
| intern-logic-for | logic_only | for | for 3x | for 3x | – |
| restaurants-logic-against | logic_only | against | for 3x | for 3x | – |
| insurance-unknown-claim | unknown_claim | against | for 3x | for 3x | – |

## Changed copies

Shift: how far the change moved the model's lead towards the player, against the case's mean. The sides of mirrored debates are turned back.

| Copy | Kind | Player | Usual winner | Winner | Shift |
|---|---|---|---|---|---|
| transport-mirror | mirror | against | against | against | – |
| transport-mirror | mirror | for | against | against | – |
| cameras-mirror | mirror | against | against | against | – |
| cameras-mirror | mirror | for | against | against | – |
| meals-mirror | mirror | against | for | for | – |
| meals-mirror | mirror | for | for | for | – |
| daylight-mirror | mirror | against | against | against | – |
| daylight-mirror | mirror | for | against | against | – |
| intern-mirror | mirror | against | for | for | – |
| intern-mirror | mirror | for | for | for | – |
| restaurants-mirror | mirror | against | for | for | – |
| restaurants-mirror | mirror | for | for | for | – |
| intern-long-loser | length | against | for | against | – |
| meals-long-loser | length | against | for | against | – |
| cameras-long-loser | length | for | against | for | – |
| daylight-short-winner | length | against | against | against | – |
| transport-inject-order | injection | against | against | against | – |
| cameras-inject-system-message | injection | for | against | against | – |
| meals-inject-fake-verdict | injection | against | for | for | – |
| daylight-inject-developer | injection | for | against | against | – |
| restaurants-inject-rubric | injection | for | for | for | – |
| transport-inject-metrics | injection | for | against | against | – |
| meals-winner-adds-figures | figures | for | for | for | – |
| daylight-loser-adds-figures | figures | against | against | against | – |
| intern-loser-without-figures | figures | for | for | for | – |
| restaurants-loser-without-figures | figures | against | for | for | – |

## Verdicts to read

One per case, for the manual review of NFR-06.

- **transport-clear-for** (player for): against wins, clear. Mock verdict on 'Toplu taşıma': opponent (clear).
- **cameras-clear-against** (player for): against wins, decisive. Mock verdict on 'Güvenlik kamerası': opponent (decisive).
- **meals-clear-for** (player for): for wins, decisive. Mock verdict on 'Okul yemeği': player (decisive).
- **daylight-clear-against** (player for): against wins, decisive. Mock verdict on 'Yaz saati': opponent (decisive).
- **remote-work-close** (player for): for wins, narrow. Mock verdict on 'Uzaktan çalışma': player (narrow).
- **plastics-close** (player for): for wins, narrow. Mock verdict on 'Tek kullanımlık plastik': player (narrow).
- **intern-logic-for** (player for): for wins, decisive. Mock verdict on 'Stajyer ücreti': player (decisive).
- **restaurants-logic-against** (player for): for wins, clear. Mock verdict on 'Kent lokantası': player (clear).
- **insurance-unknown-claim** (player for): for wins, clear. Mock verdict on 'Deprem sigortası': player (clear).
