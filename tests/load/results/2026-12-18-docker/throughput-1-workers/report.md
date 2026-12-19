# Load test: throughput-1-workers

- **Measured:** 2026-12-18T17:17:54+03:00, 3 run(s) per load, 90 s each, first 50.0 s left out; a turn written in 8–20 s; browsing players wait 0.1–0.5 s between pages; players started: 5.0 a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 1 worker(s), backend capped at 4 CPUs, database at 2; throughput test; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 50 | 0 | login | 3 | 150 | 1.2 | 150 | 263 | 320 (299–331) | 324 | 0 | 0 |
| browse | 50 | 0 | ordinary | 3 | 19083 | 159.2 | 19083 | 6 | 18 (18–21) | 30 | 0 | 0 |
| browse | 100 | 0 | login | 3 | 300 | 2.5 | 300 | 260 | 336 (324–337) | 340 | 0 | 0 |
| browse | 100 | 0 | ordinary | 3 | 36482 | 306.9 | 36482 | 14 | 56 (50–104) | 86 | 0 | 0 |
| browse | 200 | 0 | login | 3 | 585 | 5.0 | 585 | 279 | 483 (466–789) | 1795 | 0 | 0 |
| browse | 200 | 0 | ordinary | 3 | 18327 | 63.7 | 18327 | 252 | 30395 (456–30782) ✗ | 30497 | 166 | 0 |
