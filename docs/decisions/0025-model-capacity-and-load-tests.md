# 0025: A bound on requests that wait for a model, and load tests that show it

- **Status:** proposed
- **Date:** 2026-12-17, load tests on PostgreSQL and several workers 2026-12-18
- **Changes:** ADR 0009 (streamed opponent reply), ADR 0005 (evaluation); contract 0.11.0

## Context

The project has to show that the system scales. NFR-11 sets the measurable part: requests that
call no model answer within 1 s at the 95th percentile on staging, and requests that wait for
the opponent or the judge show progress and end with a clear message. The model budget is
small, so the tests cannot call a paid model at scale.

The backend runs synchronous endpoints in AnyIO's worker threads (40 by default). A request
that waits for a model holds its thread as long as the model takes: up to 90 s for the opponent
and 100 s for the judge. In a first load test (mock models with model-like delays, 25 players
browsing while more and more debate), ordinary p95 was 36-98 ms with up to 40 debating players,
and 65 s with most requests failing at 80 and 120: the streams held every thread, waiting
requests held their database connections, and the pool's 15 connections ran out.

## Decision

**A gate per kind of model call** (`app/capacity.py`): opponent, judge, study-room answers.

- At most `AI_MAX_CONCURRENT` calls (default 8, also the size of the kind's worker pool) pass at
  once; up to `AI_MAX_WAITING` more (8) wait at most `AI_QUEUE_WAIT_SECONDS` (10). Any other
  request is answered at once with **503 `SERVER_BUSY`** and `Retry-After`.
- The gate is entered after the endpoint has ended its transaction, so a busy answer changes
  nothing: a turn sent with it is stored, and a session waiting for evaluation still waits. The
  stream takes its permit before it starts and gives it back when it ends or is never started.
- `REQUEST_THREADS` (default 100) is more than the gates can hold (3 x 16), so a request that
  calls no model always finds a thread. A try that times out before its call started is
  cancelled.

**Load tests** in `tests/load/` (Locust) with the mock models and delays (`MOCK_*`). They refuse
to run unless `/health` reports both providers as `mock` (`opponent_provider`,
`judge_provider`), and report ordinary requests against the 1 s target, model requests by the
time of the served ones, and busy answers apart.

**Found by the load tests, and fixed:**

- **Logins held a connection while hashing.** Login checked the password (Argon2, slow on
  purpose) inside its transaction; 200 logins within 10 s emptied the pool and every request
  failed for 30 s. Login and registration now end their transaction first, and hashing has its
  own gate: `PASSWORD_HASH_CONCURRENCY` (2, about half the cores, so the other requests keep
  some CPU), `PASSWORD_HASH_MAX_WAITING` (64) waiting, any more answered busy at once.
- **Every request held a connection while it waited.** Authentication kept its read open for the
  whole request, so a request waiting for a thread or the CPU held a connection. It now ends its
  read at once, and a request waits at most `DATABASE_POOL_TIMEOUT_SECONDS` (5) for a connection.
- **A clock set back rejected fresh tokens.** Docker's virtual machine set its clock back by up to
  2.4 s, and PyJWT refuses a token "issued" in the future (401 right after login). Nothing uses
  "issued at", so it is no longer checked; expiry still is.
- The study-room answer ended its transaction only after the model's answer; now before it.

## Consequences

The numbers are in `tests/load/results/2026-12-18-docker/SUMMARY.md`; in short (laptop, Docker,
PostgreSQL, 3 runs per load):

- **Model waits no longer slow the rest.** With 120 debating players, ordinary p95 is 52 ms with
  no failures (65 s before). The opponent serves 8 replies at once and answers the rest busy.
  One process lets about `AI_MAX_CONCURRENT x (writing + reply) / reply` players debate at once
  without a busy answer: 8 x 19.4 / 5.4, about 30, with turns written in 8-20 s. A wider gate
  helps only as far as the model's server answers in parallel: the model's throughput, and the
  budget, are the real limit.
- **Workers scale ordinary requests.** One worker serves about 300 requests a second; two served
  584 at p95 94 ms. The backend keeps no state between requests, so workers or servers add up
  until the CPU or the database's connections run out: workers x (`DATABASE_POOL_SIZE` +
  `DATABASE_MAX_OVERFLOW`, default 5 + 10) must stay within the database's limit. The gates are
  per worker, so their bounds add up too.
- **Logins.** One worker serves 200 logins within 10 s (ordinary p95 16 ms, no failures; 1.37 s
  and 83 failures before); at 400 it runs out of connections, and two workers serve them (p95
  19 ms, no failures).
- **Not shown yet:** staging, where NFR-11 is defined (1 OCPU, Neon); the model delays, which are
  assumptions until calibrated from real games (`tests/load/README.md`); a load generator on
  another machine. The results depend on clients waiting after a busy answer, as the page does
  with its "try again" button: players who start over at once made ordinary p95 reach 2.65 s.
- Under overload, players see "Salon şu anda çok kalabalık…" and try again instead of waiting a
  minute. Contract 0.11.0 adds `SERVER_BUSY` and the two `/health` fields.

## Alternatives considered

- **An async rewrite of the model calls.** Removes the thread limit, but rewrites the engine and
  every adapter late in the project, and the model's throughput would still be the bound.
- **A job queue (Redis, Celery) with polling.** The standard design for long jobs at scale, but a
  new service on one small VM and a new client flow; out of proportion here.
- **Per-player rate limits only.** Protect against one player, not against many honest ones.
- **Uvicorn's `--limit-concurrency`** to turn away overload. It counts open connections, idle
  ones included, so with 400 players connected it turned away a third of the requests on an
  idle server.
