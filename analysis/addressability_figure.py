"""Figure: kinds of exact-match locators for clickable elements, Settings (View) vs Reply + Jetchat (Compose).

    python analysis/addressability_figure.py   # needs matplotlib

Reads results/analysis/addressability.json and the Reply/Jetchat outputs, writes
results/analysis/fig_addressability_ru.png/.pdf (100 % stacked horizontal bars, Russian labels).
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "results" / "analysis"


def totals(paths):
    kinds = {"own": 0, "label": 0, "none": 0}
    for p in paths:
        data = json.loads(p.read_text(encoding="utf-8"))
        for screen in data["screens"]:
            for k in kinds:
                kinds[k] += screen["addressable_by"][k]
    return kinds


def main():
    groups = [
        ("Settings (View)", totals([A / "addressability.json"])),
        ("Reply + Jetchat (Compose)", totals([A / "addressability_reply_snapshots" / "addressability.json",
                                               A / "addressability_jetchat_snapshots" / "addressability.json"])),
    ]
    names = (("own", "Собственные атрибуты", "#257de0"), ("label", "Только якорь по метке", "#84b9f3"),
             ("none", "Ни то ни другое", "#f47230"))
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})
    fig, ax = plt.subplots(figsize=(8.0, 3.4), dpi=200)
    for row, (label, kinds) in enumerate(groups):
        total = sum(kinds.values())
        left = 0.0
        for key, _, color in names:
            share = 100.0 * kinds[key] / total
            ax.barh(row, share, left=left, color=color, edgecolor="white", linewidth=2, height=0.55)
            if share >= 6:
                ax.text(left + share / 2, row, "{:.0f} %".format(share), ha="center", va="center",
                        color="white" if key != "label" else "#172033", fontsize=12, fontweight="bold")
            else:
                ax.text(101, row, "{:.0f} %".format(share), ha="left", va="center", color=color,
                        fontsize=12, fontweight="bold")
            left += share
        ax.text(110, row, "{} эл.".format(total), va="center", fontsize=11, color="#526071")
    ax.set_yticks(range(len(groups)))
    ax.set_yticklabels([g[0] for g in groups])
    ax.invert_yaxis()
    ax.set_xlim(0, 122)
    ax.set_xticks([])
    for side in ("top", "right", "bottom", "left"):
        ax.spines[side].set_visible(False)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in names]
    ax.legend(handles, [n for _, n, _ in names], loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, frameon=False, fontsize=11)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(A / "fig_addressability_ru.{}".format(ext), bbox_inches="tight")
    print({g: k for g, k in groups})


if __name__ == "__main__":
    main()
