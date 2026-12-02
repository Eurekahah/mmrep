"""Read P2 NPZ embeddings and build P8 spectrum and subspace reports."""

import argparse
from itertools import groupby
from pathlib import Path

import pandas as pd
from threadpoolctl import threadpool_limits

from eval.p5_common import (
    MODELS, assert_aligned, coverage, discover_features, load_features,
    write_csv, write_json,
)

from .svd import _angles, _decompose, _rank, _spectrum, dims_for_energy, effective_rank, topk_energy

KS = (1, 5, 10, 20, 50)
ENERGY_METRICS = [*(f"top{k}_energy" for k in KS), "dims90", "dims95",
                  "eff_rank", "dims90_ratio", "dims95_ratio", "eff_rank_ratio"]
KEYS = ["dataset", "split", "model", "setting", "cond"]


def run(features, out, *, model="all", splits=None, require_complete=False, k=10):
    if k < 1:
        raise ValueError("k must be positive")
    keys = discover_features(features, model)
    check = coverage(keys, model)
    if require_complete and not check["complete"]:
        raise ValueError(f'Missing {len(check["missing"])} feature files, beginning with {check["missing"][0]}')
    out = Path(out)
    energy_rows, spectra, angles = [], [], []
    present = set(keys)

    def add(key, modality, matrix):
        singular, vectors = _decompose(matrix, True)
        _, energy, cumulative = _spectrum(singular)
        dims = dims_for_energy(cumulative)
        rank = effective_rank(singular)
        d = matrix.shape[1]
        columns = {**key.columns(), "modality": modality}
        energy_rows.append({
            **columns, "n": len(matrix), "embed_dim": d,
            **{f"top{cutoff}_energy": value for cutoff, value in topk_energy(cumulative, KS).items()},
            "dims90": dims[0.9], "dims95": dims[0.95], "eff_rank": rank,
            "dims90_ratio": None if dims[0.9] is None else dims[0.9] / d,
            "dims95_ratio": None if dims[0.95] is None else dims[0.95] / d,
            "eff_rank_ratio": rank / d,
        })
        spectra.extend({**columns, "component": index, "embed_dim": d,
                        "singular_value": value, "energy": share, "cumulative_energy": total}
                       for index, (value, share, total) in enumerate(zip(singular, energy, cumulative), 1))
        return vectors, _rank(singular, matrix.shape)

    with threadpool_limits(limits=2, user_api="blas"):
        for _, group in groupby(keys, key=lambda key: key.group):
            group = list(group)
            clean_key = group[0].with_(cond="clean")
            clean = load_features(features, clean_key, splits) if clean_key in present else None
            if clean is not None:
                text_vectors, text_rank = add(clean_key, "text", clean.txt)
            for key in group:
                data = clean if key == clean_key else load_features(features, key, splits)
                image_vectors, image_rank = add(key, "image", data.img)
                if clean is None:
                    continue
                assert_aligned(data, clean, key.relative_path.as_posix())
                usable_k = min(k, image_rank, text_rank)
                if usable_k:
                    angles.extend({**key.columns(), "requested_k": k, "used_k": usable_k,
                                   "angle_index": index, "angle_degrees": angle}
                                  for index, angle in enumerate(_angles(image_vectors, text_vectors, usable_k), 1))
    write_csv(out / "svd_energy.csv", pd.DataFrame(
        energy_rows, columns=[*KEYS, "modality", "n", "embed_dim", *ENERGY_METRICS]))
    write_csv(out / "svd_spectra.csv", pd.DataFrame(
        spectra, columns=[*KEYS, "modality", "component", "embed_dim",
                          "singular_value", "energy", "cumulative_energy"]))
    write_csv(out / "subspace_angles.csv", pd.DataFrame(
        angles, columns=[*KEYS, "requested_k", "used_k", "angle_index", "angle_degrees"]))
    write_json(out / "svd_coverage.json", {**check, "energy_rows": len(energy_rows),
                                          "angle_rows": len(angles), "splits_validated": splits is not None})
    return check


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--features", type=Path, default=Path("features"))
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--model", default="all", choices=("all", *MODELS))
    parser.add_argument("--splits", type=Path, default=Path("splits"))
    parser.add_argument("--skip-split-check", action="store_true", help="For synthetic fixtures")
    parser.add_argument("--require-complete", action="store_true")
    parser.add_argument("--k", type=int, default=10)
    args = parser.parse_args()
    if args.skip_split_check and args.out.resolve() == Path("results").resolve():
        parser.error("--skip-split-check requires a separate output directory, e.g. results/p8_demo")
    try:
        report = run(args.features, args.out, model=args.model,
                     splits=None if args.skip_split_check else args.splits,
                     require_complete=args.require_complete, k=args.k)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'SVD: {report["available_files"]}/{report["expected_files"]} NPZ; output: {args.out}')


if __name__ == "__main__":
    main()
