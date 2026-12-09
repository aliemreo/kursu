#!/usr/bin/env bash
# Run bake-off phases for one model, each in its own process (clean VRAM peaks), logging to outputs/bakeoff/logs.
# Usage (from WSL): bash scripts/run_bakeoff.sh <model-key> <phase> [<phase> ...]   e.g. qwen3.5-9b bpc generate train
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
model=$1; shift
mkdir -p outputs/bakeoff/logs
for phase in "$@"; do
  log=outputs/bakeoff/logs/${model}_${phase}.log
  $PY -u -I scripts/03_bakeoff.py --model "$model" --phase "$phase" > "$log" 2>&1
  echo "== $model $phase exit $?"
  grep -i -e "offload_layers =" -e "bits/char" -e "tokens/s" -e "peak" -e "steps_per_s" -e "loss_first" \
       -e "masked" -e "frees" -e "Error" -e "Traceback" "$log" | grep -v -i warn | tail -12
done
