"""Runs a load scenario at several loads and writes the report (WBS-6.1, NFR-11).

    uv run --no-project --with locust --with matplotlib python tests/load/run.py \\
        --host http://127.0.0.1:8000 --scenario browse --users 10 25 50 100 --out <dir> \\
        --repeat 3 --setup "Docker, PostgreSQL 16, 1 worker"
    uv run ... python tests/load/run.py --host ... --scenario mixed --users 25 \\
        --debaters 0 20 40 80 --out <dir>
    uv run ... python tests/load/run.py --report-only --out <dir>
    uv run ... python tests/load/run.py --compare <dir> <dir> ... --out <dir>

Each load (browsing users x debating players) is run --repeat times, each run --duration
seconds; the first --warmup seconds of a run (players logging in, debates starting) are left
out. Every request is logged (locustfile.py, LOAD_LOG), and the report computes exact
percentiles per group: `ordinary` (no model, NFR-11: p95 within 1 s), `model: opponent stream`
and `model: evaluation`. With repeats, a percentile is the median of the runs, with their
lowest and highest value. The machine, the backend's version and providers, and --setup are
recorded in <out>/environment.json and printed at the top of <out>/report.md. See README.md.
"""

import argparse
import csv
import datetime as dt
import json
import os
import platform
import re
import statistics
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
TARGET_MS = 1000  # NFR-11: ordinary requests within 1 s at the 95th percentile
LOG_NAME = re.compile(r"^(?P<scenario>\w+)-u(?P<users>\d+)-d(?P<debaters>\d+)(?:-r(?P<run>\d+))?$")

Load = tuple[str, int, int]  # scenario, browsing users, debating players


# ---------------------------------------------------------------- running


def run(args: argparse.Namespace, users: int, debaters: int, repeat: int) -> Path:
    log = args.out / f"{args.scenario}-u{users:04d}-d{debaters:04d}-r{repeat}.csv"
    classes = ["Browser"] if args.scenario == "browse" else ["Browser", "Debater"]
    total = users + debaters
    env = {
        **os.environ,
        "LOAD_LOG": str(log),
        "LOAD_DEBATERS": str(debaters),
        "LOAD_WRITE_MIN": str(args.write[0]),
        "LOAD_WRITE_MAX": str(args.write[1]),
        "LOAD_THINK_MIN": str(args.think[0]),
        "LOAD_THINK_MAX": str(args.think[1]),
    }
    command = [
        sys.executable, "-m", "locust", "-f", str(HERE / "locustfile.py"), "--headless",
        "--host", args.host, "-u", str(total), "-r", str(spawn_rate(args, total)),
        "-t", f"{args.duration}s", "--only-summary", "--stop-timeout", "5", *classes,
    ]  # fmt: skip
    print(
        f"\n=== {args.scenario}: {users} browsing + {debaters} debating, "
        f"run {repeat} of {args.repeat}",
        flush=True,
    )
    subprocess.run(command, env=env, check=False)
    return log


def spawn_rate(args: argparse.Namespace, total: int) -> float:
    """Virtual players started per second: --spawn-rate, or all of them within 10 s."""
    return args.spawn_rate or max(1, total // 10)


def machine() -> dict[str, object]:
    """The computer the test runs on: the report must say what the numbers were measured on."""
    info: dict[str, object] = {
        "os": platform.platform(),
        "logical_cpus": os.cpu_count(),
        "python": platform.python_version(),
    }
    try:
        if sys.platform == "win32":
            script = (
                "$p = Get-CimInstance Win32_Processor; "
                "$p[0].Name; ($p | Measure-Object NumberOfCores -Sum).Sum; "
                "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
            )
            out = subprocess.run(
                ["powershell", "-NoProfile", "-Command", script],
                capture_output=True, text=True, timeout=30,
            ).stdout.split("\n")  # fmt: skip
            info["cpu"] = out[0].strip()
            info["physical_cores"] = int(out[1])
            info["memory_gb"] = round(int(out[2]) / 2**30, 1)
        elif sys.platform.startswith("linux"):
            cpuinfo = Path("/proc/cpuinfo").read_text()
            info["cpu"] = re.search(r"model name\s*:\s*(.+)", cpuinfo).group(1)
            kb = int(re.search(r"MemTotal:\s*(\d+)", Path("/proc/meminfo").read_text()).group(1))
            info["memory_gb"] = round(kb / 2**20, 1)
    except Exception as exc:  # the report then says less, but the run goes on
        info["machine_error"] = str(exc)
    try:
        import locust

        info["locust"] = locust.__version__
    except ImportError:
        pass
    return info


def record_environment(args: argparse.Namespace) -> None:
    try:
        with urllib.request.urlopen(f"{args.host}/api/v1/health", timeout=10) as response:
            health = json.load(response)
    except Exception as exc:
        health = {"error": str(exc)}
    environment = {
        "date": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "setup": args.setup,
        "host": args.host,
        "backend": health,
        "machine": machine(),
        "scenario": args.scenario,
        "duration_s": args.duration,
        "warmup_s": args.warmup,
        "write_s": args.write,
        "think_s": args.think,
        "spawn_rate": args.spawn_rate or "all players within 10 s",
        "repeat": args.repeat,
    }
    (args.out / "environment.json").write_text(
        json.dumps(environment, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


# ---------------------------------------------------------------- numbers


def percentile(values: list[float], p: float) -> float:
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, round(p / 100 * len(ordered) + 0.5) - 1))
    return ordered[index]


def group(name: str) -> str | None:
    if name.startswith("ordinary"):
        return "ordinary"
    if name.startswith("model"):
        return name
    if name == "login":
        return "login"  # reported apart: slow on purpose, and only once per player
    return None


def summarise(log: Path, warmup: float, duration: float) -> dict[str, dict[str, float]]:
    """The numbers of one run, per group."""
    rows: dict[str, list[tuple[float, int, int]]] = {}
    with log.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            key = group(row["name"])
            # Logins all happen during the warm-up, so they are counted over the whole run.
            if float(row["t"]) < warmup and key != "login":
                continue
            if key:
                rows.setdefault(key, []).append(
                    (float(row["ms"]), int(row["status"]), int(row["failed"]))
                )
    window = max(1.0, duration - warmup)
    out = {}
    for key, items in rows.items():
        # The times of served requests; busy answers (503, a few ms) are counted in their own
        # column, not mixed into the times, and not counted as failed.
        served = [i for i in items if i[1] != 503]
        times = [ms for ms, _, _ in served]
        out[key] = {
            "count": len(items),
            "served": len(served),
            "rps": len(items) / window,
            "p50": percentile(times, 50),
            "p95": percentile(times, 95),
            "p99": percentile(times, 99),
            "failed": sum(f for _, status, f in items if status != 503),
            "busy": sum(1 for _, status, _ in items if status == 503),
        }
    return out


def collect(directory: Path, warmup: float, duration: float) -> dict[Load, list[dict]]:
    """Every run in `directory`, grouped by load."""
    runs: dict[Load, list[dict]] = {}
    for log in sorted(directory.glob("*.csv")):
        match = LOG_NAME.match(log.stem)
        if not match:
            continue
        load = (match["scenario"], int(match["users"]), int(match["debaters"]))
        runs.setdefault(load, []).append(summarise(log, warmup, duration))
    return runs


def aggregate(runs: list[dict]) -> dict[str, dict[str, float]]:
    """The runs of one load together: totals for counts, the median of the runs for rates and
    percentiles, and the lowest and highest p95 of the runs."""
    out = {}
    for key in sorted({k for run in runs for k in run}):
        values = [run[key] for run in runs if key in run]
        p95s = [v["p95"] for v in values if v["p95"] == v["p95"]]  # without NaN
        out[key] = {
            "runs": len(values),
            "count": sum(v["count"] for v in values),
            "served": sum(v["served"] for v in values),
            "rps": statistics.median(v["rps"] for v in values),
            "p50": statistics.median(v["p50"] for v in values),
            "p95": statistics.median(p95s) if p95s else float("nan"),
            "p95_min": min(p95s, default=float("nan")),
            "p95_max": max(p95s, default=float("nan")),
            "p99": statistics.median(v["p99"] for v in values),
            "failed": sum(v["failed"] for v in values),
            "busy": sum(v["busy"] for v in values),
        }
    return out


def ms(value: float) -> str:
    return "–" if value != value else f"{value:.0f}"


def p95_text(g: dict[str, float]) -> str:
    text = ms(g["p95"])
    if g["runs"] > 1:
        text += f" ({ms(g['p95_min'])}–{ms(g['p95_max'])})"
    return text


def environment_lines(directory: Path) -> list[str]:
    path = directory / "environment.json"
    if not path.exists():
        return []
    env = json.loads(path.read_text(encoding="utf-8"))
    m, backend = env.get("machine", {}), env.get("backend", {})
    cores = f"{m.get('physical_cores', '?')} cores / {m.get('logical_cpus', '?')} threads"
    write = env.get("write_s") or ["?", "?"]
    think = env.get("think_s") or [1, 3]
    return [
        f"- **Measured:** {env.get('date')}, {env.get('repeat', 1)} run(s) per load, "
        f"{env.get('duration_s')} s each, first {env.get('warmup_s')} s left out; "
        f"a turn written in {write[0]}–{write[1]} s; "
        f"browsing players wait {think[0]}–{think[1]} s between pages; "
        f"players started: {env.get('spawn_rate', 'all within 10 s')} a second.",
        f"- **Machine:** {m.get('cpu', '?')}, {cores}, {m.get('memory_gb', '?')} GB, "
        f"{m.get('os', '?')}; Locust {m.get('locust', '?')} on the same machine.",
        f"- **Backend:** {env.get('setup') or 'not described'}; version "
        f"{backend.get('version', '?')}, opponent `{backend.get('opponent_provider', '?')}`, "
        f"judge `{backend.get('judge_provider', '?')}`.",
        "",
    ]


# ---------------------------------------------------------------- reports


def x_axis(loads: list[Load]) -> tuple[int, str]:
    """Which number varies: debating players (index 2), or else browsing users (index 1)."""
    if len({load[1] for load in loads}) == 1 and len({load[2] for load in loads}) > 1:
        return 2, f"Debating players (with {loads[0][1]} browsing)"
    return 1, "Browsing users"


def report(args: argparse.Namespace) -> None:
    runs = collect(args.out, args.warmup, args.duration)
    if not runs:
        sys.exit(f"No runs in {args.out}")
    results = {load: aggregate(items) for load, items in sorted(runs.items())}
    lines = [
        f"# Load test: {args.out.name}",
        "",
        *environment_lines(args.out),
        "Times in milliseconds. `ordinary`: requests that call no model "
        f"(NFR-11: p95 within {TARGET_MS} ms). `Busy`: answered 503 at once (a gate, or the "
        "server's own limit); times are those of the served requests. With several runs per load, "
        "p95 is the median of the runs, with the lowest and highest in brackets; requests, "
        "failures and busy answers are totals.",
        "",
        "| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 "
        "| p99 | Failed | Busy |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for (scenario, users, debaters), groups in results.items():
        for key, g in groups.items():
            mark = " ✗" if key == "ordinary" and g["p95"] > TARGET_MS else ""
            lines.append(
                f"| {scenario} | {users} | {debaters} | {key} | {g['runs']} | {g['count']} | "
                f"{g['rps']:.1f} | {g['served']} | {ms(g['p50'])} | {p95_text(g)}{mark} | "
                f"{ms(g['p99'])} | {g['failed']} | {g['busy']} |"
            )
    (args.out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))

    plt = pyplot()
    if plt is None:
        return
    index, label = x_axis(list(results))
    fig, ax = plt.subplots(figsize=(7, 4))
    for key in sorted({k for groups in results.values() for k in groups}):
        plot(ax, [(load[index], g[key]) for load, g in results.items() if key in g], key)
    finish(ax, label, "p95 response time (ms)", args.out.name)
    fig.savefig(args.out / "p95.png", dpi=150)
    print(f"Chart: {args.out / 'p95.png'}")


def compare(args: argparse.Namespace) -> None:
    """One chart and table: ordinary p95 against the load, one line per run directory (for
    example before and after a change, or 1, 2 and 4 workers)."""
    plt = pyplot()
    fig, ax = plt.subplots(figsize=(7, 4)) if plt else (None, None)
    lines = [
        "| Run | Browsing | Debating | Runs | Ordinary req/s | Ordinary p95 (ms) "
        "| Ordinary failed | Model busy |",
        "|---|---|---|---|---|---|---|---|",
    ]
    label = ""
    for directory in args.compare:
        results = {
            load: aggregate(items)
            for load, items in sorted(collect(directory, args.warmup, args.duration).items())
        }
        if not results:
            continue
        index, label = x_axis(list(results))
        points = []
        for (_, users, debaters), groups in results.items():
            ordinary = groups.get("ordinary")
            if ordinary is None:
                continue
            busy = sum(g["busy"] for key, g in groups.items() if key != "ordinary")
            points.append(((users, debaters)[index - 1], ordinary))
            lines.append(
                f"| {directory.name} | {users} | {debaters} | {ordinary['runs']} | "
                f"{ordinary['rps']:.1f} | {p95_text(ordinary)} | "
                f"{ordinary['failed']} of {ordinary['count']} | {busy} |"
            )
        if ax is not None:
            plot(ax, points, directory.name)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    if ax is not None:
        finish(ax, label, "Ordinary requests, p95 (ms)", None)
        fig.savefig(args.out / "compare.png", dpi=150)


def pyplot():
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib is not installed; no chart.")
        return None
    return plt


def plot(ax, points: list[tuple[int, dict]], label: str) -> None:
    """The median p95 per load, with a bar from the lowest to the highest run."""
    points = sorted(points, key=lambda point: point[0])
    xs = [x for x, _ in points]
    ys = [g["p95"] for _, g in points]
    low = [max(0.0, g["p95"] - g["p95_min"]) for _, g in points]
    high = [max(0.0, g["p95_max"] - g["p95"]) for _, g in points]
    ax.errorbar(xs, ys, yerr=[low, high], marker="o", capsize=3, label=label)


def finish(ax, xlabel: str, ylabel: str, title: str | None) -> None:
    ax.axhline(TARGET_MS, color="grey", linestyle="--", linewidth=1, label="NFR-11: 1 s")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_yscale("log")
    if title:
        ax.set_title(title)
    ax.legend(fontsize=8)
    ax.figure.tight_layout()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--host", default="http://127.0.0.1:8000")
    parser.add_argument("--scenario", choices=["browse", "mixed"], default="browse")
    parser.add_argument("--users", type=int, nargs="+", default=[10, 25, 50, 100])
    parser.add_argument(
        "--debaters", type=int, nargs="+", default=[40], help="mixed: players in a debate"
    )
    parser.add_argument("--duration", type=int, default=90)
    parser.add_argument("--warmup", type=float, default=20)
    parser.add_argument("--repeat", type=int, default=1, help="runs per load")
    parser.add_argument(
        "--write", type=float, nargs=2, default=[8, 20], metavar=("MIN", "MAX"),
        help="seconds a debater takes to write a turn",
    )  # fmt: skip
    parser.add_argument(
        "--think", type=float, nargs=2, default=[1, 3], metavar=("MIN", "MAX"),
        help="seconds a browsing player waits between pages (0.1 0.5 for a throughput test)",
    )  # fmt: skip
    parser.add_argument(
        "--spawn-rate", type=float, default=0,
        help="players started per second (default: all within 10 s); with a low rate, set "
        "--warmup past the last login, so the logins are not measured",
    )  # fmt: skip
    parser.add_argument(
        "--setup", default="", help='how the backend runs, e.g. "Docker, PostgreSQL 16, 2 workers"'
    )
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--report-only", action="store_true")
    parser.add_argument(
        "--compare", type=Path, nargs="+", help="run directories to chart together into --out"
    )
    args = parser.parse_args()
    if args.compare:
        compare(args)
        return
    args.out.mkdir(parents=True, exist_ok=True)
    if not args.report_only:
        record_environment(args)
        for debaters in args.debaters if args.scenario == "mixed" else [0]:
            for users in args.users:
                for repeat in range(1, args.repeat + 1):
                    run(args, users, debaters, repeat)
    report(args)


if __name__ == "__main__":
    main()
