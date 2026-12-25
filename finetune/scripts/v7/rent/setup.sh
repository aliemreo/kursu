#!/usr/bin/env bash
# v7 S4, on the rented GPU pod (Ubuntu + NVIDIA driver; any PyTorch template with SSH). Installs a pinned vLLM in its
# own venv and pre-downloads the annotator candidates. Everything lives under $WORK (the pod's persistent volume).
#   bash setup.sh "Qwen/Qwen3.6-35B-A3B-FP8 Qwen/Qwen3.6-27B-FP8"
set -euo pipefail
WORK=${WORK:-/workspace/v7}
MODELS=${1:-"Qwen/Qwen3.6-35B-A3B-FP8 Qwen/Qwen3.6-27B-FP8"}
mkdir -p "$WORK" && cd "$WORK"
export HF_HOME=$WORK/hf HF_HUB_ENABLE_HF_TRANSFER=1
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH=$HOME/.local/bin:$PATH
[ -d venv ] || uv venv --managed-python --python 3.12 venv
source venv/bin/activate
uv pip install -r requirements-annotate.txt 2>&1 | tail -3
python -c "import vllm, torch; print('vllm', vllm.__version__, 'torch', torch.__version__, 'cuda', torch.version.cuda, torch.cuda.get_device_name(0))"
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
for m in $MODELS; do hf download "$m" --quiet >/dev/null && echo "downloaded $m"; done
df -h "$WORK" | tail -1
