#!/bin/bash
# v7 S4 on UHeM h200q, one job: setup -> pilot of two annotators -> gate -> full pass. Submitted by s4.sbatch.
# Lessons from the other project on these nodes (2026-11-12): compute nodes have internet (HF ~53-67 MB/s);
# /dev/shm is 252 GB and is the only scratch (jobs must not use the system temp directory); importing a big venv
# from /ari is slow on a cold node, so the venv is built in /dev/shm; glibc is 2.28, hence vLLM 0.21.0.
#
# Order, chosen so the GPU waits as little as possible and the expected annotator loads once:
#   download B (27B dense, smaller) then A (35B-A3B MoE) in the background; build the venv meanwhile;
#   process 1: model B pilot (gold + benchmarks), while A downloads;
#   process 2: model A pilot -> gate (s4_pilot_eval.py) -> if A is chosen, the full pass in the same process;
#   process 3 (only if the gate chose B, process 2 crashed after the gate, or A failed before the gate and B passes):
#   the full pass with the chosen model.
# Layout under $BASE: code/ (this script, s4_annotate.py, prompts.py, s4_pilot_eval.py, requirements-uhem.txt),
# data/ (speeches.parquet, gold and benchmark ids, all_pairs.json, gold.json, counts.json), bin/uv, python/
# (uv-managed CPython 3.12), out/ (results, resumable), logs/.
# Resumable: finished shards are skipped, so resubmitting continues where the last job stopped.
set -uo pipefail
BASE=${BASE:-/ari/users/$USER/kursu-v7}
JOB=${SLURM_JOB_ID:-local}
SHM=${SHM:-/dev/shm/$USER-$JOB}
MARGIN_MIN=${MARGIN_MIN:-15}            # stop starting shards this long before the job's time limit
PER_HOUR=${PER_HOUR:-384}               # h200q: 192 CPUs x 2 core-hours per hour
REPO_A=${REPO_A:-Qwen/Qwen3.6-35B-A3B-FP8}; REV_A=${REV_A:-c653bba46dfa06e9658dcc0b0dc87fe4685f14a2}
REPO_B=${REPO_B:-Qwen/Qwen3.6-27B-FP8};     REV_B=${REV_B:-a56219b8202864dc6d3e565be5ff1eea01f54cb4}
VLLM_ARGS=${VLLM_ARGS:---gpu-mem 0.94 --max-num-batched-tokens 32768}
FULL_SHARD=${FULL_SHARD:-16000}         # requests per full-pass shard (fewer batch drains); fixed across resumes
BENCH_LIMIT=${BENCH_LIMIT:-}            # local test only: smaller benchmarks
FULL_LIMIT=${FULL_LIMIT:-}              # local test only: smaller full pass
T0=$(date +%s)
cd "$BASE" || exit 1
mkdir -p "$SHM/tmp" out/plans out/pilot_A out/pilot_B logs
stamp() { echo "[$(( $(date +%s) - T0 ))s $(date +%H:%M:%S)] $*" | tee -a out/status.txt; }
cleanup() { kill $(jobs -p) 2>/dev/null; rm -rf "$SHM"; }
trap cleanup EXIT
export TMPDIR=$SHM/tmp HF_HOME=$SHM/hf HF_HUB_DISABLE_TELEMETRY=1 HF_XET_HIGH_PERFORMANCE=1 \
  UV_CACHE_DIR=${UV_CACHE:-$SHM/uv} UV_PYTHON_INSTALL_DIR=$SHM/python XDG_CACHE_HOME=$SHM/cache \
  VLLM_CACHE_ROOT=$SHM/vllm TRITON_CACHE_DIR=$SHM/triton TORCHINDUCTOR_CACHE_DIR=$SHM/inductor \
  VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1 PYTHONUNBUFFERED=1
UV=$BASE/bin/uv
# s4_annotate.py switches off every CUDA JIT path we know of (the node's nvcc gets gcc 8.5, too old for C++17/20;
# job 562849). Safety net for any other one: a newer host compiler, if the node has it.
G12=/opt/rh/gcc-toolset-12/root/usr/bin/g++
[ -x "$G12" ] && export NVCC_PREPEND_FLAGS="-ccbin $G12"
echo "nvcc: $(command -v nvcc || ls /usr/local/cuda/bin/nvcc 2>/dev/null); host g++: $(g++ -dumpversion); gcc-toolset-12: $([ -x "$G12" ] && echo yes || echo no)"

# Deadline: the job's end time from Slurm minus the margin (local test: TLIMIT_MIN).
END=$(squeue -h -j "$JOB" -o %e 2>/dev/null)
END_EPOCH=""
[ -n "$END" ] && END_EPOCH=$(date -d "${END/T/ }" +%s 2>/dev/null)
[ -z "$END_EPOCH" ] && END_EPOCH=$(( T0 + ${TLIMIT_MIN:-60} * 60 ))
DEADLINE=$(( END_EPOCH - MARGIN_MIN * 60 ))
stamp "job $JOB on $(hostname), base $BASE, deadline $(date -d @$DEADLINE +%H:%M:%S)"
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,power.draw --format=csv,noheader -l 30 \
  > "logs/gpu-$JOB.csv" 2>&1 &

# 1. Model downloads in the background (B then A) with a small hub-only venv; the main venv meanwhile.
[ -d python ] && mkdir -p "$SHM/python" && cp -a python/. "$SHM/python/"
"$UV" venv -q --managed-python --python 3.12 "$SHM/dl" \
  && VIRTUAL_ENV="$SHM/dl" "$UV" pip install -q huggingface-hub==0.36.2 hf-xet==1.8.0 \
  || { stamp "FAILED: hub venv"; exit 1; }
download() {  # letter repo revision
  if "$SHM/dl/bin/hf" download "$2" --revision "$3" --local-dir "$SHM/models/$1" --quiet > "logs/dl-$1-$JOB.log" 2>&1
  then stamp "model $1 ready: $2 ($(du -sh "$SHM/models/$1" | cut -f1))"; touch "$SHM/ready_$1"
  else stamp "FAILED: download of $2"; touch "$SHM/failed_$1"; fi
}
# The venv first: in job 562849 the parallel model downloads (~108 MB/s) starved it, so it was ready only after both
# models (10.8 min) and the GPU idled ~11 min. Alone it needs ~1-2 min; model B then follows in ~4.5 min.
"$UV" venv -q --managed-python --python 3.12 "$SHM/venv" \
  && VIRTUAL_ENV="$SHM/venv" "$UV" pip install -q --only-binary :all: -r code/requirements-uhem.txt \
  || { stamp "FAILED: main venv"; exit 1; }
stamp "venv installed"
( download B "$REPO_B" "$REV_B"; download A "$REPO_A" "$REV_A" ) &
PY=$SHM/venv/bin/python
"$PY" -c "import vllm, torch; assert torch.cuda.is_available(); print('vllm', vllm.__version__, 'torch', torch.__version__, 'cuda', torch.version.cuda, torch.cuda.get_device_name(0))" \
  || { stamp "FAILED: vLLM import or CUDA"; exit 1; }
stamp "venv ready"

# 2. Plans. Pilot: gold speeches and pairs (accuracy), 1,000 speeches and 1,000 pairs (throughput).
#    Full pass: all pool pairs in priority order, then all speeches (those of likely rebuttals first).
rm -f out/pilot_eval.json  # derived; rewritten by this job's gate (a resumed job re-scores the finished pilots)
echo "$REPO_A" > out/pilot_A/model.txt
echo "$REPO_B" > out/pilot_B/model.txt
GATE_ARGS=(code/s4_pilot_eval.py --pilot-root out --gold data/gold.json --counts data/counts.json
           --deadline "$DEADLINE" --per-hour "$PER_HOUR" --json out/pilot_eval.json --report out/v7_s4_pilot.md)
"$PY" - "$BENCH_LIMIT" "$FULL_LIMIT" "$FULL_SHARD" "${GATE_ARGS[@]}" <<'PLANS'
import json, sys
bl, fl, shard = sys.argv[1:4]
gate_cmd = sys.argv[4:]
bl = int(bl) if bl else None
fl = int(fl) if fl else None
def pilot(x):
    d = f"out/pilot_{x}"
    return [{"task": "speech", "sids": "data/gold_speech_sids.json", "out": f"{d}/gold"},
            {"task": "pair", "pairs": "data/gold_pairs.json", "out": f"{d}/gold"},
            {"task": "speech", "sids": "data/bench_sids.json", "out": f"{d}/bench", "limit": bl},
            {"task": "pair", "pairs": "data/bench_pairs.json", "out": f"{d}/bench", "limit": bl}]
full = [{"task": "pair", "pairs": "data/all_pairs.json", "out": "out/full", "limit": fl, "shard": int(shard)},
        {"task": "speech", "all": True, "out": "out/full", "limit": fl, "shard": int(shard),
         "order_from_pairs": {"pairs": "data/all_pairs.json", "out": "out/full", "threshold": "$THR"}}]
plans = {"pilot_B": pilot("B"),
         "pilot_A_gate_full": pilot("A") + [{"task": "gate", "cmd": gate_cmd, "eval": "out/pilot_eval.json",
                                             "self": "pilot_A", "then": full}],
         "full": full}
for k, v in plans.items():
    json.dump(v, open(f"out/plans/{k}.json", "w"), indent=1)
PLANS

wait_model() {  # letter -> 0 when ready
  while [ ! -f "$SHM/ready_$1" ] && [ ! -f "$SHM/failed_$1" ]; do sleep 5; done
  [ -f "$SHM/ready_$1" ]
}
annotate() {  # letter plan log
  HF_HUB_OFFLINE=1 "$PY" -u code/s4_annotate.py plan --model "$SHM/models/$1" --data data --plan "$2" \
    --deadline "$DEADLINE" $VLLM_ARGS >> "$3" 2>&1
}
chosen() { "$PY" -c "import json; print(json.load(open('out/pilot_eval.json'))['chosen_dir'].split('_')[1])"; }
full_with() {  # letter: full pass in a new process, threshold from the gate's result
  "$PY" - "$1" <<'FULL'
import json, sys
e = json.load(open("out/pilot_eval.json"))
p = open("out/plans/full.json").read().replace('"$THR"', json.dumps(e["threshold"]))
open(f"out/plans/full_{sys.argv[1]}.json", "w").write(p)
FULL
  stamp "full pass with model $1 started (new process)"
  annotate "$1" "out/plans/full_$1.json" "logs/full-$1-$JOB.log"
}
gate_alone() {  # gate without a loaded model; "a model was chosen" becomes exit 10 (load it for the full pass)
  "$PY" "${GATE_ARGS[@]}" > "logs/gate-$JOB.log" 2>&1
  local g=$?
  [ $g -eq 0 ] && return 10
  return $g
}

# 3. Process 1: pilot B while A downloads.
if wait_model B; then
  stamp "pilot B ($REPO_B) started"
  annotate B out/plans/pilot_B.json "logs/pilot-B-$JOB.log"
  stamp "pilot B finished, exit $?"
else
  stamp "model B not available; the gate uses model A only"
fi

# 4. Process 2: pilot A -> gate -> full pass in the same process when A is chosen.
if wait_model A; then
  stamp "pilot A ($REPO_A) + gate + full pass started"
  annotate A out/plans/pilot_A_gate_full.json "logs/pilot-A-full-$JOB.log"
  RC=$?
  if [ $RC -ne 0 ] && [ $RC -ne 3 ] && [ $RC -ne 4 ] && [ $RC -ne 10 ]; then
    if [ -f out/pilot_eval.json ]; then
      stamp "process 2 failed after the gate (exit $RC): one retry, resuming from the finished shards"
      RC=10
    else
      stamp "process 2 failed before the gate (exit $RC): gate without model A"
      gate_alone; RC=$?
    fi
  fi
else
  stamp "model A not available: gate on model B alone"
  gate_alone; RC=$?
fi
[ -f out/v7_s4_pilot.md ] && grep -E "^\*\*Chosen" out/v7_s4_pilot.md | tee -a out/status.txt

# 5. Process 3 when needed.
case $RC in
  0) stamp "full pass complete (model A, same process)";;
  3) stamp "gate: no eligible annotator; no full pass";;
  4) stamp "full pass stopped at the deadline (resubmit to continue)";;
  10) CH=$(chosen); full_with "$CH"; R2=$?
      case $R2 in
        0) stamp "full pass complete (model $CH)";;
        4) stamp "full pass stopped at the deadline (resubmit to continue)";;
        *) stamp "FAILED: full pass with model $CH, exit $R2 (resubmit to continue)";;
      esac;;
  *) stamp "FAILED: exit $RC (see logs/*-$JOB.log)";;
esac
for t in pair speech; do
  stamp "$t annotations: $(cat out/full/${t}_0*.jsonl 2>/dev/null | wc -l)"
done
du -sh out | tee -a out/status.txt
