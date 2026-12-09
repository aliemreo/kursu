#!/usr/bin/env bash
# v6 (preference tuning of v5 with a calibrated pairwise judge) in one job, each step logged to outputs/v6_chain.log,
# stopping at the first failure (rerunning skips finished steps; sampling and judging resume from their JSON files):
#   1. sample 4 replies per prompt from v5: the 140 v3 validation prompts first      log: outputs/v6_sample.log
#   2. calibration sheet for the blind AI rater (CPU)                                 -> outputs/v6_calib/sheet.md
#   3. sample the N_TRAIN training prompts
#   4. wait for outputs/v6_calib/rated (written after the rater's sheet is checked), calibrate the judge variants;
#      if no variant agrees with the rater enough (reports/v6_calibration.md), wait for outputs/v6_calib/decided
#   5. judge every sample with the chosen variant, build pairs + data card            log: outputs/v6_judge.log
#   6. wait for outputs/v6_data_ok: a reviewer reads a sample of the pairs before training
#   7. DPO from v5 (5 h deadline from its start)                                      log: outputs/v6_dpo.log
#   8. chat check v6 vs v5 vs base; evaluation generate + checks on the v3 test set (tag v6)
# GPU every 60 s: outputs/gpu_v6.log. Usage (WSL): bash scripts/run_v6_chain.sh [N_TRAIN]
set -u
cd "$(dirname "$0")/.."
N_TRAIN=${1:-900}
PY=~/venvs/kursu/bin/python
LOG=outputs/v6_chain.log
SAMPLE="$PY -u -I scripts/v4_sample.py --adapter outputs/adapter_v5 --out outputs/v6_samples.json --k 4 --prompts-per-batch 2"
step() { echo "=== $1 $(date '+%F %T')" >> $LOG; }
fail() { step "FAILED: $1"; exit 1; }
nvidia-smi --query-gpu=timestamp,temperature.gpu,power.draw,memory.used,utilization.gpu --format=csv -l 60 \
  >> outputs/gpu_v6.log 2>&1 &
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
wait_for() {  # file, hours, reason
  step "waiting for $1 ($3, at most $2 h)"
  local end=$(( $(date +%s) + $2 * 3600 ))
  while [ ! -f "$1" ]; do
    [ "$(date +%s)" -ge $end ] && fail "no $1 after $2 h"
    sleep 60
  done
  step "$1 found"
}
retry sample_val bash -c "$SAMPLE --n-train 0 --n-val 140 >> outputs/v6_sample.log 2>&1"
[ -f outputs/v6_calib/sheet.md ] || $PY -u -I scripts/v6_judge.py calib-sheet >> outputs/v6_judge.log 2>&1 \
  || fail calib_sheet
retry sample_train bash -c "$SAMPLE --n-train $N_TRAIN --n-val 140 >> outputs/v6_sample.log 2>&1"
wait_for outputs/v6_calib/rated 8 "blind AI rater"
if [ ! -f outputs/v6_calib/result.json ]; then
  step "calibrate start"
  $PY -u -I scripts/v6_judge.py calibrate >> outputs/v6_judge.log 2>&1
  rc=$?
  # below the bar (exit 3): keep the job (and the laptop) awake until a decision is made; an exit would restore the
  # display timeout and let the laptop fall into standby with nobody there
  [ $rc -eq 3 ] && wait_for outputs/v6_calib/decided 12 "calibration below the bar (reports/v6_calibration.md)"
  [ $rc -ne 0 ] && [ $rc -ne 3 ] && fail calibrate
fi
tail -1 outputs/v6_judge.log >> $LOG
retry judge bash -c "$PY -u -I scripts/v6_judge.py judge >> outputs/v6_judge.log 2>&1"
step "build start"
$PY -u -I scripts/v6_judge.py build >> outputs/v6_judge.log 2>&1 || fail build
tail -1 outputs/v6_judge.log >> $LOG
wait_for outputs/v6_data_ok 12 "a reviewer reads the pairs"
if [ ! -f outputs/dpo_v6/summary.json ]; then
  retry dpo bash -c "$PY -u -I scripts/v4_dpo.py --init outputs/adapter_v5 --data data/processed/v6 --run outputs/dpo_v6 \
    --adapter-out outputs/adapter_v6 --deadline $(date -d '+5 hours' '+%FT%H:%M') >> outputs/v6_dpo.log 2>&1"
fi
[ -f outputs/adapter_v6/adapter_config.json ] || fail "dpo (no adapter)"
step "chat check start"
bash scripts/run_chat_check.sh v6 v6=outputs/adapter_v6 v5=outputs/adapter_v5 base= || fail chat_check
step "eval start"
bash scripts/run_eval.sh generate,checks --rep 1.1 --tag v6 --adapter outputs/adapter_v6 \
  --test data/processed/v3/test.jsonl --train data/processed/v5/train.jsonl || fail eval
step "chain done"
