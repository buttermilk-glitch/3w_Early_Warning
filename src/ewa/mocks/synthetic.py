"""Data tiruan supaya A, B, C bisa bekerja tanpa saling menunggu.

- make_instance()      : instance sintetis berbentuk sama dengan file 3W (untuk loader, preprocess, window).
- make_timeline()      : garis waktu label saja (untuk uji metrik dan alarm).
- proba_stream()       : aliran probabilitas tiruan dengan delay dan alarm palsu yang kita tentukan sendiri,
                         jadi jawaban metriknya diketahui pasti.
- DummyModel           : 'model' satu baris untuk walking skeleton.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ewa.contracts import ALL_SENSORS, N_CLASSES, STEP_S, TRANSIENT_OFFSET, Timeline
from ewa.data.loader import make_timeline as _timeline_from_class


def class_column(n_unlabeled: int, n_normal: int, n_transient: int, n_steady: int, k: int) -> np.ndarray:
    """Kolom `class` dengan pola 3W: tanpa label -> normal -> transient (100+k) -> steady (k)."""
    return np.concatenate([np.full(n_unlabeled, np.nan), np.zeros(n_normal),
                           np.full(n_transient, TRANSIENT_OFFSET + k), np.full(n_steady, k)])


def make_timeline(k: int = 8, n_unlabeled: int = 600, n_normal: int = 3600, n_transient: int = 1800,
                  n_steady: int = 600, well: str = "WELL-S01", instance: str = "synthetic") -> Timeline:
    cls = class_column(n_unlabeled, n_normal, n_transient, n_steady, k)
    return _timeline_from_class(cls, instance, well, k)


def make_instance(k: int = 8, n_unlabeled: int = 600, n_normal: int = 3600, n_transient: int = 1800,
                  n_steady: int = 600, seed: int = 0, drift: float = 5.0,
                  empty_sensors: tuple[str, ...] = ("QBS", "PT-P")) -> pd.DataFrame:
    """Instance sintetis: derau putih, lalu sensor tekanan/suhu bergeser pelan selama transient."""
    rng = np.random.default_rng(seed)
    cls = class_column(n_unlabeled, n_normal, n_transient, n_steady, k)
    n = len(cls)
    idx = pd.date_range("2020-01-01", periods=n, freq="s", name="timestamp")
    df = pd.DataFrame(rng.normal(0, 1, (n, len(ALL_SENSORS))), index=idx, columns=ALL_SENSORS)
    ramp = np.zeros(n)
    t0 = n_unlabeled + n_normal
    ramp[t0: t0 + n_transient] = np.linspace(0, drift, n_transient)  # pergeseran bertahap
    ramp[t0 + n_transient:] = drift
    for s in ("P-TPT", "T-TPT", "P-MON-CKP"):
        df[s] += ramp
    for s in [c for c in ALL_SENSORS if c.startswith("ESTADO-")]:
        df[s] = 1.0  # katup terbuka terus
    df["ABER-CKP"] = 50.0
    df["ABER-CKGL"] = 30.0
    df[list(empty_sensors)] = np.nan  # sensor kosong total, seperti data nyata
    df["class"] = cls
    df["state"] = np.where(np.isnan(cls), np.nan, 0.0)
    return df


def proba_stream(tl: Timeline, delay_s: int | None = 300, fa_at: tuple[int, ...] = (), fa_len_s: int = 120,
                 pred_class: int | None = None, low: float = 0.05, high: float = 0.95) -> pd.DataFrame:
    """Aliran prediksi tiruan (format kontrak).

    delay_s : detik setelah awal transient saat skor naik (None = tidak pernah naik = missed).
    fa_at   : daftar detik awal lonjakan palsu, masing-masing sepanjang fa_len_s.
    """
    t = np.arange(STEP_S - 1, tl.n_seconds, STEP_S)
    p = np.full(len(t), low)
    if delay_s is not None and tl.t_transient is not None:
        p[t >= tl.t_transient + delay_s] = high
    for a in fa_at:
        p[(t >= a) & (t < a + fa_len_s)] = high
    df = pd.DataFrame({"instance": tl.instance, "t": t, "p_event": p})
    k = tl.event_class if pred_class is None else pred_class
    for c in range(N_CLASSES):
        df[f"p_class_{c}"] = np.where(p > 0.5, 1.0 if c == k else 0.0, 1.0 if c == 0 else 0.0)
    return df


class DummyModel:
    """Model tiruan: skor = simpangan rata-rata nilai ternormalisasi. Cukup untuk menguji pipa ujung ke ujung."""

    def predict_frame(self, instance: str, value: np.ndarray, warmup_s: int = 180) -> pd.DataFrame:
        t = np.arange(warmup_s - 1, len(value), STEP_S)
        dev = np.abs(pd.DataFrame(value).rolling(60, min_periods=1).mean().to_numpy()).max(1)[t]
        df = pd.DataFrame({"instance": instance, "t": t, "p_event": np.clip(dev / 4.0, 0, 1)})
        for c in range(N_CLASSES):
            df[f"p_class_{c}"] = np.nan
        return df
