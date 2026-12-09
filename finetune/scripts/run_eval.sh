#!/usr/bin/env bash
# Step 5: run evaluation phases in order, logging to outputs/eval[_<tag>]/<phase>.log. Stops at the first failure.
# generate is resumable: rerunning continues where it stopped.
# Usage (from WSL): bash scripts/run_eval.sh <phase>[,<phase>...] [--rep 1.1 --tag rep1.1]
#   e.g. bash scripts/run_eval.sh generate        (original run, no penalty)
#        bash scripts/run_eval.sh generate,checks --rep 1.1 --tag rep1.1
# (comma-separated so no quotes are needed when called through PowerShell and wsl.exe)
set -u
cd "$(dirname "$0")/.."
PHASES=${1//,/ }; shift
TAG=""
args=("$@")
for ((i = 0; i < ${#args[@]}; i++)); do [ "${args[$i]}" = "--tag" ] && TAG="_${args[$((i + 1))]}"; done
LOGDIR="outputs/eval${TAG}"
mkdir -p "$LOGDIR"
for phase in $PHASES; do
  echo "=== $phase start $(date '+%F %T') args: $*" >> "$LOGDIR/$phase.log"
  ~/venvs/kursu/bin/python -u -I scripts/05_eval.py --phase "$phase" "$@" >> "$LOGDIR/$phase.log" 2>&1
  code=$?
  echo "=== $phase exit $code $(date '+%F %T')" >> "$LOGDIR/$phase.log"
  [ $code -ne 0 ] && exit $code
done
exit 0
