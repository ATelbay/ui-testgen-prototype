"""Figure of iteration 2: share of generations per method that gave a passing test, a correct test
(blind audit) and a test that detects the seeded defect (Russian labels).

    python analysis/iter2_figure.py [--set all|held_out]   # needs matplotlib

Reads results/iter2/analysis/per_generation.csv (analysis/iter2_metrics.py) and writes
results/iter2/analysis/fig_iter2_<set>_ru.png/.pdf. All three series use the generations of the
method as denominator, so they are comparable; series are also hatched for grayscale print.
"""
import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "iter2" / "analysis" / "per_generation.csv"
LABELS = {"A": "A — агент", "C1": "C1 — итерация 1", "B2": "B2 — итерация 2\nбез проверок",
          "C2": "C2 — итерация 2"}
METHODS = ["A", "C1", "B2", "C2"]
SERIES = (("passed", "SPR по JUnit", "#257de0", None),
          ("correct", "Корректный тест (аудит)", "#f47230", "//"),
          ("detected", "Дефект обнаружен", "#15803d", ".."))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--set", default="all", choices=("all", "held_out", "pilot"))
    args = parser.parse_args(argv)
    rows = [r for r in csv.DictReader(SRC.open(encoding="utf-8"))
            if args.set == "all" or r["set"] == args.set]
    values = {}
    for m in METHODS:
        items = [r for r in rows if r["method"] == m]
        n = len(items)
        planned = sum(int(r["planned"]) for r in items)
        values[m] = {
            "n": n,
            "passed": 100.0 * sum(int(r["passes"]) for r in items) / planned if planned else 0.0,
            "correct": 100.0 * sum(r["audit_ok"] == "True" for r in items) / n if n else 0.0,
            "detected": 100.0 * sum(r["fd_detected"] == "True" for r in items) / n if n else 0.0,
        }
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.6, 3.6), dpi=200)
    width = 0.26
    for k, (field, label, color, hatch) in enumerate(SERIES):
        xs = [i + (k - 1) * (width + 0.015) for i in range(len(METHODS))]
        vals = [values[m][field] for m in METHODS]
        bars = ax.bar(xs, vals, width, label=label, color=color, hatch=hatch,
                      edgecolor="white", linewidth=0.8, zorder=2)
        for bar, value in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, value + 1.5, "{:.0f}".format(value),
                    ha="center", va="bottom", fontsize=8, color="#222222")
    ax.set_xticks(range(len(METHODS)))
    ax.set_xticklabels(["{}\n(n = {})".format(LABELS[m], values[m]["n"]) for m in METHODS], fontsize=9)
    ax.set_ylim(0, 112)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("% генераций (SPR — % запусков)")
    ax.grid(axis="y", color="#dddddd", linewidth=0.6, zorder=0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color("#999999")
    ax.spines["bottom"].set_color("#999999")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=3, fontsize=9)
    fig.tight_layout()
    out = ROOT / "results" / "iter2" / "analysis" / "fig_iter2_{}_ru".format(args.set)
    for ext in ("png", "pdf"):
        fig.savefig("{}.{}".format(out, ext))
    print("written", out, {m: {k: round(v, 1) for k, v in values[m].items()} for m in METHODS})


if __name__ == "__main__":
    main()
