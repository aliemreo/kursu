#!/bin/bash
# v7 S4 annotation on one H200: pilot of two annotators, gate, full pass (scripts/v7/uhem/job.sh).
# Billing: the whole node, 384 core-hours per hour of elapsed time; -t is the hard cap on the cost.
# Submit from the login node:  sbatch -A <account> /ari/users/$USER/kursu-v7/code/s4.sbatch
#SBATCH -J kursu-s4
#SBATCH -p h200q
#SBATCH -N 1
#SBATCH -n 8
#SBATCH -t 06:00:00
#SBATCH -o /ari/users/%u/kursu-v7/logs/%x-%j.out
export BASE=/ari/users/$USER/kursu-v7 MARGIN_MIN=15
bash "$BASE/code/job.sh"
