#!/usr/bin/env bash
# After the v2 training run: loss curve + GPU summary, then the loop check (v1 vs v2 adapters, 10 v2 validation
# prompts, the plan's sampling). Started by scripts/after_training.ps1 once outputs/train_v2.log says "finished".
# Output: outputs/after_training_v2.log, reports/train_loss_v2.png, outputs/loop_check.json
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
LOG=outputs/after_training_v2.log
echo "=== after-training start $(date '+%F %T')" >> $LOG
$PY -u -I scripts/plot_train.py --run outputs/run_v2 --gpu outputs/gpu_v2.log --out reports/train_loss_v2.png \
  --start 2026-10-23T23:56 --end 2026-10-24T09:00 >> $LOG 2>&1
echo "=== plot exit $? $(date '+%F %T')" >> $LOG
$PY -u -I scripts/loop_check.py --adapters v1=outputs/adapter_best v2=outputs/adapter_v2 \
  --val data/processed/v2/val.jsonl --n 10 >> $LOG 2>&1
echo "=== loop check exit $? $(date '+%F %T')" >> $LOG
