"""Plot P8 singular values, cumulative energy and normalized effective rank."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

from eval.p5_common import MAIN_CONDS, SETTINGS

MODEL_LABELS = {"clip": "CLIP", "siglip": "SigLIP2"}
SETTING_COLORS = dict(zip(SETTINGS, ("#303B45", "#007D92", "#A4520D", "#6C518D")))
SETTING_LABELS = dict(zip(SETTINGS, ("Pretrained", "LiT", "LoRA-r8", "LoRA-r16")))
COND_COLORS = dict(zip(MAIN_CONDS, ("#303B45", "#007D92", "#A4520D")))



def plot(results, out, *, split="val"):
    results, out = Path(results), Path(out)
    spectra = pd.read_csv(results / "svd_spectra.csv").query("split == @split")
    energy = pd.read_csv(results / "svd_energy.csv").query("split == @split")
    if spectra.empty:
        raise ValueError(f"No SVD spectra for split '{split}'")
    out.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
                         "axes.spines.top": False, "axes.spines.right": False,
                         "font.size": 10, "legend.frameon": False,
                         "pdf.fonttype": 42, "svg.fonttype": "none"})
    index = []

    def start(title, xlabel, ylabel):
        fig, ax = plt.subplots(figsize=(7.2, 4.1), layout="constrained")
        ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
        ax.grid(axis="y", color="#E1E5E9", linewidth=0.7)
        ax.set_axisbelow(True)
        return fig, ax

    def save(fig, ax, name, source, *, legend=True):
        if legend:
            ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), borderaxespad=0)
        fig.savefig(out / f"{name}.png", dpi=300)
        fig.savefig(out / f"{name}.pdf")
        fig.savefig(out / f"{name}.svg")
        plt.close(fig)
        index.append({"figure": f"P8-{split.upper()}-{len(index) + 1:02}", "file_stem": name, "source": source})

    clean = spectra[spectra["cond"].eq("clean")]
    for (dataset, model, modality), rows in clean.groupby(["dataset", "model", "modality"]):
        title = f"{MODEL_LABELS[model]} · {dataset} {split} · {modality}"
        for metric, ylabel in (("singular_value", "Singular value"), ("cumulative_energy", "Cumulative energy")):
            fig, ax = start(title, "Component", ylabel)
            for setting in SETTINGS:
                curve = rows[rows["setting"].eq(setting)].sort_values("component")
                if metric == "singular_value":
                    curve = curve[curve[metric] > 0]
                if not curve.empty:
                    ax.plot(curve["component"], curve[metric], color=SETTING_COLORS[setting],
                            label=SETTING_LABELS[setting], lw=1.5)
            if metric == "singular_value":
                ax.set_yscale("log")
            else:
                ax.set_ylim(0, 1.02)
                ax.yaxis.set_major_formatter(PercentFormatter(1))
            save(fig, ax, f"svd_{metric}_{dataset}_{split}_{model}_{modality}", "svd_spectra.csv",
                 legend=bool(ax.lines))

    pretrained = clean[clean["setting"].eq("pretrained")]
    colors = {"clip": "#303B45", "siglip": "#007D92"}
    for (dataset, modality), rows in pretrained.groupby(["dataset", "modality"]):
        fig, ax = start(f"Pretrained · {dataset} {split} · {modality}",
                        "Fraction of embedding dimensions", "Cumulative energy")
        for model, curve in rows.groupby("model"):
            curve = curve.sort_values("component")
            fraction = curve["component"].to_numpy() / curve["embed_dim"].to_numpy()
            cumulative = curve["cumulative_energy"].to_numpy()
            if fraction[-1] < 1:
                fraction = np.r_[fraction, 1]
                cumulative = np.r_[cumulative, cumulative[-1]]
            ax.plot(np.r_[0, fraction], np.r_[0, cumulative], label=MODEL_LABELS[model],
                    color=colors[model], lw=1.6)
        ax.set(xlim=(0, 1), ylim=(0, 1.02))
        ax.xaxis.set_major_formatter(PercentFormatter(1))
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        save(fig, ax, f"svd_pretrained_{dataset}_{split}_{modality}", "svd_spectra.csv")

    image = spectra[spectra["modality"].eq("image") & spectra["cond"].isin(MAIN_CONDS)]
    for (dataset, model, setting), rows in image.groupby(["dataset", "model", "setting"]):
        title = f"{MODEL_LABELS[model]} · {dataset} {split} · {SETTING_LABELS[setting]}"
        fig, ax = start(title, "Component", "Cumulative image energy")
        for cond in MAIN_CONDS:
            curve = rows[rows["cond"].eq(cond)].sort_values("component")
            if not curve.empty:
                ax.plot(curve["component"], curve["cumulative_energy"], label=cond,
                        color=COND_COLORS[cond], lw=1.5)
        ax.set_ylim(0, 1.02)
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        save(fig, ax, f"svd_perturbation_{dataset}_{split}_{model}_{setting}", "svd_spectra.csv")

    for (dataset, model, modality), rows in energy.groupby(["dataset", "model", "modality"]):
        title = f"{MODEL_LABELS[model]} · {dataset} {split} · {modality}"
        fig, ax = start(title, "Model setting", "Effective rank / embedding dimension")
        conds = [cond for cond in MAIN_CONDS if cond in set(rows["cond"])]
        if not conds:
            plt.close(fig)
            continue
        width = 0.72 / len(conds)
        for i, cond in enumerate(conds):
            subset = rows[rows["cond"].eq(cond)].set_index("setting")
            values = subset["eff_rank_ratio"].reindex(SETTINGS)
            positions = [j + (i - (len(conds) - 1) / 2) * width for j in range(len(SETTINGS))]
            ax.bar(positions, values, width=width * 0.9, color=COND_COLORS[cond], label=cond)
        ax.set_xticks(range(len(SETTINGS)), [SETTING_LABELS[setting] for setting in SETTINGS])
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        save(fig, ax, f"svd_eff_rank_{dataset}_{split}_{model}_{modality}", "svd_energy.csv",
             legend=len(conds) > 1)

    pd.DataFrame(index).to_csv(out / f"svd_figures_{split}.csv", index=False)
    return index


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=Path("results"))
    parser.add_argument("--out", type=Path, default=Path("results/figs/p8"))
    parser.add_argument("--split", choices=("val", "test"), default="val")
    args = parser.parse_args()
    print(f"Exported {len(plot(args.results, args.out, split=args.split))} figures to {args.out}")


if __name__ == "__main__":
    main()
