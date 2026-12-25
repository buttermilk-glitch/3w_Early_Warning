"""Preprocessing kausal: tidak ada langkah yang melihat masa depan.

Urutan: (1) indikator missing, (2) indikator frozen, (3) imputasi dari masa lalu,
(4) normalisasi: pusat = baseline awal instance (kausal), skala = statistik training.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class Scaler:
    """Statistik per sensor yang dihitung HANYA dari fold training."""

    center: pd.Series  # median global (dipakai bila baseline instance tidak ada)
    scale: pd.Series  # IQR global (>= eps)

    @staticmethod
    def fit(train_frames: list[pd.DataFrame], sensors: list[str], mode: str = "instance",
            every: int = 60, baseline_s: int = 3600) -> Scaler:
        """Pusat = median nilai mentah. Skala = IQR nilai yang SUDAH dipusatkan, pada periode NORMAL saja.

        Kenapa periode normal saja: bila fase kejadian ikut dihitung, skala membesar dan variasi normal
        tampak nyaris nol. Frame tanpa kolom `class` (atau tanpa baris normal) memakai semua barisnya.
        `every`: ambil satu baris tiap N detik supaya hemat memori (32 juta baris tidak perlu semua).
        """
        raw, centered = [], []
        for f in train_frames:
            x = f[sensors].ffill()
            c = x - causal_baseline(x, baseline_s) if mode == "instance" else x
            raw.append(x.iloc[::every])
            normal = (f["class"] == 0).to_numpy() if "class" in f.columns else np.ones(len(f), dtype=bool)
            centered.append(c[normal].iloc[::every] if normal.any() else c.iloc[::every])
        center = pd.concat(raw, ignore_index=True).median().fillna(0.0)
        q = pd.concat(centered, ignore_index=True).quantile([0.25, 0.75])
        iqr = (q.loc[0.75] - q.loc[0.25]).replace(0, np.nan).fillna(1.0)
        return Scaler(center=center, scale=iqr)


def missing_mask(df: pd.DataFrame, sensors: list[str]) -> np.ndarray:
    """1 bila nilai sensor kosong pada detik itu."""
    return df[sensors].isna().to_numpy(dtype=np.float32)


def frozen_mask(df: pd.DataFrame, sensors: list[str], window_s: int = 600) -> np.ndarray:
    """1 bila sensor tidak berubah sama sekali selama `window_s` detik terakhir (jendela ke belakang)."""
    x = df[sensors]
    span = x.rolling(window_s, min_periods=window_s).max() - x.rolling(window_s, min_periods=window_s).min()
    return (span == 0).to_numpy(dtype=np.float32)


def impute_past(df: pd.DataFrame, sensors: list[str]) -> pd.DataFrame:
    """Isi nilai kosong dengan nilai terakhir yang diketahui (forward fill). Tidak pernah backward fill."""
    return df[sensors].ffill()


def causal_baseline(x: pd.DataFrame, baseline_s: int = 3600) -> pd.DataFrame:
    """Pusat normalisasi per sensor: median berjalan sampai `baseline_s`, lalu dibekukan.

    Pada detik t < baseline_s, median dihitung dari data 0..t saja (expanding), jadi tetap kausal.
    Semua instance real 3W diawali 3.600 detik tanpa label, itu yang dipakai sebagai acuan awal.
    """
    head = x.iloc[:baseline_s].expanding(min_periods=1).median()
    frozen = pd.DataFrame(
        np.repeat(head.iloc[[-1]].to_numpy(), max(len(x) - baseline_s, 0), axis=0),
        columns=x.columns, index=x.index[baseline_s:],
    )
    return pd.concat([head, frozen])


def preprocess_instance(
    df: pd.DataFrame, sensors: list[str], scaler: Scaler, mode: str = "instance", baseline_s: int = 3600
) -> dict[str, np.ndarray]:
    """Kembalikan nilai ternormalisasi + dua indikator, semua (n_detik, n_sensor), tanpa NaN.

    mode="instance": pusat = baseline awal instance (fallback ke median training bila sensor kosong).
    mode="global"  : pusat = median training (untuk ablation).
    """
    miss = missing_mask(df, sensors)
    frozen = frozen_mask(df, sensors)
    x = impute_past(df, sensors)
    if mode == "instance":
        center = causal_baseline(x, baseline_s).fillna(scaler.center[sensors])
    else:
        center = scaler.center[sensors]
    z = (x - center) / scaler.scale[sensors]
    z = z.fillna(0.0).clip(-20, 20)  # sensor yang belum pernah ada nilainya -> 0, indikator missing = 1
    return {"value": z.to_numpy(dtype=np.float32), "missing": miss, "frozen": frozen}
