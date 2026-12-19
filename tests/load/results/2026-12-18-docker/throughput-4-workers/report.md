# Load test: throughput-4-workers

- **Measured:** 2026-12-18T17:45:42+03:00, 3 run(s) per load, 90 s each, first 50.0 s left out; a turn written in 8–20 s; browsing players wait 0.1–0.5 s between pages; players started: 5.0 a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 4 worker(s), backend capped at 4 CPUs, database at 2; throughput test; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 50 | 0 | login | 3 | 150 | 1.2 | 150 | 223 | 275 (246–296) | 278 | 0 | 0 |
| browse | 50 | 0 | ordinary | 3 | 19124 | 159.6 | 19124 | 5 | 10 (10–11) | 15 | 0 | 0 |
| browse | 100 | 0 | login | 3 | 300 | 2.5 | 300 | 249 | 327 (314–330) | 358 | 0 | 0 |
| browse | 100 | 0 | ordinary | 3 | 38505 | 320.8 | 38505 | 6 | 16 (15–16) | 24 | 0 | 0 |
| browse | 200 | 0 | login | 3 | 600 | 5.0 | 600 | 302 | 399 (398–404) | 435 | 0 | 0 |
| browse | 200 | 0 | ordinary | 3 | 74472 | 620.9 | 74472 | 9 | 61 (50–74) | 103 | 0 | 0 |
