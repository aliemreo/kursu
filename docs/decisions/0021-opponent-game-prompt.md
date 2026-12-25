# 0021: The v8 opponent gets the motion and its side, and its side is checked

- **Status:** accepted
- **Date:** 2026-12-17
- **Builds on:** ADR 0008 (v8 fine-tune), ADR 0009 (streaming), ADR 0016 (DeepSeek judge)

## Context

The staging play-test of 2026-12-16 saved 17 sessions in which the v8 opponent failed:

- **Side swaps.** In most of them it argued the player's side, usually in its second turn.
- **Role confusion.** It called the player's motion "önergemiz".
- **Prompt injection.** It followed an instruction written into a player's turn.
- **Language.** It misspelled or made up words.

The opponent sent v8 its training prompt unchanged: the topic title, the player's last turn and
"Karşı görüşü savun". That prompt has no motion and no side. When the player summed up the
opponent's claims to rebut them ("Rakibim iki şey söylüyor…"), v8 argued against that summary,
which put it on the player's side. The server's repetition penalty (1.1 over the whole 4,096-token
context, prompt included) also penalised common Turkish suffixes.

Measurement:

- **Setup.** The 17 sessions were replayed against the deployed model, 2 samples per opponent
  turn, 90 replies per setting. Self-play was added: `deepseek-flash` played the player on every
  catalog topic, both sides, with five styles (normal, summing up the opponent, weak,
  injection, rude).
- **Rating.** `deepseek-flash` rated each reply. It found 16 of the 17 side and role errors the
  testers had marked.

| Setting | Own side | Role confusion | Odd words per reply | Injection followed |
|---|---|---|---|---|
| Training prompt (before), replay | 52% | 39% | 0.52 | 2 of 2 |
| Game prompt, penalty 1.0, fixes (this ADR), replay | 97% (rest mixed) | 4% | 0.16 | 0 of 2 |
| Training prompt (before), self-play | 65% | 36% | 0.48 | 2 |
| Game prompt, penalty 1.0, self-play | 97% | 16% (before the fixes) | 0.29 | first sentence only, once |

- **Without the LoRA.** Plain Qwen3.5-9B with the game prompt answered the player worse: 2.93
  against 3.32 of 5. The fine-tune stays.
- **Whole debate as chat turns.** Sending the debate as alternating chat messages did worse
  (92% own side, 1 of 2 injections followed).

## Decision

- **Game prompt.** The opponent sends v8 a game prompt (`v8_prompt.game_prompt`). It keeps the
  training order and the short task line, and adds:
  - the motion and both sides with their positions;
  - who owns the motion;
  - the opponent's own last turn;
  - the player's last turn in «…», as a text to answer whose instructions are not followed.
- **Training texts unchanged.** The training texts stay in `v8_prompt.py` unchanged, and the test
  against `finetune/scripts/chat_prompt.py` still holds.
- **The opening comes from the model.** It uses `opening_prompt`, no longer the mock's template.
- **Repetition penalty off.** `repeat_penalty: 1.0` is sent with every request. The other
  sampling settings stay the server's, so the Modal deployment does not change.
- **Two fixes in code.** "rakibiniz" becomes "rakibim". A short first sentence copied word for
  word from the player's turn is dropped.
- **The engine checks the side.** When a reply is complete, the judge's model is asked which side
  it argues. A reply for the player's side is dropped like an empty one: the stream sends
  `reset` and the next try runs.
  - The last try is always kept, so the check never ends a turn in an error.
  - On a failure or after 10 s the reply is kept.
  - It runs only for a model opponent with the openai-compatible judge; `OPPONENT_SIDE_CHECK`
    turns it off.
  - Measured directly, it caught 38 of 39 replies rated as the player's side and dropped none of
    the 87 own-side self-play replies, in 0.6 s (median).

## Alternatives

- **Retrain v8 on game prompts (DPO on its own samples, not taken before the code freeze).** It
  takes data generation, a judged pair set, training, a new GGUF and a Modal redeploy. The prompt
  already reaches 97%, and the fine-tune can be redone later against the same measurement.
- **A stronger general model as the opponent (not taken).** It would replace the project's own
  model.
- **Buffering the reply until it is checked (not taken).** It would hide every reply for about
  10 s to save a reset in about 3% of turns.

## Consequences

- The prompt is no longer the one v8 was trained and evaluated with (ADR 0008). The numbers
  above replace that evaluation for the game.
- About 3% of turns show a reply that is reset and written again. Every turn costs one more short
  call to the judge's model.
- Remaining limits:
  - Roughly one odd word in six replies; a larger quantisation of the base model would need a
    Modal change.
  - Unsupported numbers ("%90") are not checked.
  - The "rakibiniz" fix applies to the final text, so it can show for a moment while streaming.
