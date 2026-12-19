# Load test: login-storm-first-fix

- **Measured:** 2026-12-18T18:01:02+03:00, 3 run(s) per load, 75 s each, first 25.0 s left out; a turn written in 8–20 s; browsing players wait 1–3 s between pages; players started: all players within 10 s a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 1 worker, backend capped at 4 CPUs, database at 2; first login fix only (no connection held while hashing, at most 4 hashes at once, no cap on waiting logins); version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 200 | 0 | login | 3 | 600 | 4.0 | 600 | 947 | 1667 (1411–1829) | 1834 | 0 | 0 |
| browse | 200 | 0 | ordinary | 3 | 14772 | 98.5 | 14772 | 6 | 15 (14–15) | 20 | 0 | 0 |
| browse | 400 | 0 | login | 1 | 373 | 7.5 | 373 | 35409 | 64354 | 65511 | 62 | 0 |
| browse | 400 | 0 | ordinary | 1 | 134 | 2.7 | 134 | 36563 | 63639 ✗ | 65367 | 79 | 0 |
