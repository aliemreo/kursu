# Load test: before-gate

- **Measured:** 2026-12-17, 1 run(s) per load, 90 s each, first 20 s left out; a turn written in [1, 3] s.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** uvicorn on Windows, 1 worker, SQLite file; before the gate (40 threads); version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 SERVER_BUSY by the gate; the times of model rows are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mixed | 25 | 0 | model: evaluation | 1 | 15 | 0.2 | 15 | 18436 | 21118 | 21118 | 0 | 0 |
| mixed | 25 | 0 | model: opponent stream | 1 | 58 | 0.8 | 58 | 6334 | 8520 | 9172 | 0 | 0 |
| mixed | 25 | 0 | ordinary | 1 | 506 | 7.2 | 506 | 13 | 36 | 52 | 0 | 0 |
| mixed | 25 | 20 | model: evaluation | 1 | 20 | 0.3 | 20 | 28225 | 31927 | 31927 | 0 | 0 |
| mixed | 25 | 20 | model: opponent stream | 1 | 75 | 1.1 | 75 | 10701 | 14400 | 15981 | 0 | 0 |
| mixed | 25 | 20 | ordinary | 1 | 932 | 13.3 | 932 | 12 | 38 | 78 | 0 | 0 |
| mixed | 25 | 40 | model: evaluation | 1 | 7 | 0.1 | 7 | 20388 | 24982 | 24982 | 0 | 0 |
| mixed | 25 | 40 | model: opponent stream | 1 | 102 | 1.5 | 102 | 25495 | 27335 | 27862 | 0 | 0 |
| mixed | 25 | 40 | ordinary | 1 | 924 | 13.2 | 924 | 15 | 98 | 137 | 0 | 0 |
| mixed | 25 | 80 | ordinary | 1 | 12 | 0.2 | 12 | 35120 | 64884 ✗ | 64884 | 7 | 0 |
| mixed | 25 | 120 | model: opponent stream | 1 | 2 | 0.0 | 2 | 30775 | 30775 | 30775 | 2 | 0 |
| mixed | 25 | 120 | ordinary | 1 | 39 | 0.6 | 39 | 39491 | 64726 ✗ | 65802 | 25 | 0 |
