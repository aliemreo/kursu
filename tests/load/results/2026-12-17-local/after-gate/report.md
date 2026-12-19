# Load test: after-gate

- **Measured:** 2026-12-17, 1 run(s) per load, 90 s each, first 20 s left out; a turn written in [1, 3] s.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** uvicorn on Windows, 1 worker, SQLite file; gate, 100 threads; debaters retry after Retry-After; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 SERVER_BUSY by the gate; the times of model rows are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mixed | 25 | 0 | model: evaluation | 1 | 20 | 0.3 | 20 | 16042 | 25656 | 25656 | 0 | 0 |
| mixed | 25 | 0 | model: opponent stream | 1 | 60 | 0.9 | 60 | 5430 | 7541 | 8837 | 0 | 0 |
| mixed | 25 | 0 | ordinary | 1 | 534 | 7.6 | 534 | 9 | 26 | 36 | 0 | 0 |
| mixed | 25 | 20 | model: evaluation | 1 | 28 | 0.4 | 25 | 16089 | 23843 | 25824 | 0 | 3 |
| mixed | 25 | 20 | model: opponent stream | 1 | 94 | 1.3 | 88 | 6797 | 11018 | 11988 | 0 | 6 |
| mixed | 25 | 20 | ordinary | 1 | 952 | 13.6 | 952 | 11 | 37 | 59 | 0 | 0 |
| mixed | 25 | 40 | model: evaluation | 1 | 23 | 0.3 | 23 | 19230 | 25176 | 25514 | 0 | 0 |
| mixed | 25 | 40 | model: opponent stream | 1 | 222 | 3.2 | 101 | 11060 | 12622 | 12859 | 0 | 121 |
| mixed | 25 | 40 | ordinary | 1 | 972 | 13.9 | 972 | 12 | 40 | 59 | 0 | 0 |
| mixed | 25 | 80 | model: evaluation | 1 | 12 | 0.2 | 12 | 16061 | 18693 | 18693 | 0 | 0 |
| mixed | 25 | 80 | model: opponent stream | 1 | 581 | 8.3 | 105 | 10667 | 12299 | 13004 | 0 | 476 |
| mixed | 25 | 80 | ordinary | 1 | 950 | 13.6 | 950 | 11 | 38 | 58 | 0 | 0 |
| mixed | 25 | 120 | model: evaluation | 1 | 8 | 0.1 | 8 | 16064 | 16074 | 16074 | 0 | 0 |
| mixed | 25 | 120 | model: opponent stream | 1 | 941 | 13.4 | 106 | 10782 | 12612 | 13182 | 0 | 835 |
| mixed | 25 | 120 | ordinary | 1 | 945 | 13.5 | 945 | 15 | 52 | 128 | 0 | 0 |
