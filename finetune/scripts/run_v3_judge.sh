#!/usr/bin/env bash
# v3 step 1: score all v3 candidate pairs (word overlap >= 1) with the base model as judge. Log: outputs/v3_judge.log
set -u
cd "$(dirname "$0")/.."
~/venvs/kursu/bin/python -u -I scripts/explore/llm_pair_judge.py --all --min-score 1 >> outputs/v3_judge.log 2>&1
