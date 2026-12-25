"""Baseline 1: EWMA control chart. Mendeteksi pergeseran, TIDAK mengenali kelas.

Masukan sudah dinormalisasi kausal (preprocess_instance), jadi nilai ~0 berarti 'seperti awal instance'.
z_t = lam * x_t + (1 - lam) * z_{t-1}. Skor = simpangan EWMA terbesar antar sensor, dibagi batas L.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ewa.contracts import N_CLASSES, STEP_S


def ewma(x: np.ndarray, lam: float) -> np.ndarray:
    """EWMA per kolom, rekursif dari kiri ke kanan (kausal)."""
    return pd.DataFrame(x).ewm(alpha=lam, adjust=False).mean().to_numpy()


class EwmaDetector:
    def __init__(self, lam: float = 0.01, limit: float = 3.0, sigma_floor: float = 0.25):
        self.lam = lam  # 0.01 pada 1 Hz ~ ingatan sekitar 100 detik
        self.limit = limit  # batas kendali dalam satuan sigma
        self.sigma_floor = sigma_floor  # sigma minimum (satuan IQR normal) agar sensor nyaris diam tidak memicu
        self.sigma: np.ndarray | None = None

    def fit(self, normal_segments: list[np.ndarray]) -> EwmaDetector:
        """Kalibrasi sigma per sensor dari periode NORMAL di fold training.

        Sigma dihitung dari statistik EWMA itu sendiri (MAD yang diskalakan), BUKAN dari rumus
        teoretis sigma*sqrt(lam/(2-lam)): rumus itu mengandaikan derau acak tak berkorelasi,
        sedangkan sinyal sumur sangat berkorelasi sehingga batasnya jadi terlalu sempit.
        """
        z = np.concatenate([ewma(seg, self.lam) for seg in normal_segments if len(seg)])
        mad = np.median(np.abs(z - np.median(z, axis=0)), axis=0)
        self.sigma = np.maximum(1.4826 * mad, self.sigma_floor)
        return self

    def score(self, value: np.ndarray, missing: np.ndarray) -> np.ndarray:
        """Skor 0..1 per detik. Sensor yang sedang kosong tidak ikut dihitung."""
        dev = np.abs(ewma(value, self.lam)) / self.sigma
        dev[missing > 0] = 0.0
        return np.minimum(dev.max(1) / (2 * self.limit), 1.0).astype(np.float32)  # 0,5 = tepat di batas

    def predict_frame(self, instance: str, value: np.ndarray, missing: np.ndarray,
                      warmup_s: int = 180) -> pd.DataFrame:
        """Format kontrak: p_event tiap STEP_S detik, kolom kelas NaN (EWMA tidak punya kelas)."""
        s = self.score(value, missing)
        t = np.arange(warmup_s - 1, len(s), STEP_S)
        df = pd.DataFrame({"instance": instance, "t": t, "p_event": s[t]})
        for k in range(N_CLASSES):
            df[f"p_class_{k}"] = np.nan
        return df
