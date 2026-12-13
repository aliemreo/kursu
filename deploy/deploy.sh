#!/usr/bin/env bash
# Deploys one commit to the staging server (WBS-6.2, UC-12). Runs on the server: the deploy
# workflow copies this file from the commit it deploys and runs it over SSH.
# By hand on the server:  bash ~/kursu/deploy/deploy.sh <commit or branch, e.g. main>
set -euo pipefail

REF="${1:?usage: deploy.sh <commit or branch>}"
APP_DIR="${APP_DIR:-$HOME/kursu}"
HEALTH_URL="${HEALTH_URL:-http://localhost/api/health}"

cd "$APP_DIR"
compose() { docker compose -f docker-compose.yml -f docker-compose.staging.yml "$@"; }

if [ ! -f backend/.env ]; then
  echo "backend/.env is missing: run deploy/setup-server.sh and fill it in (docs/staging.md)." >&2
  exit 1
fi

echo "== Code: $REF"
git fetch --quiet origin
if git rev-parse --verify --quiet "origin/$REF" > /dev/null; then
  git checkout --quiet --detach "origin/$REF"
else
  git checkout --quiet --detach "$REF"
fi
git log -1 --format='%h %s'

echo "== Build"
compose build

echo "== Database migrations"
compose run --rm --no-deps -T backend alembic upgrade head < /dev/null

echo "== Start"
compose up -d --remove-orphans

echo "== Health check: $HEALTH_URL"
for _ in $(seq 1 30); do
  if body=$(curl -fsS "$HEALTH_URL" 2> /dev/null); then
    echo "$body"
    if echo "$body" | jq -e '.status == "ok"' > /dev/null; then
      docker image prune -f > /dev/null
      echo "== Staging runs $(git rev-parse --short HEAD)"
      exit 0
    fi
  fi
  sleep 2
done

echo "Health check failed within 60 s." >&2
compose ps
compose logs --tail 100 backend frontend
exit 1
