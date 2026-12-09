#!/usr/bin/env bash
# v5 (back-translated rebuttal prompts) in one job, each step logged to outputs/v5_chain.log, stopping at the first
# failure (rerunning skips finished steps; the GPU steps resume from their JSON files):
#   1. passage pool + base-model judge                          log: outputs/v5_passages.log
#   2. back-translation: opponent text per passage               log: outputs/v5_backtranslate.log
#   3. verify pairs + build data/processed/v5 + data card        log: outputs/v5_build.log
#   4. train configs/train_v5.yaml (7 h deadline from its start) log: outputs/train_v5.log, loss curve PNG
#   5. chat check v5 vs v4 vs base (reports/chat_check_v5.md)    log: outputs/chat_check_v5.log
#   6. evaluation generate + checks on the v3 test set (tag v5)  logs: outputs/eval_v5/
# GPU every 60 s: outputs/gpu_v5.log. Usage (WSL): bash scripts/run_v5_chain.sh
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
LOG=outputs/v5_chain.log
step() { echo "=== $1 $(date '+%F %T')" >> $LOG; }
fail() { step "FAILED: $1"; exit 1; }
nvidia-smi --query-gpu=timestamp,temperature.gpu,power.draw,memory.used,utilization.gpu --format=csv -l 60 \
  >> outputs/gpu_v5.log 2>&1 &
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
retry passages bash -c "$PY -u -I scripts/v5_passages.py >> outputs/v5_passages.log 2>&1"
tail -2 outputs/v5_passages.log >> $LOG
retry backtranslate bash -c "$PY -u -I scripts/v5_backtranslate.py >> outputs/v5_backtranslate.log 2>&1"
retry build bash -c "$PY -u -I scripts/02_build_v5.py >> outputs/v5_build.log 2>&1"
tail -2 outputs/v5_build.log >> $LOG
if [ ! -f outputs/adapter_v5/adapter_config.json ]; then
  START=$(date '+%FT%H:%M')
  step "train start (deadline +7 h)"
  bash scripts/run_full.sh -1 "$(date -d '+7 hours' '+%FT%H:%M')" 2 8 configs/train_v5.yaml
  [ -f outputs/adapter_v5/adapter_config.json ] || fail train
  $PY -u -I scripts/plot_train.py --run outputs/run_v5 --gpu outputs/gpu_v5.log --out reports/train_loss_v5.png \
    --start "$START" --end "$(date '+%FT%H:%M')" --val-n "$(wc -l < data/processed/v5/val.jsonl)" >> $LOG 2>&1
  step "plot exit $?"
fi
step "chat check start"
bash scripts/run_chat_check.sh v5 v5=outputs/adapter_v5 v4=outputs/adapter_v4 base= || fail chat_check
step "eval start"
bash scripts/run_eval.sh generate,checks --rep 1.1 --tag v5 --adapter outputs/adapter_v5 \
  --test data/processed/v3/test.jsonl --train data/processed/v5/train.jsonl || fail eval
step "chain done"
