# Load tests on the staging stack: summary (WBS-6.1, NFR-11, ADR 0025)

## Question

NFR-11: requests that call no language model answer within 1 s at the 95th percentile; requests
that wait for the opponent or the judge show progress and end with a clear message. The tests
ask whether that holds as players grow, how capacity grows with backend workers, and how the
system behaves past its capacity.

## Method

- **System under test:** the staging backend image in Docker, PostgreSQL 16 (in memory, empty per
  run), the mock opponent and judge with model-like delays (first word 0.7 s, a reply in about
  5 s, 8 s per judge stage). No paid model is called: the test refuses to start unless
  `/health` reports both providers as `mock`.
- **Load:** Locust virtual players (`tests/load/locustfile.py`) on the same laptop, on other
  cores than the backend (backend capped at 4 CPUs, database at 2). Each player logs in once.
  *Browsing* players open the game list, the leaderboard, the topics and their profile, with
  1-3 s between pages; *impatient* players wait 0.1-0.5 s and stand for several real ones.
- **Measurement:** every request logged; 3 runs per load; a run lasts 75-90 s and its first
  25-50 s (the logins) are left out unless stated. p95 is the median of the 3 runs, with the
  lowest and highest in brackets. `ordinary` = every request that calls no model.
- **Machine:** Intel Core Ultra 9 185H (16 cores / 22 threads), 32 GB, Windows 11; Docker
  Engine 29.9 in Docker Desktop (WSL2). Each run's `report.md` starts with its setup.

## Results

### 1. Players browsing at a normal pace, one worker (`browse-1-worker`)

| Players | Requests/s | Ordinary p95 | Failed |
|---|---|---|---|
| 25 | 12 | 8 ms (8-9) | 0 |
| 50 | 25 | 9 ms (9-10) | 0 |
| 100 | 49 | 11 ms (11-11) | 0 |

At 200 and 400 the players' logins (all within 10 s) stalled this version of the server: see 3.

### 2. Scale-out: impatient players, 1, 2 and 4 workers (`throughput-*`, `charts/scale-out`)

Players were started at 5 a second and measured after all had logged in.

| Players | 1 worker | 2 workers | 4 workers |
|---|---|---|---|
| 50 | 159 req/s, p95 18 ms | 160 req/s, p95 12 ms | 160 req/s, p95 10 ms |
| 100 | 307 req/s, p95 56 ms | 319 req/s, p95 20 ms | 321 req/s, p95 16 ms |
| 200 | collapsed: p95 30 s, 166 failed | 584 req/s, p95 94 ms | 621 req/s, p95 61 ms |

One worker serves about 300 ordinary requests a second; a second worker doubles that within
NFR-11. At 200 players the 4-worker figure is all the load Locust made, not the server's limit.
The single worker's collapse came from requests holding a database connection while they waited
(finding C below), fixed after these runs.

### 3. A burst of logins (`login-storm-*`, `charts/login-storm`)

Every player starts within 10 s (40 logins a second at 400): far more than a class logging in.
Ordinary p95 is over the served requests; a player told "busy" at login tries again after the
Retry-After, as a person would (in `final` and `2-workers`).

| Step | 200 players | 400 players |
|---|---|---|
| Before, 1 worker (`browse-1-worker`) | ordinary p95 1.37 s, 83 failed | stalled, p95 58 s |
| A: no connection held while hashing (`first-fix`) | p95 15 ms, 0 failed | stalled, p95 64 s |
| C: authentication releases its connection (`after-fix`) | p95 16 ms, 0 failed | 95 failed after 30 s |
| Final settings, 1 worker (`final`) | all logged in (login p95 0.84 s); p95 16 ms, 0 of 14,735 failed | 2 of 3 runs ran out of connections: p95 23 s, 1,645 failed |
| Final settings, 2 workers (`2-workers`) | - | all 400 logged in (login p95 9.1 s, 372 busy answers retried); p95 19 ms, 0 of 29,490 failed |

One worker serves 200 logins in 10 s; 400 is past its capacity (Argon2 on 2 cores leaves too
little CPU for the rest, and requests run out of connections). A second worker serves 400.

### 4. Players waiting for the model (`../2026-12-17-local`, SQLite, one worker)

| Debating players (+25 browsing) | Ordinary p95, before the gate | After |
|---|---|---|
| 40 | 98 ms | 40 ms |
| 80 | 65 s, 7 of 12 failed | 38 ms, 0 of 950 failed |
| 120 | 65 s, 25 of 39 failed | 52 ms, 0 of 945 failed |

The opponent serves 8 replies at once (about 1.5 a second at 5.4 s each) and answers the rest
busy. With players writing a turn in 8-20 s, one process lets about 30 debate at once before
anyone is told to wait.

## Findings fixed during the tests

- **A. Login held a database connection while Argon2 ran.** 200 logins in 10 s emptied the pool;
  everyone failed for 30 s. Fixed in login and registration.
- **B. A clock set back rejected fresh tokens** (Docker's VM stepped back up to 2.4 s): 2
  requests got 401 right after logging in. The "issued at" check is gone; expiry is checked.
- **C. Every request held its connection while waiting** for a thread or the CPU, so an
  overloaded worker collapsed after the pool's 30 s timeout. Authentication now releases it at
  once; a request waits at most 5 s for a connection; password hashing has its own gate (2 at
  once, 64 waiting, any more answered busy at once).
- **D. Requests waiting for the model took every thread** (section 4): the model gates.

## What these results do not show

- They are not staging. NFR-11 is defined on staging (1 OCPU, PostgreSQL on Neon): that run is
  still to do (`tests/load/README.md`, "Running on staging").
- The model delays are assumptions until calibrated from real games (`tests/load/README.md`).
- Locust ran on the same laptop as the server (on other cores). The laptop's sleep interrupted
  one series; it was set aside and measured again.
- The scale-out runs (2) and the 1-worker browsing runs (1) predate fix C; the login-storm runs
  (3) after `first-fix` include it.
- Uvicorn's `--limit-concurrency` was tried for turning away overload and dropped: it counts open
  connections, so 400 connected players were turned away a third of the time on an idle server.
