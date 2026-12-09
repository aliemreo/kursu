#!/usr/bin/env bash
# Step 4 smoke test: train 50 steps on 200 examples, interrupt on purpose at step 30 (after checkpoint-25),
# then rerun the same command, which must resume from checkpoint-25 and finish at step 50.
# Usage (from WSL): bash scripts/run_smoke.sh [batch] [accum]     default 2 8
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
B=${1:-2}; A=${2:-8}
rm -rf "outputs/smoke_b${B}x${A}"
$PY -u -I scripts/04_train.py --mode smoke --batch "$B" --accum "$A" --stop-at 30 > outputs/smoke_part1.log 2>&1
echo "part 1 (interrupted on purpose) exit $?"
ls "outputs/smoke_b${B}x${A}"
$PY -u -I scripts/04_train.py --mode smoke --batch "$B" --accum "$A" > outputs/smoke_part2.log 2>&1
echo "part 2 (resume) exit $?"
grep -h -e "resuming" -e "simulated" -e "peak_mib" -e "eval_loss" -e "train loss first" -e "Error" -e "Traceback" \
     -e "OutOfMemory" outputs/smoke_part1.log outputs/smoke_part2.log | grep -v -i warn | tail -25
