"""Step 4 report helpers: loss curve PNG and GPU-log summary for a finished run.

Usage: python scripts/plot_train.py [--run outputs/run] [--gpu outputs/gpu.log] [--out reports/train_loss.png]
Prints a JSON summary (loss points, GPU temperature/power, gaps in the GPU log that indicate a standby).
"""
import argparse
import csv
import datetime as dt
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Reference palette (dataviz skill, validated light mode): categorical slots 1-2, surface and text tokens.
BLUE, ORANGE = "#2a78d6", "#eb6834"
SURFACE, TEXT, TEXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"


def load_steps(run):
    train, evals = [], []
    for line in open(Path(run) / "steps.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if "loss" in r:
            train.append((r["step"], r["loss"]))
        if "eval_loss" in r:
            evals.append((r["step"], r["eval_loss"]))
    return train, evals


def plot(train, evals, out, n_val=500):
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    tx, ty = zip(*train)
    ex, ey = zip(*evals)
    ax.plot(tx, ty, color=BLUE, lw=2, label="Training loss (every 10 steps)", solid_capstyle="round")
    ax.plot(ex, ey, color=ORANGE, lw=2, marker="o", ms=8, markeredgecolor=SURFACE, markeredgewidth=2,
            label=f"Validation loss ({n_val} examples)", zorder=3)
    # selective direct labels: the validation points only, skipping a point too close to the previous label
    last_x = None
    for x, y in evals:
        if last_x is not None and x - last_x < 0.06 * ex[-1]:
            continue
        last_x = x
        ax.annotate(f"{y:.3f}", (x, y), textcoords="offset points", xytext=(0, 10), ha="center",
                    fontsize=9, color=TEXT)
    ax.set_xlabel("Optimizer step (16 sequences each)", color=TEXT2)
    ax.set_ylabel("Cross-entropy loss (assistant tokens)", color=TEXT2)
    ax.set_title(f"Qwen3.5-9B QLoRA on ParlaMint-TR: loss over {max(tx[-1], ex[-1])} steps", color=TEXT,
                 loc="left", fontsize=11)
    ax.grid(axis="y", color=GRID, lw=0.8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=TEXT2)
    ax.legend(frameon=False, labelcolor=TEXT, loc="upper right")
    fig.tight_layout()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, facecolor=SURFACE)


def gpu_summary(path, start, end):
    rows = []
    with open(path, encoding="utf-8") as f:
        for r in csv.reader(f):
            try:
                t = dt.datetime.strptime(r[0].strip(), "%Y/%m/%d %H:%M:%S.%f")
            except ValueError:
                continue  # header
            if start <= t <= end:
                rows.append((t, float(r[1]), float(r[2].split()[0]), float(r[3].split()[0])))
    temps = [r[1] for r in rows]
    power = [r[2] for r in rows]
    gaps = [(a[0].strftime("%H:%M"), round((b[0] - a[0]).total_seconds())) for a, b in zip(rows, rows[1:])
            if (b[0] - a[0]).total_seconds() > 150]
    return {"samples": len(rows), "temp_mean": round(sum(temps) / len(temps), 1), "temp_max": max(temps),
            "share_at_or_above_87C": round(sum(t >= 87 for t in temps) / len(temps), 3),
            "power_mean_w": round(sum(power) / len(power), 1), "power_max_w": max(power),
            "memory_max_mib": max(r[3] for r in rows), "gaps_over_150s": gaps}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="outputs/run")
    ap.add_argument("--gpu", default="outputs/gpu.log")
    ap.add_argument("--out", default="reports/train_loss.png")
    ap.add_argument("--start", default="2026-10-21T09:02")
    ap.add_argument("--end", default="2026-10-21T15:21")
    ap.add_argument("--val-n", type=int, default=500, help="validation examples (legend text)")
    a = ap.parse_args()
    train, evals = load_steps(a.run)
    plot(train, evals, a.out, a.val_n)
    summary = {"train_points": len(train), "train_first": train[0], "train_last": train[-1],
               "train_last5_mean": round(sum(y for _, y in train[-5:]) / 5, 4), "evals": evals,
               "gpu": gpu_summary(a.gpu, dt.datetime.fromisoformat(a.start), dt.datetime.fromisoformat(a.end))}
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
