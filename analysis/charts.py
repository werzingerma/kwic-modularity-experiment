"""Generate compact chart panels for the report. Source values live in processed/."""

import csv
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

mpl.use("Agg")
ROOT = Path("results")
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)
BG = "#111923"
FG = "#f0f3f6"
MID = "#bacad8"
COLORS = ["#8fd4ff", "#ffcb82", "#89e3c9"]
mpl.rcParams.update(
    {
        "figure.facecolor": BG,
        "axes.facecolor": BG,
        "text.color": FG,
        "xtick.color": MID,
        "ytick.color": FG,
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.labelcolor": FG,
        "axes.titlelocation": "left",
        "axes.titleweight": "bold",
    }
)


def data(name):
    with (ROOT / "processed" / (name + ".csv")).open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def costs():
    records = data("measurements")
    fig, axes = plt.subplots(2, 1, figsize=(7.1, 6.6))
    for ax, metric, title in zip(
        axes,
        ["median_ms", "peak_mib"],
        ["01   /   Median  ·  s", "02   /   Peak  ·  MiB"],
        strict=True,
    ):
        cases = ["base", "E02", "E03"]
        for i, case in enumerate(cases):
            row = {d["design"]: d for d in records if d["case"] == case and d["size"] == "XL"}
            scale = 1000 if metric == "median_ms" else 1
            values = [float(row[d][metric]) / scale for d in "ABC"]
            y = np.arange(3) + (i - 1) * 0.27
            ax.barh(y, values, height=0.21, color=COLORS[i], label=["Base", "E02", "E03"][i])
            for yy, v in zip(y, values, strict=True):
                ax.text(
                    v,
                    yy,
                    "  " + (f"{v:.2f}" if scale == 1000 else f"{v:.0f}"),
                    va="center",
                    fontsize=11,
                )
        ax.set_yticks(range(3), list("ABC"), weight="bold")
        ax.invert_yaxis()
        ax.set_xticks([])
        ax.tick_params(length=0, pad=12)
        ax.margins(x=0.16, y=0.05)
        ax.set_title(title, pad=12, fontsize=14)
    axes[0].legend(
        frameon=False,
        ncols=3,
        loc="lower right",
        bbox_to_anchor=(1, 1.005),
        handlelength=1,
        handletextpad=0.45,
        columnspacing=1.1,
        fontsize=11,
    )
    fig.subplots_adjust(left=0.085, right=0.97, top=0.91, bottom=0.035, hspace=0.37)
    fig.savefig(OUT / "costs.png", dpi=200)
    plt.close(fig)


def scaling():
    records = data("measurements")
    fig, ax = plt.subplots(figsize=(7.1, 4))
    x = [100, 1000, 10000, 100000]
    for i, case in enumerate(["base", "E02", "E03"]):
        rows = {r["size"]: r for r in records if r["case"] == case and r["design"] == "C"}
        y = [
            float(rows[size]["median_ms"]) * 1000 / n
            for size, n in zip(("S", "M", "L", "XL"), x, strict=True)
        ]
        ax.plot(
            x,
            y,
            color=COLORS[i],
            marker="os^"[i],
            lw=2.2,
            ms=7,
            label=["Base", "E02", "E03"][i],
        )
    ax.set_xscale("log")
    ax.set_xticks(x, ["100", "1 000", "10 000", "100 000"])
    ax.minorticks_off()
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.18)
    ax.legend(frameon=False, ncols=3, loc="upper left", fontsize=11)
    ax.set(ylabel="µs / line", xlabel="Lines  ·  10 words each")
    fig.tight_layout(pad=1.35)
    fig.savefig(OUT / "scaling.png", dpi=200)
    plt.close(fig)


def changes():
    records = data("changes")
    values = np.array([int(r["files"]) for r in records]).reshape((6, 3))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.imshow(
        values,
        cmap=mpl.colors.ListedColormap(["#203442", "#2f5860", "#478a87", "#95e3cc"]),
        vmin=1,
        vmax=4,
        aspect="auto",
    )
    for (i, j), v in np.ndenumerate(values):
        ax.text(
            j, i, str(v), ha="center", va="center", weight="bold", color=BG if v > 2 else FG
        )
    ax.set_xticks(range(3), ["A", "B", "C"], weight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(range(6), [f"E0{i}" for i in range(1, 7)])
    ax.set_yticks(np.arange(0.5, 5), minor=True)
    ax.set_xticks([0.5, 1.5], minor=True)
    ax.grid(which="minor", color=BG, linewidth=3)
    ax.tick_params(which="both", length=0, pad=8)
    fig.tight_layout()
    fig.savefig(OUT / "files.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    costs()
    scaling()
    changes()
