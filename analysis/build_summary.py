"""Merge P5–P8 results into an Excel workbook without mixing datasets or splits."""

import argparse
import io
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from eval.p5_common import MAIN_CONDS, METRICS, REPO_ROOT, expected_keys, sort_key

from .run_svd import ENERGY_METRICS, KEYS

P9_REF = "origin/p9-visualization-report-20261126"
GEOMETRY = ["align_cos", "align_w", "unif_img", "unif_txt", "gap",
            "gap_ci_low", "gap_ci_high", "gap_linsep"]
PROTOTYPES = ["proto_dist_mean", "proto_dist_median", "proto_dist_weighted_mean",
              "proto_nn_acc", "proto_nn_acc_weighted"]
CIFAR = ["top1_mean", "top1_std", "top5_mean", "top5_std"]
PERCENT_FRACTIONS = {"gap_linsep", "proto_nn_acc", "proto_nn_acc_weighted", *CIFAR}
BASE_KEYS = ["model", "setting"]


def build(results, output, *, p9_ref=None, require_complete=False):
    """Prefer raw artifacts, falling back to explicitly selected P9 display tables."""
    results, output = Path(results), Path(output)
    sources = []

    def read(name, keys, metrics, *, p9=None, split=None):
        path = results / name
        if path.is_file():
            frame = pd.read_csv(path, encoding="utf-8-sig")
            source = str(path)
            precision = "source CSV"
        elif p9_ref and p9:
            spec = f"{p9_ref}:results/report_tables/{p9}.csv"
            data = subprocess.check_output(["git", "show", spec], cwd=REPO_ROOT)
            frame = pd.read_csv(io.BytesIO(data), encoding="utf-8-sig")
            for column in set(metrics) & (set(METRICS) | PERCENT_FRACTIONS):
                frame[column] = pd.to_numeric(frame[column].str.rstrip("%")) / (
                    100 if column in PERCENT_FRACTIONS else 1)
            source, precision = spec, "rounded report values"
        else:
            sources.append([name, "Missing", None, 0])
            return pd.DataFrame(columns=[*keys, *metrics])
        if split and "split" not in frame:
            frame["split"] = split
        if split and not frame["split"].eq(split).all():
            raise ValueError(f"{source}: unexpected split")
        frame = frame[[*keys, *metrics]].copy()
        if frame.duplicated(keys).any() or frame[keys].isna().any().any():
            raise ValueError(f"{source}: duplicate or incomplete keys")
        for column in metrics:
            frame[column] = pd.to_numeric(frame[column], errors="raise")
        sources.append([name, precision, source, len(frame)])
        return frame

    ordered = sorted(expected_keys(), key=sort_key)
    expected = pd.DataFrame([key.columns() for key in ordered], columns=KEYS)
    summary = expected.copy()

    def merge(frame, keys=KEYS):
        nonlocal summary
        if frame.empty:
            for name in frame.columns.difference(keys, sort=False):
                summary[name] = float("nan")
            return
        checked = frame.merge(summary[keys].drop_duplicates(), on=keys, how="left", indicator=True)
        if checked["_merge"].eq("left_only").any():
            raise ValueError(f"Unexpected keys in {list(frame.columns)}")
        summary = summary.merge(frame, on=keys, how="left", validate="many_to_one", sort=False)

    retrieval_frames = [
        read(f"retrieval_{split}.csv", KEYS, list(METRICS),
             p9=f"retrieval_retrieval_{split}", split=split)
        for split in ("val", "test")
    ]
    retrieval = pd.concat([frame for frame in retrieval_frames if not frame.empty],
                          ignore_index=True) if any(not x.empty for x in retrieval_frames) else retrieval_frames[0]
    merge(retrieval)

    if p9_ref and not (results / "geometry_metrics.csv").is_file():
        alignment = read("geometry_metrics.csv", KEYS, GEOMETRY[:4],
                         p9="alignment_uniformity", split="val")
        gaps = read("geometry_metrics.csv", KEYS, GEOMETRY[4:], p9="modality_gap", split="val")
        geometry = alignment.merge(gaps, on=KEYS, how="outer", validate="one_to_one")
    else:
        geometry = read("geometry_metrics.csv", KEYS, GEOMETRY, split="val")
    merge(geometry)
    merge(read("prototype_metrics.csv", KEYS, PROTOTYPES, p9="prototypes", split="val"))

    cifar_keys = [*BASE_KEYS, "seed"]
    cifar_runs = read("cifar100_top1.csv", cifar_keys, ["top1", "top5"])
    if not cifar_runs.empty:
        cifar = cifar_runs.groupby(BASE_KEYS, as_index=False).agg(
            top1_mean=("top1", "mean"), top1_std=("top1", lambda v: v.std(ddof=0)),
            top5_mean=("top5", "mean"), top5_std=("top5", lambda v: v.std(ddof=0)),
            seeds=("seed", "size"))
    else:
        cifar = read("cifar100_summary.csv", BASE_KEYS, CIFAR, p9="cifar100")

    drift = read("drift_cosine.csv", [*KEYS, "modality", "ref"],
                 ["mean", "std", "p5", "p50", "p95", "n"], p9="drift")
    for modality, ref in (("image", "same_cond"), ("image", "pretrained_clean"),
                          ("image", "self_clean"), ("text", "same_cond")):
        selection = drift.loc[drift["modality"].eq(modality) & drift["ref"].eq(ref), [*KEYS, "mean"]]
        if modality == "text":
            # Pretrained text from clean is the unchanged reference under every image condition.
            selection = selection.merge(
                expected[KEYS], on=KEYS[:-1], how="right", suffixes=("_source", ""),
            )
            selection = selection.loc[
                selection["cond_source"].eq(selection["cond"])
                | (selection["setting"].eq("pretrained") & selection["cond_source"].eq("clean")),
                [*KEYS, "mean"],
            ]
        merge(selection.rename(columns={"mean": f"{modality}_cos_{ref}"}))

    svd = read("svd_energy.csv", [*KEYS, "modality"], ["n", "embed_dim", *ENERGY_METRICS])
    image_svd = svd.loc[svd["modality"].eq("image"), [*KEYS, *ENERGY_METRICS]]
    text_svd = svd.loc[svd["modality"].eq("text") & svd["cond"].eq("clean"),
                       [*KEYS[:-1], *ENERGY_METRICS]]
    merge(image_svd.rename(columns={m: f"image_{m}" for m in ENERGY_METRICS}))
    merge(text_svd.rename(columns={m: f"text_{m}" for m in ENERGY_METRICS}), KEYS[:-1])

    # CIFAR is an independent test set. Its scores repeat by model/setting as a reference.
    cifar_applicable = set(map(tuple, expected[BASE_KEYS].drop_duplicates().itertuples(index=False, name=None)))
    cifar_actual = set(map(tuple, cifar[BASE_KEYS].itertuples(index=False, name=None)))
    if cifar_actual - cifar_applicable:
        raise ValueError("Unexpected model/setting in CIFAR-100 results")
    summary = summary.merge(cifar[[*BASE_KEYS, *CIFAR]], on=BASE_KEYS, how="left", validate="many_to_one")

    all_rows = pd.Series(True, index=summary.index)
    val = summary["split"].eq("val")
    pretrained = summary["setting"].eq("pretrained")
    clean = summary["cond"].eq("clean")
    checks = []
    for label, mask, columns in (
        ("Retrieval", all_rows, METRICS),
        ("Geometry", val, GEOMETRY),
        ("Prototypes", val & summary["dataset"].eq("coco"), PROTOTYPES),
        ("Image drift vs pretrained same condition", all_rows, ["image_cos_same_cond"]),
        ("Image drift vs pretrained clean", ~pretrained, ["image_cos_pretrained_clean"]),
        ("Image drift vs own clean", pretrained & ~clean, ["image_cos_self_clean"]),
        ("Text drift vs pretrained", all_rows, ["text_cos_same_cond"]),
        ("Image SVD", all_rows, [f"image_{m}" for m in ENERGY_METRICS]),
        ("Text SVD", clean, [f"text_{m}" for m in ENERGY_METRICS]),
    ):
        actual = int(summary.loc[mask, list(columns)].notna().all(axis=1).sum())
        applicable = int(sum(mask))
        checks.append((label, applicable, actual, applicable - actual))
    cifar_count = int(cifar[CIFAR].notna().all(axis=1).sum())
    checks.append(("CIFAR-100 settings", len(cifar_applicable), cifar_count, len(cifar_applicable) - cifar_count))
    if require_complete and any(row[-1] for row in checks):
        raise ValueError("Incomplete applicable rows: " + ", ".join(
            f"{name} {actual}/{total}" for name, total, actual, missing in checks if missing))
    if require_complete and any(row[1] == "rounded report values" for row in sources):
        raise ValueError("Strict delivery requires the original upstream CSVs")

    primary = summary.loc[summary["cond"].isin(MAIN_CONDS)]
    strength = summary.loc[~summary["cond"].isin(MAIN_CONDS), [*KEYS, "i2t_R1", "t2i_R1",
                                                              "align_cos", "align_w", "gap"]]
    tables = {
        "summary": primary, "strength": strength, "CIFAR100": cifar,
        "drift": drift, "SVD": svd,
        "coverage": pd.DataFrame(checks, columns=["metric", "applicable_rows", "complete_rows", "missing_rows"]),
        "sources": pd.DataFrame(sources, columns=["input", "precision", "location", "rows"]),
        "notes": pd.DataFrame({"method": [
            "Keys: dataset + split + model + setting + cond. P7 geometry/prototype sources use val.",
            "P5 Recall values use 0–100. CIFAR, nearest-neighbor accuracies and SVD energy are fractions.",
            "CIFAR scores use the independent CIFAR-100 test set and repeat only as model/setting references.",
            "CIFAR standard deviations use ddof=0 across probe seeds, matching the project summary.",
            "Text SVD is computed from clean and displayed under image conditions using that fixed text.",
            "Image cosine references follow P5. self_clean is provided by P5 for pretrained perturbations.",
            "Blank cells can mean missing results or inapplicable metrics. See coverage for applicable counts.",
            "If selected, P9 report values retain the published rounding precision. Raw CSVs take precedence.",
        ]}),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(suffix=".xlsx", dir=output.parent, delete=False) as temp:
        staging = Path(temp.name)
    try:
        with pd.ExcelWriter(staging, engine="openpyxl") as writer:
            for name, frame in tables.items():
                frame.to_excel(writer, sheet_name=name, index=False)
                sheet = writer.sheets[name]
                sheet.freeze_panes = "F2" if name in ("summary", "strength", "drift", "SVD") else "A2"
                sheet.auto_filter.ref = sheet.dimensions
                for header in sheet[1]:
                    header.fill = PatternFill("solid", fgColor="173C56")
                    header.font = Font(color="FFFFFF", bold=True)
                    header.alignment = Alignment(vertical="center")
                    column = str(header.value)
                    idx = header.column
                    values = [str(cell.value) for (cell,) in sheet.iter_rows(
                        min_row=2, min_col=idx, max_col=idx) if cell.value is not None]
                    limit = 115 if name in ("notes", "sources") else 37
                    sheet.column_dimensions[get_column_letter(idx)].width = min(
                        limit, max(12, len(column) + 3, max(map(len, values), default=0) + 2))
                    if column in PERCENT_FRACTIONS:
                        fmt = "0.000%" if column.endswith("_std") else "0.00%"
                    elif column in METRICS:
                        fmt = '0.0"%"'
                    elif column.endswith(("_energy", "_ratio")):
                        fmt = "0.00%"
                    else:
                        fmt = "0.0000"
                    for (cell,) in sheet.iter_rows(min_row=2, min_col=idx, max_col=idx):
                        if isinstance(cell.value, float):
                            cell.number_format = fmt
                            if cell.row % 2 == 0:
                                cell.fill = PatternFill("solid", fgColor="EDF4F7")
                sheet.row_dimensions[1].height = 24
        staging.replace(output)
    finally:
        staging.unlink(missing_ok=True)
    return tables


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=Path("results"))
    parser.add_argument("--out", type=Path)
    parser.add_argument("--p9-ref", nargs="?", const=P9_REF, help="Use rounded Git report CSVs if raw CSVs are missing")
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    output = args.out or args.results / "summary_table.xlsx"
    try:
        tables = build(args.results, output, p9_ref=args.p9_ref, require_complete=args.require_complete)
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(tables["coverage"].to_string(index=False))
    print(output)


if __name__ == "__main__":
    main()
