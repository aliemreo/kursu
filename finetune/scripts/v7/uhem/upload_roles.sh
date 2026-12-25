#!/bin/bash
# Local (WSL, ssh alias "uhem"): copy the S4b roles bundle to UHeM. No GPU job.
# Build it first: python scripts/v7/s4_prepare.py roles   (data/processed/v7/uhem/up_roles/)
# The speeches, gold files, uv and python from the S4 upload (upload.sh) stay; their md5 is checked here.
set -euo pipefail
: "${UHEM_USER:?set UHEM_USER to your UHeM user name}"
R=$(cd "$(dirname "$0")/../../.." && pwd)/data/processed/v7/uhem
BASE=/ari/users/$UHEM_USER/kursu-v7
SSH="ssh -o BatchMode=yes -o ConnectTimeout=12 uhem"
rsync -a -e "ssh -o BatchMode=yes" "$R/up_roles/code/" "uhem:$BASE/code/"
rsync -a -e "ssh -o BatchMode=yes" "$R/up_roles/data/roles_windows.json" "uhem:$BASE/data/"
echo "local : $(cd "$R/up/data" && md5sum speeches.parquet gold.json gold_speech_sids.json | tr '\n' ' ')"
echo "local : $(cd "$R/up_roles" && md5sum code/* data/roles_windows.json | awk '{print $1}' | tr '\n' ' ')"
$SSH "bash -s" <<REMOTE
cd $BASE
echo "UHeM  : \$(cd data && md5sum speeches.parquet gold.json gold_speech_sids.json | tr '\n' ' ')"
echo "UHeM  : \$(md5sum $(cd "$R/up_roles" && ls code/* | tr '\n' ' ') data/roles_windows.json | awk '{print \$1}' | tr '\n' ' ')"
ls bin/uv python >/dev/null && echo "uv and python present"
du -sh $BASE
REMOTE
