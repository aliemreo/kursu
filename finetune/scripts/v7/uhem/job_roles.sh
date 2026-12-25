#!/bin/bash
# v7 S4b on UHeM h200q: sentence roles again, index-anchored, only for the speech windows S6 uses. Submitted by
# s4_roles.sbatch. Why: the full pass's one-string roles drift with the sentence index (reports/v7_s4_pilot.md).
# Same environment as job.sh (venv in /dev/shm, both models downloaded in the job, no CUDA JIT), with
# gpu-mem 0.90 instead of 0.94 (job 562863 hit one OOM in the Triton GDN prefill at 0.94).
#   process 1: model B (27B) roles on the 100 gold speeches, while A downloads;
#   process 2: model A (35B-A3B) roles on gold -> gate (s4_roles_eval.py) -> if A is chosen, the roles pass in the
#   same process; process 3 (gate chose B, or process 2 failed after the gate): the roles pass with the chosen model.
# The windows are in priority order (B targets, A prompts, position pool, corpus-map sample, DPO rejected replies), so
# a pass cut by the deadline still has the most needed ones. Resumable: finished shards are skipped.
# Layout under $BASE: code/ (+ s4_roles_eval.py, job_roles.sh), data/ (+ roles_windows.json), out/roles/, logs/.
set -uo pipefail
BASE=${BASE:-/ari/users/$USER/kursu-v7}
JOB=${SLURM_JOB_ID:-local}
SHM=${SHM:-/dev/shm/$USER-$JOB}
MARGIN_MIN=${MARGIN_MIN:-10}            # stop starting shards this long before the job's time limit
REPO_A=${REPO_A:-Qwen/Qwen3.6-35B-A3B-FP8}; REV_A=${REV_A:-c653bba46dfa06e9658dcc0b0dc87fe4685f14a2}
REPO_B=${REPO_B:-Qwen/Qwen3.6-27B-FP8};     REV_B=${REV_B:-a56219b8202864dc6d3e565be5ff1eea01f54cb4}
VLLM_ARGS=${VLLM_ARGS:---gpu-mem 0.90 --max-num-batched-tokens 32768}
FULL_SHARD=${FULL_SHARD:-8000}          # requests per shard; fixed across resumes
FULL_LIMIT=${FULL_LIMIT:-}              # local test only
R=out/roles
T0=$(date +%s)
cd "$BASE" || exit 1
mkdir -p "$SHM/tmp" $R/plans $R/roles_A $R/roles_B logs
stamp() { echo "[$(( $(date +%s) - T0 ))s $(date +%H:%M:%S)] $*" | tee -a $R/status.txt; }
cleanup() { kill $(jobs -p) 2>/dev/null; rm -rf "$SHM"; }
trap cleanup EXIT
export TMPDIR=$SHM/tmp HF_HOME=$SHM/hf HF_HUB_DISABLE_TELEMETRY=1 HF_XET_HIGH_PERFORMANCE=1 \
  UV_CACHE_DIR=${UV_CACHE:-$SHM/uv} UV_PYTHON_INSTALL_DIR=$SHM/python XDG_CACHE_HOME=$SHM/cache \
  VLLM_CACHE_ROOT=$SHM/vllm TRITON_CACHE_DIR=$SHM/triton TORCHINDUCTOR_CACHE_DIR=$SHM/inductor \
  VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1 PYTHONUNBUFFERED=1
UV=$BASE/bin/uv
G12=/opt/rh/gcc-toolset-12/root/usr/bin/g++
[ -x "$G12" ] && export NVCC_PREPEND_FLAGS="-ccbin $G12"

END=$(squeue -h -j "$JOB" -o %e 2>/dev/null)
END_EPOCH=""
[ -n "$END" ] && END_EPOCH=$(date -d "${END/T/ }" +%s 2>/dev/null)
[ -z "$END_EPOCH" ] && END_EPOCH=$(( T0 + ${TLIMIT_MIN:-60} * 60 ))
DEADLINE=$(( END_EPOCH - MARGIN_MIN * 60 ))
stamp "job $JOB on $(hostname), base $BASE, deadline $(date -d @$DEADLINE +%H:%M:%S)"
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,power.draw --format=csv,noheader -l 30 \
  > "logs/gpu-$JOB.csv" 2>&1 &

# 1. venv first (alone ~1 min), then the models in the background (B then A).
[ -d python ] && mkdir -p "$SHM/python" && cp -a python/. "$SHM/python/"
"$UV" venv -q --managed-python --python 3.12 "$SHM/dl" \
  && VIRTUAL_ENV="$SHM/dl" "$UV" pip install -q huggingface-hub==0.36.2 hf-xet==1.8.0 \
  || { stamp "FAILED: hub venv"; exit 1; }
download() {  # letter repo revision
  if "$SHM/dl/bin/hf" download "$2" --revision "$3" --local-dir "$SHM/models/$1" --quiet > "logs/dl-$1-$JOB.log" 2>&1
  then stamp "model $1 ready: $2 ($(du -sh "$SHM/models/$1" | cut -f1))"; touch "$SHM/ready_$1"
  else stamp "FAILED: download of $2"; touch "$SHM/failed_$1"; fi
}
"$UV" venv -q --managed-python --python 3.12 "$SHM/venv" \
  && VIRTUAL_ENV="$SHM/venv" "$UV" pip install -q --only-binary :all: -r code/requirements-uhem.txt \
  || { stamp "FAILED: main venv"; exit 1; }
( download B "$REPO_B" "$REV_B"; download A "$REPO_A" "$REV_A" ) &
PY=$SHM/venv/bin/python
"$PY" -c "import vllm, torch; assert torch.cuda.is_available(); print('vllm', vllm.__version__, torch.cuda.get_device_name(0))" \
  || { stamp "FAILED: vLLM import or CUDA"; exit 1; }
stamp "venv ready"

# 2. Plans.
rm -f $R/roles_eval.json
echo "$REPO_A" > $R/roles_A/model.txt
echo "$REPO_B" > $R/roles_B/model.txt
GATE_ARGS=(code/s4_roles_eval.py --root $R --gold data/gold.json --json $R/roles_eval.json --report $R/v7_s4_roles.md)
"$PY" - "$FULL_LIMIT" "$FULL_SHARD" "${GATE_ARGS[@]}" <<'PLANS'
import json, sys
fl, shard = sys.argv[1:3]
gate_cmd = sys.argv[3:]
R = "out/roles"
gold = lambda x: [{"task": "roles", "sids": "data/gold_speech_sids.json", "out": f"{R}/roles_{x}/gold"}]
full = [{"task": "roles", "windows": "data/roles_windows.json", "out": f"{R}/full",
         "limit": int(fl) if fl else None, "shard": int(shard)}]
plans = {"gold_B": gold("B"),
         "gold_A_gate_full": gold("A") + [{"task": "gate", "cmd": gate_cmd, "eval": f"{R}/roles_eval.json",
                                           "self": "roles_A", "then": full}],
         "full": full}
for k, v in plans.items():
    json.dump(v, open(f"{R}/plans/{k}.json", "w"), indent=1)
PLANS

wait_model() { while [ ! -f "$SHM/ready_$1" ] && [ ! -f "$SHM/failed_$1" ]; do sleep 5; done; [ -f "$SHM/ready_$1" ]; }
annotate() {  # letter plan log
  HF_HUB_OFFLINE=1 "$PY" -u code/s4_annotate.py plan --model "$SHM/models/$1" --data data --plan "$2" \
    --deadline "$DEADLINE" $VLLM_ARGS >> "$3" 2>&1
}
chosen() { "$PY" -c "import json; print(json.load(open('$R/roles_eval.json'))['chosen_dir'].split('_')[1])"; }
full_with() {
  stamp "roles pass with model $1 started (new process)"
  annotate "$1" $R/plans/full.json "logs/roles-full-$1-$JOB.log"
}
gate_alone() { "$PY" "${GATE_ARGS[@]}" > "logs/roles-gate-$JOB.log" 2>&1; local g=$?; [ $g -eq 0 ] && return 10; return $g; }

# 3. Process 1: gold with B while A downloads.
if wait_model B; then
  stamp "gold B ($REPO_B) started"
  annotate B $R/plans/gold_B.json "logs/roles-gold-B-$JOB.log"
  stamp "gold B finished, exit $?"
else
  stamp "model B not available; the gate uses model A only"
fi

# 4. Process 2: gold with A -> gate -> roles pass in the same process when A is chosen.
if wait_model A; then
  stamp "gold A ($REPO_A) + gate + roles pass started"
  annotate A $R/plans/gold_A_gate_full.json "logs/roles-gold-A-full-$JOB.log"
  RC=$?
  if [ $RC -ne 0 ] && [ $RC -ne 3 ] && [ $RC -ne 4 ] && [ $RC -ne 10 ]; then
    if [ -f $R/roles_eval.json ]; then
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
[ -f $R/v7_s4_roles.md ] && grep -E "^\*\*(Chosen|No eligible)" $R/v7_s4_roles.md | tee -a $R/status.txt

# 5. Process 3 when needed.
case $RC in
  0) stamp "roles pass complete (model A, same process)";;
  3) stamp "gate: no eligible annotator; no roles pass";;
  4) stamp "roles pass stopped at the deadline (resubmit to continue)";;
  10) CH=$(chosen); full_with "$CH"; R2=$?
      case $R2 in
        0) stamp "roles pass complete (model $CH)";;
        4) stamp "roles pass stopped at the deadline (resubmit to continue)";;
        *) stamp "FAILED: roles pass with model $CH, exit $R2 (resubmit to continue)";;
      esac;;
  *) stamp "FAILED: exit $RC (see logs/roles-*-$JOB.log)";;
esac
stamp "roles requests done: $(cat $R/full/roles_0*.jsonl 2>/dev/null | wc -l)"
du -sh $R | tee -a $R/status.txt
