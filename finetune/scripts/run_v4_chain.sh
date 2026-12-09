#!/usr/bin/env bash
# v4 (preference tuning of v3) in one job, each step logged to outputs/v4_chain.log, stopping at the first failure:
#   1. sample 4 replies per prompt from v3 (700 train + 80 val prompts)    log: outputs/v4_sample.log
#   2. judge the samples with the base model, build pairs                  log: outputs/v4_judge.log
#   3. DPO from v3 (5 h deadline from its start)                           log: outputs/v4_dpo.log
#   4. chat check v4 vs v3 vs base (reports/chat_check_v4.md)              log: outputs/chat_check_v4.log
#   5. evaluation generate + checks on the v3 test set (tag v4)            logs: outputs/eval_v4/
# GPU every 60 s: outputs/gpu_v4.log. Usage (WSL): bash scripts/run_v4_chain.sh  (rerunning skips finished steps)
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
LOG=outputs/v4_chain.log
step() { echo "=== $1 $(date '+%F %T')" >> $LOG; }
fail() { step "FAILED: $1"; exit 1; }
nvidia-smi --query-gpu=timestamp,temperature.gpu,power.draw,memory.used,utilization.gpu --format=csv -l 60 \
  >> outputs/gpu_v4.log 2>&1 &
GPU_PID=$!
trap 'kill $GPU_PID 2>/dev/null' EXIT

# sampling and judging resume from their JSON files, so a crash only costs the current batch
retry() {  # name, command...
  local name=$1; shift
  for attempt in 1 2 3; do
    step "$name start (attempt $attempt)"
    "$@" && return 0
    [ $attempt -eq 3 ] && fail "$name"
    step "$name crashed, retrying in 60 s"; sleep 60
  done
}
retry sample bash -c "$PY -u -I scripts/v4_sample.py --n-train 700 --n-val 80 --k 4 --prompts-per-batch 2 >> outputs/v4_sample.log 2>&1"
retry judge bash -c "$PY -u -I scripts/v4_judge.py >> outputs/v4_judge.log 2>&1"
tail -2 outputs/v4_judge.log >> $LOG
if [ ! -f outputs/dpo_v4/summary.json ]; then
  retry dpo bash -c "$PY -u -I scripts/v4_dpo.py --deadline $(date -d '+5 hours' '+%FT%H:%M') >> outputs/v4_dpo.log 2>&1"
fi
[ -f outputs/adapter_v4/adapter_config.json ] || fail "dpo (no adapter)"
step "chat check start"
bash scripts/run_chat_check.sh v4 v4=outputs/adapter_v4 v3=outputs/adapter_v3 base= || fail chat_check
step "eval start"
bash scripts/run_eval.sh generate,checks --rep 1.1 --tag v4 --adapter outputs/adapter_v4 \
  --test data/processed/v3/test.jsonl --train data/processed/v3/train.jsonl || fail eval
step "chain done"
