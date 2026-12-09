#!/usr/bin/env bash
# v3 in one job (so standby prevention never lapses between steps), each step logged and stopping at the first failure:
#   1. judge all v3 candidates (resumes outputs/v3_judge.json)      log: outputs/v3_judge.log
#   2. build data/processed/v3 + reports/data_card_v3.md              log: outputs/v3_chain.log
#   3. train configs/train_v3.yaml (7 h deadline from its start)      log: outputs/train_v3.log
#   4. loss curve reports/train_loss_v3.png
#   5. chat check v3 vs v2 vs base (reports/chat_check_v3.md)         log: outputs/chat_check_v3.log
#   6. evaluation generate + checks on the v3 test set (tag v3)       logs: outputs/eval_v3/
# Usage (WSL): bash scripts/run_v3_chain.sh   (rerunning skips finished steps)
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
LOG=outputs/v3_chain.log
step() { echo "=== $1 $(date '+%F %T')" >> $LOG; }
fail() { step "FAILED: $1"; exit 1; }

# the judge resumes from outputs/v3_judge.json, so a transient CUDA error (seen once: cudaErrorUnknown) costs <= 80 pairs
for attempt in 1 2 3; do
  step "judge start (attempt $attempt)"
  $PY -u -I scripts/explore/llm_pair_judge.py --all --min-score 1 >> outputs/v3_judge.log 2>&1 && break
  [ $attempt -eq 3 ] && fail judge
  step "judge crashed, retrying in 60 s"; sleep 60
done
step "build start"
$PY -u -I scripts/02_build_v3.py >> $LOG 2>&1 || fail build
if [ ! -f outputs/adapter_v3/adapter_config.json ]; then
  START=$(date '+%FT%H:%M')
  step "train start (deadline +7 h)"
  bash scripts/run_full.sh -1 "$(date -d '+7 hours' '+%FT%H:%M')" 2 8 configs/train_v3.yaml
  [ -f outputs/adapter_v3/adapter_config.json ] || fail train
  $PY -u -I scripts/plot_train.py --run outputs/run_v3 --gpu outputs/gpu_v3.log --out reports/train_loss_v3.png \
    --start "$START" --end "$(date '+%FT%H:%M')" --val-n "$(wc -l < data/processed/v3/val.jsonl)" >> $LOG 2>&1
  step "plot exit $?"
fi
step "chat check start"
bash scripts/run_chat_check.sh v3 v3=outputs/adapter_v3 v2=outputs/adapter_v2 base= || fail chat_check
step "eval start"
bash scripts/run_eval.sh generate,checks --rep 1.1 --tag v3 --adapter outputs/adapter_v3 \
  --test data/processed/v3/test.jsonl --train data/processed/v3/train.jsonl || fail eval
step "chain done"
