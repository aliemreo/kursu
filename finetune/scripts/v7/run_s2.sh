#!/usr/bin/env bash
# v7 S2 on the laptop GPU: embed all windows, then score candidate pairs. Log: outputs/v7_s2.log
# Launch from Windows: powershell -File scripts\background_job.ps1 -WslCommand "bash <WSL path of finetune>/scripts/v7/run_s2.sh" -Name v7_s2
set -euo pipefail
cd "$(dirname "$0")/../.."
source ~/venvs/kursu/bin/activate
export HF_HUB_ENABLE_HF_TRANSFER=1 PYTHONWARNINGS=ignore
LOG=outputs/v7_s2.log
{
  echo "$(date -Is) start"
  nvidia-smi --query-gpu=temperature.gpu,power.draw,memory.used --format=csv,noheader
  python -u scripts/v7/s2_candidates.py embed --bs 128
  nvidia-smi --query-gpu=temperature.gpu,power.draw,memory.used --format=csv,noheader
  python -u scripts/v7/s2_candidates.py pairs
  echo "$(date -Is) done"
} >> "$LOG" 2>&1
