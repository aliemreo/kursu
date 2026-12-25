#!/usr/bin/env bash
# v7 S4 pilot, on the pod: each candidate annotates the gold speeches, 1,000 random speeches (throughput) and the
# gold pairs. Outputs: $WORK/out/pilot_<n>/ (shards + *_bench.json). Log: $WORK/pilot.log
#   bash pilot.sh "Qwen/Qwen3.6-35B-A3B-FP8 Qwen/Qwen3.6-27B-FP8"
set -euo pipefail
WORK=${WORK:-/workspace/v7}
MODELS=${1:-"Qwen/Qwen3.6-35B-A3B-FP8 Qwen/Qwen3.6-27B-FP8"}
cd "$WORK" && source venv/bin/activate
export HF_HOME=$WORK/hf VLLM_LOGGING_LEVEL=WARNING
n=0
for m in $MODELS; do
  n=$((n+1)); out=out/pilot_$n; mkdir -p $out; echo "$m" > $out/model.txt
  {
    echo "$(date -Is) model $m"
    python -u s4_annotate.py speech --model "$m" --data . --sids gold_speech_sids.json --out $out/gold
    python -u s4_annotate.py speech --model "$m" --data . --sids bench_sids.json --out $out/bench
    python -u s4_annotate.py pair --model "$m" --data . --pairs gold_pairs.json --out $out/gold
    echo "$(date -Is) done $m"
  } >> pilot.log 2>&1
done
