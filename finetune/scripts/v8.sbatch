#!/bin/bash
# v8: base-model candidates + every judge item on one H200 (scripts/v8_uhem_job.sh, scripts/v8_uhem.py).
# Billing: the whole node, 384 core-hours per hour of elapsed time; -t is the hard cap on the cost (1 h = 384).
# Submit from the login node:  sbatch -A <account> /ari/users/$USER/kursu-v8/code/v8.sbatch
#SBATCH -J kursu-v8
#SBATCH -p h200q
#SBATCH -N 1
#SBATCH -n 8
#SBATCH -t 01:00:00
#SBATCH -o /ari/users/%u/kursu-v8/logs/%x-%j.out
export BASE=/ari/users/$USER/kursu-v8
bash "$BASE/code/v8_uhem_job.sh"
