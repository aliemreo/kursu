#!/bin/bash
# Local (WSL, ssh alias "uhem"): copy the v7 S4 bundle to UHeM and prepare bin/uv and python/ on the LOGIN node.
# No GPU job. Build the bundle first: python scripts/v7/s4_prepare.py uhem
# Then a dry-run install of requirements-uhem.txt against the cluster's glibc (downloads metadata only).
set -euo pipefail
: "${UHEM_USER:?set UHEM_USER to your UHeM user name}"
UP=$(cd "$(dirname "$0")/../../.." && pwd)/data/processed/v7/uhem/up
BASE=/ari/users/$UHEM_USER/kursu-v7
SSH="ssh -o BatchMode=yes -o ConnectTimeout=12 uhem"
$SSH "mkdir -p $BASE/code $BASE/data $BASE/bin $BASE/logs $BASE/out"
rsync -a -e "ssh -o BatchMode=yes" "$UP/code/" "uhem:$BASE/code/"
rsync -a -e "ssh -o BatchMode=yes" "$UP/data/" "uhem:$BASE/data/"
rsync -a -e "ssh -o BatchMode=yes" "$HOME/.local/bin/uv" "uhem:$BASE/bin/uv"
echo "local speeches.parquet md5: $(md5sum "$UP/data/speeches.parquet" | cut -d' ' -f1)"
$SSH "bash -s" <<REMOTE
set -euo pipefail
cd $BASE
export TMPDIR=$BASE/tmp UV_CACHE_DIR=$BASE/tmp/uvcache UV_PYTHON_INSTALL_DIR=$BASE/python
mkdir -p \$TMPDIR
bin/uv --version
bin/uv python install -q 3.12
echo "python: \$(bin/uv python find 3.12)"
bin/uv venv -q --python 3.12 \$TMPDIR/venv
VIRTUAL_ENV=\$TMPDIR/venv bin/uv pip install --dry-run --only-binary :all: -r code/requirements-uhem.txt 2>&1 | tail -2
rm -rf \$TMPDIR
echo "UHeM speeches.parquet md5: \$(md5sum data/speeches.parquet | cut -d' ' -f1)"
du -sh $BASE
REMOTE
