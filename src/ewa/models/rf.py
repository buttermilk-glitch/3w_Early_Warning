"""Baseline 2: Random Forest di atas fitur statistik window.

Supaya adil, RF melihat informasi yang sama dengan model dalam: window pendek + tren jam-jaman.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from ewa.contracts import N_CLASSES, WindowBatch
from ewa.windows.multiscale import iter_windows


def window_features(batch: WindowBatch, n_sensors: int) -> np.ndarray:
    """Ubah window menjadi tabel fitur. Semua fitur hanya dari isi window (masa lalu)."""
    f = n_sensors
    v = batch.x_short[:, :, :f]  # nilai ternormalisasi, (B, 180, F)
    feats = [
        v.mean(1), v.std(1), v.min(1), v.max(1),
        v[:, -30:].mean(1) - v[:, :30].mean(1),  # kemiringan dalam window pendek
        batch.x_short[:, :, f: 2 * f].mean(1),  # fraksi missing
        batch.x_short[:, :, 2 * f:].mean(1),  # fraksi frozen
    ]
    # tren jangka panjang dari ringkasan per menit: rata-rata 10 menit terakhir dikurangi 1 jam / 6 jam lalu
    mean_long = batch.x_long[:, :, :f]  # (B, 360, F), kolom 'mean'
    last = mean_long[:, -10:].mean(1)
    feats += [last - mean_long[:, -70:-60].mean(1), last - mean_long[:, :10].mean(1),
              batch.x_long[:, -60:, f: 2 * f].mean(1)]  # std rata-rata 1 jam terakhir
    return np.concatenate(feats, axis=1)


def instance_features(pre: dict, n_sensors: int, phase: np.ndarray | None = None, event_class: int = 0,
                      step_s: int = 10) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
    """Fitur seluruh window satu instance tanpa menyimpan window-nya. Kembalikan (t_end, X, y_class)."""
    ts, xs, ys = [], [], []
    for b in iter_windows(pre, phase, event_class, step_s=step_s):
        ts.append(b.t_end)
        xs.append(window_features(b, n_sensors))
        ys.append(b.y_class)
    y = None if phase is None else np.concatenate(ys)
    return np.concatenate(ts), np.concatenate(xs), y


class RfModel:
    def __init__(self, n_sensors: int, n_estimators: int = 300, min_samples_leaf: int = 20, seed: int = 0):
        self.n_sensors = n_sensors
        self.clf = RandomForestClassifier(
            n_estimators=n_estimators, min_samples_leaf=min_samples_leaf, class_weight="balanced_subsample",
            n_jobs=-1, random_state=seed,
        )

    def fit(self, x: np.ndarray, y_class: np.ndarray) -> RfModel:
        keep = y_class >= 0  # buang window tanpa label
        self.clf.fit(x[keep], y_class[keep])
        return self

    def predict_frame(self, instance: str, t_end: np.ndarray, x: np.ndarray) -> pd.DataFrame:
        """Format kontrak. Kelas yang tidak ada di training diberi probabilitas 0."""
        proba = np.zeros((len(t_end), N_CLASSES), dtype=np.float32)
        proba[:, self.clf.classes_] = self.clf.predict_proba(x)
        df = pd.DataFrame({"instance": instance, "t": t_end, "p_event": 1 - proba[:, 0]})
        for k in range(N_CLASSES):
            df[f"p_class_{k}"] = proba[:, k]
        return df
