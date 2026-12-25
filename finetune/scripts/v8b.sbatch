#!/bin/bash
# v8, second job (approved 2026-11-15 23:10): base-model candidates + every judge item for 1,000 extra training
# prompts (data/prompts_train2.jsonl). Same job script as v8.sbatch, SPLITS=train2.
# Billing: the whole node, 384 core-hours per hour of elapsed time; -t is the hard cap (45 min = 288 core-hours).
# Submit from the login node:  sbatch -A <account> /ari/users/$USER/kursu-v8/code/v8b.sbatch
#SBATCH -J kursu-v8b
#SBATCH -p h200q
#SBATCH -N 1
#SBATCH -n 8
#SBATCH -t 00:45:00
#SBATCH -o /ari/users/%u/kursu-v8/logs/%x-%j.out
export BASE=/ari/users/$USER/kursu-v8 SPLITS=train2
bash "$BASE/code/v8_uhem_job.sh"
