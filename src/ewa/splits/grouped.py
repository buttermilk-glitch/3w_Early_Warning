"""Split per sumur: satu sumur hanya boleh ada di satu fold (grouped k-fold), nested."""
from __future__ import annotations

import numpy as np
import pandas as pd


def _cost(fold_of_well: np.ndarray, table: np.ndarray, n_folds: int) -> float:
    """Seberapa tidak seimbang pembagian. `table` = (n_sumur, n_kolom) berisi 'massa' per kolom.

    Kolom = jumlah kejadian per kelas dan sumur-hari normal. Tiap kolom dinormalkan supaya
    kelas langka sama pentingnya dengan kelas besar. Biaya = jumlah simpangan baku antar fold.
    """
    share = table / np.maximum(table.sum(0), 1e-9)  # porsi tiap sumur per kolom
    per_fold = np.stack([share[fold_of_well == f].sum(0) for f in range(n_folds)])
    return float(per_fold.std(0).sum())


def make_grouped_folds(
    wells: pd.DataFrame, n_folds: int = 5, seed: int = 0, n_restarts: int = 2000
) -> pd.Series:
    """Bagi sumur ke fold dengan pencarian acak (sederhana, bisa diulang lewat seed).

    wells : index = nama sumur, kolom = massa yang ingin diseimbangkan (kejadian per kelas, hari normal).
    Mengembalikan Series fold (0..n_folds-1) per sumur.
    """
    rng = np.random.default_rng(seed)
    table = wells.to_numpy(dtype=float)
    n = len(wells)
    best, best_cost = None, np.inf
    for _ in range(n_restarts):
        cand = rng.permutation(n) % n_folds  # ukuran fold hampir sama
        cost = _cost(cand, table, n_folds)
        if cost < best_cost:
            best, best_cost = cand, cost
    return pd.Series(best, index=wells.index, name="fold")


def inner_folds(fold_of_well: pd.Series, outer: int, n_inner: int = 3, seed: int = 0) -> pd.Series:
    """Fold dalam untuk memilih hyperparameter/ambang: hanya sumur di luar fold uji `outer`."""
    train_wells = fold_of_well.index[fold_of_well != outer]
    rng = np.random.default_rng(seed + 1000 * outer)
    inner = rng.permutation(len(train_wells)) % n_inner
    return pd.Series(inner, index=train_wells, name="inner_fold")


def check_no_leak(manifest: pd.DataFrame) -> None:
    """Gagal bila ada sumur yang muncul di lebih dari satu fold."""
    n_fold_per_well = manifest.groupby("well")["fold"].nunique()
    bad = n_fold_per_well[n_fold_per_well > 1]
    assert bad.empty, f"sumur bocor antar fold: {list(bad.index)}"


def coverage(manifest: pd.DataFrame, count_col: str = "role") -> pd.DataFrame:
    """Tabel fold x kelas: jumlah kejadian yang bisa dievaluasi. Sel 0 = fold tanpa kelas itu."""
    ev = manifest[manifest[count_col].isin(["lead_time", "censored"])]
    return ev.pivot_table(index="fold", columns="class_folder", values="instance",
                          aggfunc="size", fill_value=0)
