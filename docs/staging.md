# Staging: CI/CD and deployment (WBS-6.2)

Staging is the single cloud environment for the demo and for testing (Requirements Spec, NFR notes).
It runs the same Docker Compose setup as local development (NFR-08), on one Oracle Cloud VM.

## How a change reaches staging

1. **Branch and pull request** (CONTRIBUTING.md): one branch per WBS task, reviewed by a teammate.
2. **CI** (`.github/workflows/ci.yml`) runs on every pull request and on main:
   - `secret-scan`: gitleaks over the whole history (NFR-02);
   - `backend`: ruff and pytest, including the OpenAPI contract tests (FR-22), on the mock AI (FR-20);
   - `frontend`: ESLint, type check, Vitest and the production build;
   - `compose-smoke`: builds and starts docker compose and checks `/api/health` through Nginx (FR-21),
     and checks that `docker-compose.staging.yml` is valid.
3. **Merge into main** once CI is green and the pull request is approved.
4. **CD** (`.github/workflows/deploy.yml`) starts when CI passes on main. It copies
   `deploy/deploy.sh` to the server over SSH and runs it with the commit's SHA:
   `git checkout` → `docker compose build` → `alembic upgrade head` → `docker compose up -d` → health check.
   It then checks `https://kursu.duckdns.org/api/health` from outside and writes the answer to the run's summary.

A deployment can also be started by hand: **Actions → Deploy to staging → Run workflow**, with a
branch or commit. Running it with an older commit of main is the rollback. Commits from before HTTPS
serve only `http://`, so the workflow's outside health check fails for them.

Services on the server (`docker-compose.yml` with `docker-compose.staging.yml`):

| Service | Reached at | Notes |
|---|---|---|
| caddy | `https://kursu.duckdns.org/` | HTTPS: gets and renews the Let's Encrypt certificate, redirects `http://`, passes everything to the frontend. |
| frontend (Nginx) | through Caddy | Serves the app; `/api/*` goes to the backend. Built with `VITE_USE_MOCKS=false`. |
| backend (FastAPI) | `/api` through Nginx | Port 8000 listens only on the server's 127.0.0.1 (API docs through an SSH tunnel). |
| kursu-research | only from the backend | Study room search; answers 503 until its data bundle is in `rag/serve`. |

The database is Neon (`DATABASE_URL`); the opponent model runs on Modal and the judge on DeepSeek.
Nothing secret is in the repository: the server's `backend/.env` holds the settings and keys.

## One-time setup

### 1. Server (Oracle Cloud)

- Ubuntu 24.04 VM with a public IPv4 address in a public subnet, and the SSH public key of the
  person setting it up.
- VCN → Security → Default Security List → **Add Ingress Rules**: source `0.0.0.0/0`, TCP,
  destination ports `80` and `443` (22 is there already).
- On duckdns.org, the domain `kursu` points to the server's public IP. If the IP changes, update it there.
  The domain itself is written in `docker-compose.staging.yml`, `deploy/deploy.sh` and `deploy.yml`.
- On the server, as `ubuntu`:

  ```bash
  curl -fsSL https://raw.githubusercontent.com/aliemreo/kursu/main/deploy/setup-server.sh -o setup-server.sh
  bash setup-server.sh
  ```

  It opens ports 80 and 443 in the VM's own iptables (Oracle's images block them even when the
  security list allows them), installs Docker and Compose, adds swap, clones the repository to
  `~/kursu` and creates `~/kursu/backend/.env` from the example. Log out and back in afterwards.

### 2. `backend/.env` on the server

Edit it on the server only (`nano ~/kursu/backend/.env`); it is readable only by `ubuntu` and never
committed. Start from `backend/.env.example`; the staging values:

| Setting | Staging |
|---|---|
| `APP_ENV` | `staging` |
| `DATABASE_URL` | Neon. A separate Neon branch for staging keeps demo games out of development data. |
| `JWT_SECRET` | A new value: `python3 -c "import secrets; print(secrets.token_urlsafe(48))"` |
| `MAIL_BACKEND` | `smtp`, with `SMTP_*` and `MAIL_FROM`. The backend does not start with `console` outside development. |
| `FRONTEND_BASE_URL` | `https://kursu.duckdns.org`, so that the verification and password reset links open staging |
| `OPPONENT_*` | The Modal v8 deployment (see the comments in `backend/.env.example`) |
| `JUDGE_PROVIDER`, `LLM_BASE_URL`, `LLM_API_KEY`, `JUDGE_MODEL` | DeepSeek (ADR 0016) |
| `RESEARCH_PROVIDER`, `RESEARCH_BASE_URL` | `http` and `http://kursu-research:8092` once the bundle is in `rag/serve`; `mock` until then |
| `RESEARCH_ANSWER_*` | DeepSeek (ADR 0013) |

After a change to `.env`, restart: `cd ~/kursu && docker compose -f docker-compose.yml -f docker-compose.staging.yml up -d`.

### 3. GitHub (repository owner)

**Settings → Environments → New environment `staging`**, then in it:

| Kind | Name | Value |
|---|---|---|
| Variable | `STAGING_HOST` | The server's public IP address, used for SSH |
| Variable | `STAGING_USER` | `ubuntu` (the default when unset) |
| Secret | `STAGING_SSH_KEY` | Private key of a key pair used only for deployments |
| Secret | `STAGING_KNOWN_HOSTS` | Output of `ssh-keyscan -t ed25519 <server>`, so that the workflow only talks to this server |

The deployment key, made once on any computer:

```bash
ssh-keygen -t ed25519 -N "" -C "kursu-deploy" -f kursu-deploy
```

Append `kursu-deploy.pub` to `~/.ssh/authorized_keys` on the server, paste `kursu-deploy` into the
`STAGING_SSH_KEY` secret, then delete both files from the computer.

Also under **Settings → Branches**, protect `main`: require a pull request, one approval and the CI
checks `secret-scan`, `backend`, `frontend` and `compose-smoke` (CONTRIBUTING.md).

## Verify a deployment (UC-12)

1. `https://kursu.duckdns.org/api/health` reports `"status": "ok"`, the version and the intended AI provider.
2. The interactive API documentation answers a test request. It is not public; open a tunnel with
   `ssh -L 8000:127.0.0.1:8000 ubuntu@<server>` and go to `http://localhost:8000/docs`.
3. Register, verify the email, and play one whole game in the browser: the smoke test.
4. Only then mark staging ready. With `LLM_PROVIDER=mock` the run does not count as AI acceptance (Plan D-04).

## Monitoring (ADR 0026)

- **Admin page:** `https://kursu.duckdns.org/admin`, for the accounts in `ADMIN_EMAILS` in the
  server's `backend/.env` (comma-separated; restart the backend after a change:
  `docker compose -f docker-compose.yml -f docker-compose.staging.yml up -d backend`). It shows
  online and playing players, games, request and model times against NFR-11's 1 s, the gates'
  busy answers, the server's CPU, memory and disk, the database's pool and answer time, and the
  most opened pages and clicked buttons. Request and model numbers cover the last hour and start
  again with every deployment.
- **Logs:** `docker compose -f docker-compose.yml -f docker-compose.staging.yml logs --tail 200 backend`.
  Each container keeps at most 5 files of 10 MB, and a deployment that replaces a container
  removes its logs.
- **Outside the app:** the Oracle Cloud console's instance metrics (CPU, memory, network over
  days) and the Neon console's *Monitoring* page (the database's CPU, memory and connections).

## Troubleshooting

| Symptom | Look at |
|---|---|
| Deploy fails at "Health check" | The workflow prints `docker compose logs`; on the server `docker compose -f docker-compose.yml -f docker-compose.staging.yml logs backend` |
| Backend restarts in a loop | A settings error in `backend/.env` (e.g. `JWT_SECRET`, `MAIL_BACKEND`); it is the first line of the backend's log |
| HTTPS or certificate error | `docker compose -f docker-compose.yml -f docker-compose.staging.yml logs caddy`; the DuckDNS domain must point to the server, and ports 80 and 443 must be open |
| Page does not open from outside | Security list rules for 80/443, and `sudo iptables -L INPUT -n` on the server |
| The page shows "Mock mod" | The frontend was built without the staging overrides: deploy with `deploy/deploy.sh` |
| Study room says the archive is closed | The serve bundle is not in `~/kursu/rag/serve` (rag/README.md) |
