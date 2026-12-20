#!/usr/bin/env bash
# Deploys one commit to the staging server (WBS-6.2, UC-12). Runs on the server: the deploy
# workflow copies this file from the commit it deploys and runs it over SSH.
# By hand on the server:  bash ~/kursu/deploy/deploy.sh <commit or branch, e.g. main>
set -euo pipefail

REF="${1:?usage: deploy.sh <commit or branch>}"
APP_DIR="${APP_DIR:-$HOME/kursu}"
# The public name (the certificate is for it), but always asked of this server itself.
DOMAIN="kursu.duckdns.org"
HEALTH_URL="https://$DOMAIN/api/health"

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
# The first start also waits for the certificate.
for _ in $(seq 1 60); do
  if body=$(curl -fsS --max-time 5 --resolve "$DOMAIN:443:127.0.0.1" "$HEALTH_URL" 2> /dev/null); then
    echo "$body"
    if echo "$body" | jq -e '.status == "ok"' > /dev/null; then
      docker image prune -f > /dev/null
      echo "== Staging runs $(git rev-parse --short HEAD)"
      exit 0
    fi
  fi
  sleep 2
done

echo "Health check failed after 60 tries." >&2
compose ps
compose logs --tail 100 backend frontend caddy
exit 1
