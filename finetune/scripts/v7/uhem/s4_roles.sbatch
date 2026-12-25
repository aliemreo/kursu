#!/bin/bash
# v7 S4b: sentence roles, index-anchored, for the speech windows S6 uses (scripts/v7/uhem/job_roles.sh).
# Billing: the whole node, 384 core-hours per hour of elapsed time; -t is the hard cap on the cost.
# Submit from the login node:  sbatch -A <account> /ari/users/$USER/kursu-v7/code/s4_roles.sbatch
#SBATCH -J kursu-roles
#SBATCH -p h200q
#SBATCH -N 1
#SBATCH -n 8
#SBATCH -t 02:15:00
#SBATCH -o /ari/users/%u/kursu-v7/logs/%x-%j.out
export BASE=/ari/users/$USER/kursu-v7 MARGIN_MIN=10
bash "$BASE/code/job_roles.sh"
