# Load test: login-storm-2-workers

- **Measured:** 2026-12-18T19:04:44+03:00, 3 run(s) per load, 75 s each, first 25.0 s left out; a turn written in 8–20 s; browsing players wait 1–3 s between pages; players started: all players within 10 s a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 2 workers, backend capped at 4 CPUs, database at 2; all fixes, PASSWORD_HASH_CONCURRENCY=2, PASSWORD_HASH_MAX_WAITING=64, DATABASE_POOL_TIMEOUT_SECONDS=5; players retry a busy login after Retry-After; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 400 | 0 | login | 3 | 1572 | 10.5 | 1200 | 6697 | 9145 (9083–9182) | 15177 | 0 | 372 |
| browse | 400 | 0 | ordinary | 3 | 29490 | 196.3 | 29490 | 6 | 19 (18–24) | 34 | 0 | 0 |
