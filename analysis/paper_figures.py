"""English two-panel results figure for the IHCAIS 2026 paper.

Reuses the statistics and plotting code of ``analyze_results.py`` and writes
``fig_results_en.png`` (300 dpi) and ``fig_results_en.pdf`` next to the other
analysis outputs. Requires matplotlib (see ``analysis/requirements.txt``).

    python analysis/paper_figures.py [--output results/analysis]
"""
import argparse
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_results as ar  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=ar.ROOT / "results" / "analysis")
    args = parser.parse_args(argv)

    rng = random.Random(ar.SEED)
    macro_rows = ar.read_csv(ar.ROOT / "results" / "macro" / "dump_latency.csv")
    micro_rows = ar.read_csv(ar.ROOT / "results" / "micro" / "raw.csv")
    macro = ar.analyze_macro(macro_rows, rng)
    micro = ar.analyze_micro(micro_rows, macro, rng)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ar._style(plt)
    cm = 1 / 2.54
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(15 * cm, 6.2 * cm),
                                     gridspec_kw={"width_ratios": [1, 1.05]})
    ar.plot_dumps(ax_a, macro, macro_rows, "en")
    ar.plot_scaling(ax_b, micro, "en")
    # The panel is narrower than in the Russian report: put the slope label of
    # the naive series below its line so that it does not touch the legend.
    import math
    g = micro["growth"]["naive"]
    for text in ax_b.texts:
        if text.get_color() and text.get_text() == ar._fmt_slope("en", g["pooled_slope"]):
            x = 1200
            text.set_position((x, 0.33 * 10 ** (g["pooled_intercept"] + g["pooled_slope"] * math.log10(x))))
    for ax, letter in ((ax_a, "(a)"), (ax_b, "(b)")):
        ax.text(-0.27, 1.0, letter, transform=ax.transAxes, fontsize=9,
                fontweight="bold", va="bottom")
    fig.tight_layout(w_pad=2.0)
    args.output.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(args.output / "fig_results_en.{}".format(ext), dpi=300)
    plt.close(fig)
    print("written:", args.output / "fig_results_en.png")


if __name__ == "__main__":
    main()
