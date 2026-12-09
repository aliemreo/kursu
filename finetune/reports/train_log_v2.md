
## Launch 2026-10-23 23:56 (configs/train_v2.yaml)

- Throughput test: 25.43 s/step, 694 tokens/s, peak VRAM about 8870 MiB (torch 8370 + context), one full evaluation about 174 s.
- max_steps = **416** of 416 per epoch (6656 examples seen; batch 2 x accum 8).
- Command (WSL): `bash scripts/run_full.sh 416 2026-10-24T06:56 2 8 configs/train_v2.yaml`
- Expected finish about **03:22**; deadline (hard stop) **06:56**.

## Result of the v2 run

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised; v2 dataset
(`reports/data_card_v2.md`: real rebuttals only, 6,648 training examples). Config: `configs/train_v2.yaml`
(as v1 except learning rate 5e-5, evaluation every 100 steps).

Finished normally at **03:32:48** (exit 0, one attempt, no crash, no resume needed), 3 h 24 min before the deadline.

| | |
|---|---|
| Duration | 23:56:59 → 03:32:48 = **3 h 36 min** (training 3 h 34 min, ~30.8 s/step incl. evaluations) |
| Steps | **416 / 416** = one full epoch (6,656 examples seen) |
| Training loss | 2.518 (step 10) → 2.201 (step 410); mean of the last 50 steps 2.216 |
| Validation loss (264 examples) | 2.280 (100) → 2.245 (200) → 2.232 (300) → 2.230 (400) → **2.230 (416)** |
| Best checkpoint | step 416, loaded at the end; adapter saved to `outputs/adapter_v2/` |
| Early stopping | not triggered (validation loss never rose) |
| Peak VRAM | torch max reserved 8,470 MiB + context ≈ **8.97 GB** (limit 11 GB) |
| GPU | mean 85.1 °C, max 88 °C, ≥ 87 °C in 17% of minutes; power mean 99 W, max 142 W |
| Standby | none during training: 216 one-minute GPU samples, no gap > 150 s |

![Training and validation loss, v2](train_loss_v2.png)

Reading: a fast drop over the first ~100 steps, then a slow steady decline that flattens as the cosine schedule
reaches zero. No sign of overfitting. The validation loss is on the v2 validation set (real rebuttals, harder
than v1's mixed pairs), so it cannot be compared directly with v1's 2.137.

## Loop check (v1 vs v2)

Same 10 rebuttal prompts from the **v2 validation set**, the plan's sampling (temperature 0.7, top_p 0.9, no
repetition penalty), same seed per prompt (`scripts/loop_check.py`, results in `outputs/loop_check.json`).

| Adapter | Distinct-2 (mean / min) ↑ | Looping (6-word phrase ×3) | Avg. words | Finished before 768 tokens |
|---|---|---|---|---|
| v1 (`outputs/adapter_best`) | 0.345 / 0.073 | 9/10 | 292 | 3/10 |
| v2 (`outputs/adapter_v2`) | 0.426 / 0.136 | **9/10** | 223 | 6/10 |

Openings (first words, prompts 1–3):

- v1: "Türkiye'nin kurucusu Mustafa Kemal Atatürk'ü 10 Kasım … vesilesiyle saygıyla anıyorum…" (unrelated to the
  opponent); "İktidarı eleştiren bir partinin milletvekilinin konuşmasının başında [KİŞİ]'a atıfta bulunup…"
- v2: "Sayın Başkan, sayın hatip konuşmasında TÜİK ve İŞKUR verilerinin farklı olduğunu, aradaki farkın 400 bin
  olduğunu söyledi. Bu konuda sataşmadan söz istiyorum." · "Sayın Başkan, konuşmacı, [PARTİ]'nin genel
  başkanının '6306'lı Kanun'la köyün mahalle olmasıyla ilgili bir sorun oluştu.' şeklinde bir ifade
  kullandığını söyledi. … Bir açıklama yapacağım…"

**Conclusion.** v2 learned the rebuttal behaviour: it opens by naming what the previous speaker said and
announces a reply, and it finishes its speech more often. It did **not** stop looping under the plan's sampling
(9/10, like v1), so the loops are not mainly caused by the learning rate. A repetition penalty is still needed at
generation time (it cut v1's loops from 44/50 to 12/50 in `reports/eval_report_rep1.1.md`).

## Incidents

1. **Standby after training.** The training job restored the display timeout at 03:32:50 and the system entered
   Modern Standby at 03:32:52, 70 s before the follow-up job set it back to 'never' (`scripts/after_training.ps1`
   waits 30 s after "finished"). The loss curve and loop check still completed (03:34–04:02), more slowly. For
   future chains the follow-up job should set the display timeout before the training job ends.
2. **Windows Update restart.** At 05:46–05:49 Windows Update (`TrustedInstaller`, event 1074) restarted the
   laptop three times. All results were already saved; only the 06:17 summary timer of the monitoring session was
   lost, and this section was written the next morning.
