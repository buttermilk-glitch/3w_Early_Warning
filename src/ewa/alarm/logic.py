"""Logika alarm: dari deret skor menjadi episode alarm. Sama untuk semua metode (EWMA, RF, LSTM, GRU)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ewa.contracts import N_CLASSES, STEP_S


def alarm_on(p: np.ndarray, theta: float, k: int) -> np.ndarray:
    """Alarm menyala pada keluaran ke-i bila k keluaran terakhir (termasuk i) semuanya >= theta."""
    above = (p >= theta).astype(int)
    run = np.convolve(above, np.ones(k, dtype=int), mode="full")[: len(p)]  # jumlah k terakhir
    return run >= k


def to_episodes(t: np.ndarray, on: np.ndarray, merge_gap_s: int = 600,
                pred_class: np.ndarray | None = None) -> pd.DataFrame:
    """Gabungkan keluaran 'menyala' menjadi episode. Jeda <= merge_gap_s dianggap episode yang sama.

    Waktu alarm = t_start episode (saat syarat k terpenuhi pertama kali).
    pred_class per episode = kelas tebakan pada saat alarm pertama menyala (-1 bila metode tanpa kelas).
    """
    idx = np.flatnonzero(on)
    if len(idx) == 0:
        return pd.DataFrame(columns=["t_start", "t_end", "pred_class"]).astype(int)
    rows, start, prev = [], idx[0], idx[0]
    for i in idx[1:]:
        if t[i] - t[prev] > merge_gap_s + STEP_S:  # jeda terlalu panjang -> episode baru
            rows.append((start, prev))
            start = i
        prev = i
    rows.append((start, prev))
    cls = pred_class if pred_class is not None else np.full(len(t), -1)
    return pd.DataFrame({"t_start": [int(t[a]) for a, _ in rows], "t_end": [int(t[b]) for _, b in rows],
                         "pred_class": [int(cls[a]) for a, _ in rows]})


def predicted_class(pred: pd.DataFrame) -> np.ndarray:
    """Kelas kejadian paling mungkin (1..9) per keluaran; -1 bila kolom kelas NaN (EWMA)."""
    p = pred[[f"p_class_{k}" for k in range(1, N_CLASSES)]].to_numpy()
    return np.where(np.isnan(p).all(1), -1, np.nan_to_num(p, nan=-1).argmax(1) + 1)


# ------------------------------------------------------------ saringan operasi rutin (3 varian)
def suppress_none(n: int) -> np.ndarray:
    return np.zeros(n, dtype=bool)


def suppress_from_sensors(valves: np.ndarray, choke: np.ndarray, hold_s: int = 1800,
                          choke_delta: float = 5.0) -> np.ndarray:
    """Varian 'sensor': tahan alarm selama hold_s detik setelah katup berubah status atau choke digeser.

    Hanya memakai sinyal yang tersedia real-time (ESTADO-*, ABER-CKP/CKGL), dan hanya melihat ke belakang.
    valves: (n_detik, n_katup), choke: (n_detik, n_choke); NaN dianggap tidak berubah.
    """
    dv = np.abs(np.diff(np.nan_to_num(valves, nan=0.0), axis=0, prepend=np.nan_to_num(valves[:1], nan=0.0))) > 0
    dc = np.abs(np.diff(np.nan_to_num(choke, nan=0.0), axis=0, prepend=np.nan_to_num(choke[:1], nan=0.0)))
    changed = dv.any(1) | (dc > choke_delta).any(1)
    # perpanjang ke depan: detik t ditahan bila ada perubahan pada (t - hold_s, t]
    since = np.convolve(changed.astype(int), np.ones(hold_s, dtype=int), mode="full")[: len(changed)]
    return since > 0


def suppress_from_state(state: np.ndarray) -> np.ndarray:
    """Varian 'oracle': tahan alarm saat anotasi ahli `state` bukan 0 (Open). BATAS ATAS, bukan hasil utama."""
    return ~np.isnan(state) & (state != 0)


def run_alarm(pred: pd.DataFrame, theta: float, k: int, suppress: np.ndarray | None = None,
              merge_gap_s: int = 600) -> pd.DataFrame:
    """Satu instance: prediksi (kontrak) -> episode alarm. `suppress` berindeks detik."""
    t = pred["t"].to_numpy()
    p = pred["p_event"].to_numpy().copy()
    if suppress is not None:
        p[suppress[t]] = 0.0  # selama ditahan, skor dianggap nol
    ep = to_episodes(t, alarm_on(p, theta, k), merge_gap_s, predicted_class(pred))
    ep.insert(0, "instance", pred["instance"].iloc[0] if len(pred) else "")
    return ep
