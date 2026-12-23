"""AT-14: browsing visitors on staging, only public pages that call no model.

The pages and the pause of 1-3 s are those of Browser in tests/load/locustfile.py. Stops by
itself when the site gets slow or fails.
usage: python staging_load.py OUT.json [PLAYERS ...]
"""

import json
import random
import sys
import threading
import time

import httpx

SITE = "https://kursu.duckdns.org/api"
PATHS = ["/leaderboard", "/leaderboard", "/topics", "/game-config", "/research/overview"]
SECONDS, WARM_UP = 25, 5
stop = threading.Event()


def pct(v, p):
    return sorted(v)[min(len(v) - 1, int(len(v) * p / 100))]


def visitor(rows, started):
    with httpx.Client(timeout=15) as c:
        time.sleep(random.uniform(0, 3))
        while not stop.is_set() and time.monotonic() - started < SECONDS:
            path, t = random.choice(PATHS), time.monotonic()
            try:
                status = c.get(SITE + path).status_code
            except httpx.HTTPError:
                status = 0
            rows.append((t - started, path, (time.monotonic() - t) * 1000, status))
            time.sleep(random.uniform(1, 3))


out = []
for players in [int(n) for n in sys.argv[2:]] or [10, 25, 50]:
    rows, started = [], time.monotonic()
    ts = [threading.Thread(target=visitor, args=(rows, started)) for _ in range(players)]
    for t in ts:
        t.start()
    while any(t.is_alive() for t in ts):
        time.sleep(1)
        recent = [r for r in list(rows) if r[0] > time.monotonic() - started - 5 and r[0] > WARM_UP]
        if len(recent) >= 10 and (
            sum(r[3] != 200 for r in recent) > len(recent) * 0.05
            or pct([r[2] for r in recent], 95) > 2000
        ):
            stop.set()
    kept = [r for r in rows if r[0] >= WARM_UP]
    ms = [r[2] for r in kept]
    res = {
        "players": players,
        "requests": len(kept),
        "per_second": round(len(kept) / (SECONDS - WARM_UP), 1),
        "p50_ms": round(pct(ms, 50)),
        "p95_ms": round(pct(ms, 95)),
        "max_ms": round(max(ms)),
        "failed": sum(r[3] != 200 for r in kept),
        "stopped_early": stop.is_set(),
    }
    out.append(res)
    print(res, flush=True)
    if stop.is_set():
        break
json.dump(out, open(sys.argv[1], "w"), indent=1)
