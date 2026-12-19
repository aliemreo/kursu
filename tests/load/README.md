# Load tests (WBS-6.1, NFR-11, ADR 0025)

These tests show how Kürsü behaves as the number of players grows. They answer two questions:

1. **Do requests that call no model stay fast?** NFR-11: the game list, the leaderboard, the
   topics and the other ordinary requests answer within 1 s at the 95th percentile on staging.
2. **Do requests that wait for a model stay bounded?** The opponent and the judge are slow by
   nature (seconds to tens of seconds). At most a fixed number of such requests run at once
   (`AI_MAX_CONCURRENT` per kind, plus a short queue). Past that, the backend answers
   503 `SERVER_BUSY` at once, and every other player is unaffected.

The tests never call a paid model. The backend runs the **mock** opponent and judge with
model-like delays (`MOCK_*` settings), and `locustfile.py` refuses to start unless `/health`
reports `opponent_provider` and `judge_provider` as `mock`. The study room's written answers
are never requested.

## Scenarios

| Scenario | Command | Shows |
|---|---|---|
| Browse | `--scenario browse --users 10 25 50 100 200` | Ordinary requests as browsing players grow |
| Mixed | `--scenario mixed --users 25 --debaters 0 20 40 80 120` | Ordinary requests while more and more players wait for the model; the gate's effect |
| Scale out | Browse or mixed, with `WEB_CONCURRENCY=1`, `2`, `4` | How the knee moves with more backend workers |

`--write MIN MAX` sets how long a debating player takes to write a turn: the default 8-20 s
is a fast real player; `1 3` packs more model calls into a run, as a stress test.

## Running locally

**With Docker (the staging stack; use this for the report).** `docker-compose.load.yml` starts
the staging backend image and a PostgreSQL 16 that lives in memory, with the mocks and their
delays. `BACKEND_CPUS` (default 4) and `DB_CPUS` (default 2) cap the containers, so Locust keeps
cores of its own; `WEB_CONCURRENCY` sets the number of backend workers.

```bash
docker compose -f tests/load/docker-compose.load.yml up -d --build
docker compose -f tests/load/docker-compose.load.yml exec -T -e LOAD_TEST_PASSWORD=<a password with a digit> \
    backend python - create 200 < backend/scripts/load_users.py
LOAD_TEST_PASSWORD=<the same> uv run --no-project --with locust --with matplotlib \
    python tests/load/run.py --host http://127.0.0.1:8012 --scenario browse \
    --users 10 25 50 100 200 --repeat 3 --setup "Docker, PostgreSQL 16, 1 worker, 4 CPUs" \
    --out tests/load/results/<name>
docker compose -f tests/load/docker-compose.load.yml down        # the database goes with it
```

For the scale-out curve, run the same load once per worker count, each into its own directory
(`WEB_CONCURRENCY=2 docker compose ... up -d backend`, then `--setup "... 2 workers"`), and chart
them together with `--compare <dir> <dir> ... --out <dir>`.

**Without Docker** (quick checks): the backend with the mocks and a throwaway SQLite file.

```bash
cd backend
export KURSU_SETTINGS_FILE= DATABASE_URL=sqlite:///$PWD/../load.sqlite
python -c "from app.db import engine; from app.models import Base; Base.metadata.create_all(engine)"
LOAD_TEST_PASSWORD=<a password with a digit> python scripts/load_users.py create 200
MOCK_OPPONENT_FIRST_SECONDS=0.7 MOCK_OPPONENT_WORD_SECONDS=0.15 MOCK_JUDGE_STAGE_SECONDS=8 \
    uvicorn app.main:app --port 8011 --log-level warning
```

**The runner.** Each load is run `--repeat` times (3 for the report), each run `--duration`
seconds (default 90), and the first `--warmup` seconds (default 20) are left out. The report is
`<out>/report.md` with a chart `<out>/p95.png`: with repeats, p95 is the median of the runs with
the lowest and highest in brackets, and the chart shows them as error bars. The machine, the
backend's version and providers, and `--setup` are recorded in `<out>/environment.json` and
printed at the top of the report. `--report-only` rebuilds the report from the logged requests.
Only the reports, `SUMMARY.md` and the comparison charts are committed; the request logs
(`*.csv`), `environment.json` and the per-run charts stay local (`.gitignore`).

## Running on staging

Staging is also the demo environment, so the run has to leave nothing behind.

1. **Mock models only.** In `backend/.env` on the server set `LLM_PROVIDER=mock`, empty
   `OPPONENT_PROVIDER` and `JUDGE_PROVIDER` (or `mock`), `RESEARCH_ANSWER_PROVIDER=off`, and the
   `MOCK_*` delays; then `docker compose -f docker-compose.yml -f docker-compose.staging.yml up
   -d backend`. Check `curl -s http://127.0.0.1:8000/api/v1/health`: both providers `mock`.
2. **Accounts.** `docker compose exec -T -e LOAD_TEST_PASSWORD=... backend python - create 200
   < backend/scripts/load_users.py` (the register endpoint would send 200 emails).
3. **Run** from a laptop through an SSH tunnel to the backend, so the numbers are the server's
   and not the internet's: `ssh -L 8000:127.0.0.1:8000 ubuntu@<server>`, then
   `--host http://127.0.0.1:8000`.
4. **Clean up.** `docker compose exec -T backend python - delete < backend/scripts/load_users.py`
   removes every `loadtest_` player and their games, so none stays on the leaderboard. Put the
   real providers back in `backend/.env` and restart the backend.

## What the numbers mean

- `ordinary`: every request that calls no model, together (NFR-11 applies to this row).
- `model: opponent stream`: the whole opponent reply, read from the stream to its end.
- `model: evaluation`: both judge stages.
- `Busy`: requests answered 503 `SERVER_BUSY` by the gate; they changed nothing and the
  player can retry.
- `login` is not counted: a player logs in once, and the password hash is slow on purpose.

## Calibrating the mock delays

The mock delays stand in for the model. Until they are calibrated they are assumptions: first
word 0.7 s and about 5 s for a reply (the v8 opponent measured 0.4-0.9 s to the first word),
8 s per judge stage. The backend logs one line per opponent try and per judge stage try with its
time and no debate text (`docker compose logs --no-color backend` on staging, after some real
games); set the `MOCK_*` values from their medians and say in the report how many real replies
they come from.

## Results

`results/2026-12-18-docker/` is the main set: the staging stack in Docker (the backend image,
PostgreSQL 16), measured on a laptop with Locust on other cores. `SUMMARY.md` there has the
tables for the test report.

- `browse-1-worker`: players browsing (1-3 s between pages), 25 to 400, one worker, before the
  login fixes; the logins of 200 and 400 players within 10 s stall the server.
- `throughput-1-workers`, `-2-workers`, `-4-workers`: impatient players (0.1-0.5 s between
  pages), 50 to 200, started slowly so the logins are not measured: the scale-out curve.
- `login-storm-first-fix`, `login-storm-after-fix`, `login-storm-final`, `login-storm-2-workers`:
  200 and 400 players logging in within 10 s, after each step of the login fixes; `final` and
  `2-workers` have the final settings, and their players try a busy login again after its
  Retry-After (ADR 0025).
- `charts/scale-out` and `charts/login-storm`: the comparison charts and tables.

`results/2026-12-17-local/`: the first runs, on the laptop with SQLite and one worker:
`before-gate`, `after-gate` (players retry a busy answer after Retry-After),
`after-gate-no-backoff` (a first run where players started a new game instead, on a database not
reset after the run before) and `capacity-realistic-writing` (turns written in 8-20 s, 40-160
debating players); `compare.png` and `compare.md` put the first three side by side.
