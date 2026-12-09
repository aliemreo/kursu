#!/usr/bin/env bash
# Step 4 main run: training with automatic resume after a crash, plus a GPU logger.
#   default config (configs/train.yaml): outputs/train.log and outputs/gpu.log
#   other configs (configs/train_v2.yaml): outputs/train_v2.log and outputs/gpu_v2.log
# A crash resumes from the last checkpoint (04_train.py does that by itself); up to 5 attempts, never past the deadline.
# Usage (from WSL): bash scripts/run_full.sh <max_steps> <deadline ISO, e.g. 2026-10-21T08:40> [batch] [accum] [config]
set -u
cd "$(dirname "$0")/.."
PY=~/venvs/kursu/bin/python
STEPS=$1; DEADLINE=$2; B=${3:-2}; A=${4:-8}; CONFIG=${5:-configs/train.yaml}
NAME=$(basename "$CONFIG" .yaml)
SFX=""; [ "$NAME" != "train" ] && SFX="_${NAME#train_}"
LOG=outputs/train${SFX}.log; GPULOG=outputs/gpu${SFX}.log
mkdir -p outputs

nvidia-smi --query-gpu=timestamp,temperature.gpu,power.draw,memory.used,utilization.gpu --format=csv -l 60 \
  >> "$GPULOG" 2>&1 &
GPU_PID=$!
trap 'kill $GPU_PID 2>/dev/null' EXIT

for attempt in 1 2 3 4 5; do
  echo "=== attempt $attempt start $(date '+%F %T') max_steps=$STEPS deadline=$DEADLINE batch=$B accum=$A config=$CONFIG" >> "$LOG"
  $PY -u -I scripts/04_train.py --config "$CONFIG" --mode full --max-steps "$STEPS" --deadline "$DEADLINE" \
    --batch "$B" --accum "$A" >> "$LOG" 2>&1
  code=$?
  echo "=== attempt $attempt end $(date '+%F %T') exit $code" >> "$LOG"
  [ $code -eq 0 ] && break
  if [[ "$(date '+%FT%H:%M')" > "$DEADLINE" ]]; then
    echo "=== deadline passed, not resuming" >> "$LOG"
    break
  fi
  echo "=== INCIDENT: crash with exit $code, resuming from last checkpoint in 60 s" >> "$LOG"
  sleep 60
done
echo "=== finished $(date '+%F %T')" >> "$LOG"
