"""BB-41 (UC-01 E1): register while the database cannot be reached.

usage: python bb41.py BUILD_DIR WORK_DIR   (with the backend's virtual environment)
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import httpx

build, work = Path(sys.argv[1]), Path(sys.argv[2])
env = os.environ | {
    "KURSU_SETTINGS_FILE": "",
    "APP_ENV": "development",
    "PYTHONPATH": str(build / "backend"),
    "DATABASE_URL": "postgresql+psycopg://127.0.0.1:1/none",
    "DATABASE_POOL_TIMEOUT_SECONDS": "3",
    "PYTHONIOENCODING": "utf-8",
}
log = work / "bb41.log"
p = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8768"],
    cwd=build / "backend",
    env=env,
    stdout=log.open("wb"),
    stderr=subprocess.STDOUT,
)
try:
    c = httpx.Client(base_url="http://127.0.0.1:8768/api/v1", timeout=30)
    for _ in range(80):
        try:
            c.get("/health")
            break
        except httpx.TransportError:
            time.sleep(0.25)
    s = time.monotonic()
    r = c.post(
        "/auth/register",
        json={"email": "nodb@example.com", "username": "nodb", "password": "a" * 6 + "1"},
    )
    out = {
        "status": r.status_code,
        "body": r.text[:200],
        "seconds": round(time.monotonic() - s, 1),
        "health": c.get("/health").json()["status"],
        "mail_logged": "verify-email" in log.read_text("utf-8", errors="replace"),
    }
finally:
    p.terminate()
(work / "bb41.json").write_text(json.dumps(out, indent=1), "utf-8")
print(out)
