"""Window multi-skala kausal.

Cabang pendek : SHORT_LEN detik terakhir pada 1 Hz (nilai + missing + frozen).
Cabang panjang: LONG_LEN menit terakhir, tiap menit diringkas (mean, std, slope, fraksi missing).
Kedua cabang hanya memakai data sampai waktu prediksi t (inklusif).
"""
from __future__ import annotations

import numpy as np

from ewa.contracts import LONG_LEN, SHORT_LEN, STEP_S, WindowBatch


def minute_summaries(value: np.ndarray, missing: np.ndarray) -> np.ndarray:
    """Ringkas tiap menit penuh menjadi 4 angka per sensor. Keluaran (n_menit, 4F).

    Menit ke-m memakai detik [60m, 60m+59]. Menit itu baru 'tersedia' setelah detik 60m+59.
    """
    n_min = len(value) // 60
    v = value[: n_min * 60].reshape(n_min, 60, -1)
    m = missing[: n_min * 60].reshape(n_min, 60, -1)
    mean, std = v.mean(1), v.std(1)
    slope = v[:, -10:].mean(1) - v[:, :10].mean(1)  # selisih rata-rata 10 detik akhir dan awal
    return np.concatenate([mean, std, slope, m.mean(1)], axis=1).astype(np.float32)


def window_at(pre: dict[str, np.ndarray], summ: np.ndarray, t: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Satu window yang berakhir di detik t (inklusif). Dipakai batch maupun streaming."""
    assert t >= SHORT_LEN - 1, "butuh minimal SHORT_LEN detik riwayat"
    sl = slice(t - SHORT_LEN + 1, t + 1)
    x_short = np.concatenate([pre["value"][sl], pre["missing"][sl], pre["frozen"][sl]], axis=1)
    n_avail = (t + 1) // 60  # jumlah menit penuh yang sudah selesai pada detik t
    take = summ[max(0, n_avail - LONG_LEN): n_avail]
    x_long = np.zeros((LONG_LEN, summ.shape[1]), dtype=np.float32)
    m_long = np.zeros(LONG_LEN, dtype=bool)
    if len(take):  # riwayat pendek -> diisi dari belakang, depan tetap nol dan mask False
        x_long[-len(take):] = take
        m_long[-len(take):] = True
    return x_short, x_long, m_long


def _labels(batch: WindowBatch, phase: np.ndarray | None, event_class: int) -> WindowBatch:
    """Label = fase di ujung window; -1 bila tanpa label."""
    if phase is not None:
        ph = phase[batch.t_end].astype(np.int64)
        batch.y_phase = ph
        batch.y_event = np.where(ph < 0, -1, (ph > 0).astype(np.int64))
        batch.y_class = np.where(ph < 0, -1, np.where(ph > 0, event_class, 0))
    return batch


def window_times(n_seconds: int, step_s: int = STEP_S, warmup_s: int = SHORT_LEN) -> np.ndarray:
    """Waktu akhir window satu instance: satu tiap `step_s` detik setelah `warmup_s`."""
    return np.arange(max(warmup_s, SHORT_LEN) - 1, n_seconds, step_s)


def iter_windows(pre: dict[str, np.ndarray], phase: np.ndarray | None = None, event_class: int = 0,
                 step_s: int = STEP_S, warmup_s: int = SHORT_LEN, chunk: int = 512):
    """Hasilkan window per potongan `chunk`. Satu window ~158 kB, jadi jangan disimpan semuanya."""
    summ = minute_summaries(pre["value"], pre["missing"])
    t_all = window_times(len(pre["value"]), step_s, warmup_s)
    for i in range(0, len(t_all), chunk):
        t_end = t_all[i: i + chunk]
        xs, xl, ml = zip(*(window_at(pre, summ, int(t)) for t in t_end), strict=True)
        yield _labels(WindowBatch(np.stack(xs), np.stack(xl), np.stack(ml), t_end), phase, event_class)


def make_windows(pre: dict[str, np.ndarray], phase: np.ndarray | None = None, event_class: int = 0,
                 step_s: int = STEP_S, warmup_s: int = SHORT_LEN) -> WindowBatch:
    """Semua window satu instance sekaligus. Hanya untuk instance pendek, uji, dan notebook."""
    parts = list(iter_windows(pre, phase, event_class, step_s, warmup_s, chunk=10**9))
    return parts[0]
