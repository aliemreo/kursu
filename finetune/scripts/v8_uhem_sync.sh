#!/bin/bash
# Local (WSL, ssh alias "uhem"): copy the v8 bundle to UHeM (up) or fetch the results and logs (down). No GPU job.
# Build the bundle first: python scripts/v8_uhem_prep.py bundle   (data/processed/v8/uhem/up/)
# Usage: bash scripts/v8_uhem_sync.sh up|down
set -euo pipefail
: "${UHEM_USER:?set UHEM_USER to your UHeM user name}"
R=$(cd "$(dirname "$0")/.." && pwd)/data/processed/v8/uhem
BASE=/ari/users/$UHEM_USER/kursu-v8
OPTS="ssh -o BatchMode=yes -o ConnectTimeout=12"
case "${1:-}" in
  up)
    $OPTS uhem "mkdir -p $BASE/code $BASE/data $BASE/out $BASE/logs"
    rsync -a -e "$OPTS" "$R/up/code/" "uhem:$BASE/code/"
    rsync -a -e "$OPTS" "$R/up/data/" "uhem:$BASE/data/"
    echo "local: $(cd "$R/up" && md5sum code/* data/* | awk '{print $1}' | tr '\n' ' ')"
    echo "UHeM : $($OPTS uhem "cd $BASE && md5sum $(cd "$R/up" && ls code/* data/* | tr '\n' ' ')" | awk '{print $1}' | tr '\n' ' ')"
    $OPTS uhem "du -sh $BASE; du -sh /ari/users/$UHEM_USER"
    ;;
  down)
    mkdir -p "$R/out" "$R/logs"
    rsync -a -e "$OPTS" "uhem:$BASE/out/" "$R/out/"
    rsync -a -e "$OPTS" "uhem:$BASE/logs/" "$R/logs/"
    ls -la "$R/out"
    ;;
  *) echo "usage: $0 up|down"; exit 2 ;;
esac
