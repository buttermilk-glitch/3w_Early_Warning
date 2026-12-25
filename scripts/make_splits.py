"""Buat subset dev (sekitar 20 instance) dan kandidat split per sumur dari tabel metadata.

Pakai:  python scripts/make_splits.py --meta results/metadata_instances.csv
Keluaran: data/dev_subset_manifest.csv, data/dev_manifest_as_folds.csv,
          results/split_candidate_v0.csv, results/split_coverage.md
Split RESMI dibekukan oleh peran A di milestone A2 (tag protocol-v1); file ini hanya kandidat.
"""
import argparse
from pathlib import Path

import pandas as pd

from ewa.splits.grouped import check_no_leak, coverage, make_grouped_folds


def dev_subset(real: pd.DataFrame, per_class: int = 2) -> pd.DataFrame:
    """Dua instance terpendek per kelas dari sumur berbeda; untuk kelas kejadian utamakan yang lengkap."""
    picks = []
    for _, g in real.groupby("class_folder"):
        full = g[g.role.isin(["lead_time", "no_onset", "normal"])]
        g = (full if len(full) else g).sort_values("n_rows")
        picks.append(g.drop_duplicates("well").head(per_class))
    dev = pd.concat(picks)
    dev["dev_split"] = ["train" if i % 2 == 0 else "val" for i in range(len(dev))]  # split dev sementara
    return dev[["instance", "class_folder", "well", "role", "n_rows", "dev_split"]]


def well_table(real: pd.DataFrame) -> pd.DataFrame:
    """Massa per sumur yang diseimbangkan: kejadian per kelas + hari normal + instance kelas 3/4."""
    ev = real[real.role.isin(["lead_time", "censored"])]
    t = ev.pivot_table(index="well", columns="class_folder", values="instance", aggfunc="size", fill_value=0)
    t.columns = [f"ev_k{c}" for c in t.columns]
    lt = real[real.role == "lead_time"].groupby("well").size().rename("lead_events")
    no = real[real.role == "no_onset"].groupby("well").size().rename("no_onset")
    days = (real[real.role != "unlabeled_event"].groupby("well").n_normal.sum() / 86400).rename("normal_days")
    return pd.concat([t, lt, no, days], axis=1).reindex(sorted(real.well.unique())).fillna(0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--meta", default="results/metadata_instances.csv")
    ap.add_argument("--seed", type=int, default=2027)
    ap.add_argument("--restarts", type=int, default=20000)
    args = ap.parse_args()
    meta = pd.read_csv(args.meta)
    real = meta[meta.source == "real"]
    Path("data").mkdir(exist_ok=True)
    dev = dev_subset(real)
    dev.to_csv("data/dev_subset_manifest.csv", index=False)
    # subset dev dalam bentuk 3 fold per sumur, supaya scripts/run_cv.py bisa dicoba tanpa split resmi
    dev_wells = pd.DataFrame({"n": dev.groupby("well").size()})
    dev_folds = make_grouped_folds(dev_wells, n_folds=3, seed=args.seed, n_restarts=200)
    dev.assign(fold=dev.well.map(dev_folds)).to_csv("data/dev_manifest_as_folds.csv", index=False)

    wells = well_table(real)
    folds = make_grouped_folds(wells, n_folds=5, seed=args.seed, n_restarts=args.restarts)
    manifest = real[["instance", "class_folder", "well", "role"]].assign(fold=real.well.map(folds))
    check_no_leak(manifest)
    manifest.to_csv("results/split_candidate_v0.csv", index=False)
    per_fold = wells.assign(fold=folds).groupby("fold").sum().round(1)
    per_fold.insert(0, "sumur", folds.value_counts().sort_index())
    Path("results/split_coverage.md").write_text(
        f"# Kandidat split v0 (seed {args.seed}, {args.restarts} percobaan acak)\n\n"
        "Kejadian yang bisa dievaluasi per fold x kelas (0 = fold tanpa kelas itu, lihat PROTOCOL.md 3.4):\n\n"
        + coverage(manifest).to_markdown() + "\n\nMassa per fold:\n\n" + per_fold.to_markdown() + "\n",
        encoding="utf-8")
    print(coverage(manifest).to_string())
    print(per_fold.to_string())
