"""Figure of the pilot: SPR by JUnit and SPR after audit for methods A, B, C (Russian labels).

    python analysis/pilot_figure.py   # needs matplotlib (analysis/requirements.txt)

Reads results/pilot/analysis/by_method.csv (pre-registered pilot) and writes
results/pilot/analysis/fig_pilot_spr_ru.png/.pdf. Two series of the same unit on one
axis; the audited series is also hatched so the figure stays readable in grayscale print.
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "pilot" / "analysis" / "by_method.csv"
OUT = ROOT / "results" / "pilot" / "analysis" / "fig_pilot_spr_ru"
LABELS = {"A": "A — кодинг-агент", "B": "B — без проверки", "C": "C — с проверкой"}
SERIES = (("spr_raw_pct", "SPR по JUnit", "#257de0", None),
          ("spr_audited_pct", "SPR с учётом аудита", "#f47230", "//"))


def main():
    rows = {r["method"]: r for r in csv.DictReader(SRC.open(encoding="utf-8"))}
    methods = ["A", "B", "C"]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=200)
    width = 0.36
    for k, (field, label, color, hatch) in enumerate(SERIES):
        xs = [i + (k - 0.5) * (width + 0.02) for i in range(len(methods))]
        values = [float(rows[m][field]) for m in methods]
        bars = ax.bar(xs, values, width, label=label, color=color, hatch=hatch,
                      edgecolor="white", linewidth=0.8, zorder=2)
        for bar, value in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, value + 1.5, "{:.1f}".format(value).replace(".", ","),
                    ha="center", va="bottom", fontsize=9, color="#222222")
    ax.set_xticks(range(len(methods)))
    ax.set_xticklabels([LABELS[m] for m in methods])
    ax.set_ylim(0, 110)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("Доля успешных запусков, %")
    ax.grid(axis="y", color="#dddddd", linewidth=0.6, zorder=0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color("#999999")
    ax.spines["bottom"].set_color("#999999")
    ax.legend(frameon=False, loc="upper right", ncol=2, fontsize=9)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig("{}.{}".format(OUT, ext))
    print("written", OUT)


if __name__ == "__main__":
    main()
