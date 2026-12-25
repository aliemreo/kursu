#!/bin/bash
# v8 on UHeM h200q: base-model candidates for the training prompts + every judge item (scripts/v8_uhem.py).
# Submitted by v8.sbatch. Environment as the S4 jobs (scripts/v7/uhem/job_roles.sh): venv and model in /dev/shm,
# uv, managed Python and requirements-uhem.txt (vLLM 0.21.0) from the S4 folder, no CUDA JIT (UHEM_FINETUNING.md 10b).
# Layout under $BASE (/ari/users/$USER/kursu-v8): code/, data/, out/, logs/. Resumable: out/ files are reused.
set -uo pipefail
BASE=${BASE:-/ari/users/$USER/kursu-v8}
S4=${S4:-/ari/users/$USER/kursu-v7}
JOB=${SLURM_JOB_ID:-local}
SHM=${SHM:-/dev/shm/$USER-$JOB}
REPO=${REPO:-unsloth/Qwen3.5-9B}; REV=${REV:-005429cee5cb648998cf2b70eebdd83175989c9a}
LIMIT=${LIMIT:-0}
SPLITS=${SPLITS:-train,val}
T0=$(date +%s)
cd "$BASE" || exit 1
mkdir -p "$SHM/tmp" out logs
stamp() { echo "[$(( $(date +%s) - T0 ))s $(date +%H:%M:%S)] $*" | tee -a out/status.txt; }
cleanup() { kill $(jobs -p) 2>/dev/null; rm -rf "$SHM"; }
trap cleanup EXIT
export TMPDIR=$SHM/tmp HF_HOME=$SHM/hf HF_HUB_DISABLE_TELEMETRY=1 HF_XET_HIGH_PERFORMANCE=1 \
  UV_CACHE_DIR=$SHM/uv UV_PYTHON_INSTALL_DIR=$SHM/python XDG_CACHE_HOME=$SHM/cache \
  VLLM_CACHE_ROOT=$SHM/vllm TRITON_CACHE_DIR=$SHM/triton TORCHINDUCTOR_CACHE_DIR=$SHM/inductor \
  VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1 PYTHONUNBUFFERED=1 \
  VLLM_USE_DEEP_GEMM=0 VLLM_BLOCKSCALE_FP8_GEMM_FLASHINFER=0 VLLM_USE_FLASHINFER_SAMPLER=0
UV=$S4/bin/uv
G12=/opt/rh/gcc-toolset-12/root/usr/bin/g++
[ -x "$G12" ] && export NVCC_PREPEND_FLAGS="-ccbin $G12"
stamp "job $JOB on $(hostname), base $BASE"
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,power.draw --format=csv,noheader -l 30 \
  > "logs/gpu-$JOB.csv" 2>&1 &

# 1. venv first (alone ~1 min), then the model download (~19 GB, ~3 min).
[ -d "$S4/python" ] && mkdir -p "$SHM/python" && cp -a "$S4/python/." "$SHM/python/"
"$UV" venv -q --managed-python --python 3.12 "$SHM/venv" \
  && VIRTUAL_ENV="$SHM/venv" "$UV" pip install -q --only-binary :all: -r "$S4/code/requirements-uhem.txt" \
  || { stamp "FAILED: venv"; exit 1; }
PY=$SHM/venv/bin/python
"$PY" -c "import vllm, torch; assert torch.cuda.is_available(); print('vllm', vllm.__version__, torch.cuda.get_device_name(0))" \
  || { stamp "FAILED: vLLM import or CUDA"; exit 1; }
stamp "venv ready"
"$SHM/venv/bin/hf" download "$REPO" --revision "$REV" --local-dir "$SHM/model" --quiet > "logs/dl-$JOB.log" 2>&1 \
  || { stamp "FAILED: download of $REPO"; exit 1; }
stamp "model ready: $REPO ($(du -sh "$SHM/model" | cut -f1))"

# 2. Candidates and judge items in one engine.
"$PY" -u code/v8_uhem.py --model "$SHM/model" --data data --out out --limit "$LIMIT" --splits "$SPLITS" 2>&1 | tee "logs/v8-$JOB.log" \
  | grep -E "^(sample|judge|engine|done|max_num_seqs)|Error|error" >> out/status.txt
rc=${PIPESTATUS[0]}
[ "$rc" -eq 0 ] && stamp "DONE" || stamp "FAILED: v8_uhem.py exit $rc"
(cd out && md5sum samples_base_*.json judge_scores.json > md5.txt 2>/dev/null)
exit "$rc"
