"""Penetapan ambang pada anggaran alarm palsu. Dipilih di sumur VALIDASI, lalu dibekukan untuk sumur uji."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ewa.alarm.logic import run_alarm
from ewa.contracts import Timeline
from ewa.metrics.events import evaluate_instance, summarize

THETA_GRID = np.round(np.linspace(0.05, 0.95, 19), 2)
K_GRID = (1, 3, 6, 12)  # 1 = tanpa persistence; 6 keluaran = 1 menit pada langkah 10 detik


def evaluate_setting(preds: dict[str, pd.DataFrame], timelines: dict[str, Timeline], theta: float, k: int,
                     suppress: dict[str, np.ndarray] | None = None) -> pd.DataFrame:
    """Jalankan alarm + metrik untuk semua instance pada satu pasangan (theta, k)."""
    rows = []
    for name, pred in preds.items():
        ep = run_alarm(pred, theta, k, None if suppress is None else suppress[name])
        rows.append(evaluate_instance(timelines[name], ep))
    return pd.DataFrame(rows)


def tradeoff_curve(preds, timelines, suppress=None, thetas=THETA_GRID, ks=K_GRID) -> pd.DataFrame:
    """Kurva penuh: satu baris per (theta, k) berisi FA per sumur-hari, tingkat deteksi, median lead time."""
    out = []
    for k in ks:
        for th in thetas:
            s = summarize(evaluate_setting(preds, timelines, float(th), k, suppress))
            out.append({"theta": float(th), "k": k} | s)
    return pd.DataFrame(out)


def select_at_budget(curve: pd.DataFrame, budget: float, max_burden: float = 0.05) -> dict | None:
    """Pilih (theta, k) yang memenuhi anggaran dengan tingkat deteksi tertinggi.

    Syarat: FA per sumur-hari <= budget DAN porsi waktu normal dengan alarm menyala <= max_burden
    (tanpa syarat kedua, alarm yang menyala terus terhitung 'sedikit episode').
    Seri: detection delay median terkecil, lalu theta terkecil. None bila tidak ada yang memenuhi.
    """
    ok = curve[(curve["fa_per_well_day"] <= budget) & (curve["alarm_frac_normal"] <= max_burden)]
    if ok.empty:
        return None
    best = ok.sort_values(["detection_rate", "median_delay_min", "theta"],
                          ascending=[False, True, True]).iloc[0]
    return {"theta": float(best["theta"]), "k": int(best["k"]), "budget": budget,
            "val_fa_per_well_day": float(best["fa_per_well_day"]),
            "val_alarm_frac_normal": float(best["alarm_frac_normal"])}
