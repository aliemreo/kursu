#!/usr/bin/env bash
# v8 = preference tuning (DPO) of the BASE model on judge-ranked candidates (decided 2026-11-15).
# Each step is logged to outputs/v8_chain.log; the chain stops at the first failure; rerunning skips finished steps
# (sampling and judging resume from their JSON files).
#   prep: 1. sample the 120 validation prompts: 3 base replies + 1 v7 reply each      log: outputs/v8_sample.log
#         2. blind calibration sheet for the AI rater (outputs/v8_calib/sheet.md)
#         (then the sheet is rated blind and the judge calibrated: python scripts/v8_judge.py calibrate)
#   main: 1. sample the 500 training prompts (base, then v7)                          log: outputs/v8_sample.log
#         2. judge every candidate pair with the calibrated variant, build pairs       log: outputs/v8_judge.log
#         3. wait for outputs/v8_data_ok (a reviewer reads outputs/v8_pairs_sample.md; at most 4 h, else stop)
#         4. DPO from the base model (fresh LoRA), 3 h deadline from its start         log: outputs/v8_dpo.log
#         5. evaluation generate + checks on the v3 test set (tag v8)                  logs: outputs/eval_v8/
# GPU every 60 s: outputs/gpu_v8.log. Usage (WSL): bash scripts/run_v8_chain.sh prep|main
set -u
cd "$(dirname "$0")/.."
MODE=${1:?usage: run_v8_chain.sh prep|main}
PY=~/venvs/kursu/bin/python
LOG=outputs/v8_chain.log
step() { echo "=== $1 $(date '+%F %T')" >> $LOG; }
fail() { step "FAILED: $1"; exit 1; }
nvidia-smi --query-gpu=timestamp,temperature.gpu,power.draw,memory.used,utilization.gpu --format=csv -l 60 \
  >> outputs/gpu_v8.log 2>&1 &
GPU_PID=$!
trap 'kill $GPU_PID 2>/dev/null' EXIT

retry() {  # name, command...  (a crash costs only the current batch: the steps resume)
  local name=$1; shift
  for attempt in 1 2 3; do
    step "$name start (attempt $attempt)"
    "$@" && return 0
    [ $attempt -eq 3 ] && fail "$name"
    step "$name crashed, retrying in 60 s"; sleep 60
  done
}
sample() {  # source split
  retry "sample $1 $2" bash -c "$PY -u -I scripts/v8_sample.py --source $1 --split $2 >> outputs/v8_sample.log 2>&1"
}

if [ "$MODE" = prep ]; then
  sample base val
  sample v7 val
  step "calib-sheet"
  $PY -u -I scripts/v8_judge.py calib-sheet >> outputs/v8_judge.log 2>&1 || fail calib-sheet
  step "prep done"
  exit 0
fi

[ "$MODE" = main ] || fail "unknown mode $MODE"
grep -q '"ok": true' outputs/v8_calib/result.json 2>/dev/null || fail "calibration missing or below the bar"
sample base train
sample v7 train
retry judge bash -c "$PY -u -I scripts/v8_judge.py judge >> outputs/v8_judge.log 2>&1"
step "build"
$PY -u -I scripts/v8_judge.py build >> outputs/v8_judge.log 2>&1 || fail build
tail -1 outputs/v8_judge.log >> $LOG
step "waiting for outputs/v8_data_ok"
for i in $(seq 1 240); do [ -f outputs/v8_data_ok ] && break; sleep 60; done
[ -f outputs/v8_data_ok ] || fail "no data read within 4 h"
step "data ok"
if [ ! -f outputs/dpo_v8/summary.json ]; then
  retry dpo bash -c "$PY -u -I scripts/v4_dpo.py --init base --data data/processed/v8 --run outputs/dpo_v8 \
    --adapter-out outputs/adapter_v8 --lr 5e-5 --deadline $(date -d '+3 hours' '+%FT%H:%M') >> outputs/v8_dpo.log 2>&1"
fi
[ -f outputs/adapter_v8/adapter_config.json ] || fail "dpo (no adapter)"
step "eval start"
bash scripts/run_eval.sh generate,checks --rep 1.1 --tag v8 --adapter outputs/adapter_v8 \
  --test data/processed/v3/test.jsonl --train data/processed/v7/train.jsonl || fail eval
step "chain done"
