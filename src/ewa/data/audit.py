"""Audit metadata: satu baris per instance. Dipakai scripts/run_audit.py."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ewa.contracts import ALL_SENSORS, TRANSIENT_OFFSET
from ewa.data.loader import parse_name, read_instance


def audit_instance(path: str) -> dict:
    """Hitung struktur label, durasi fase, dan kondisi sensor untuk satu instance."""
    info = parse_name(path)
    k = info["class_folder"]
    df = read_instance(path)
    n = len(df)
    # --- urutan segmen label (NaN ditulis -1), contoh: [-1, 0, 108, 8]
    c = np.where(np.isnan(df["class"].to_numpy()), -1, df["class"].to_numpy()).astype(int)
    starts = np.r_[0, np.flatnonzero(np.diff(c)) + 1]
    pattern = ">".join(str(c[s]) for s in starts)
    tr, st = TRANSIENT_OFFSET + k, k
    i_tr = np.flatnonzero(c == tr)
    i_st = np.flatnonzero(c == st) if k > 0 else np.array([], dtype=int)
    first_event = i_tr[0] if len(i_tr) else (i_st[0] if len(i_st) else n)
    row = info | {
        "start": str(df.index[0]), "n_rows": n,
        "gap_rows": int((df.index[-1] - df.index[0]).total_seconds() + 1 - n),  # 0 = 1 Hz tanpa lubang
        "n_unlabeled": int((c == -1).sum()), "n_normal": int((c == 0).sum()),
        "n_transient": int(len(i_tr)), "n_steady": int(len(i_st)),
        "t_transient": int(i_tr[0]) if len(i_tr) else -1,
        "t_steady": int(i_st[0]) if len(i_st) else -1,
        "normal_before_event": int((c[:first_event] == 0).sum()),
        "pattern": pattern,
        "state_counts": json.dumps(
            {str(a): int(b) for a, b in df["state"].value_counts(dropna=False).items()}
        ),
    }
    # --- kondisi sensor: fraksi kosong dan apakah konstan sepanjang instance
    for s in ALL_SENSORS:
        x = df[s].to_numpy(dtype="float64")
        ok = ~np.isnan(x)
        row[f"miss::{s}"] = float(1 - ok.mean())
        row[f"const::{s}"] = bool(ok.any() and np.nanmax(x) == np.nanmin(x))
    return row


def build_metadata(paths: list[str], progress: bool = False) -> pd.DataFrame:
    rows = []
    for i, p in enumerate(paths):
        rows.append(audit_instance(p))
        if progress and i % 200 == 0:
            print(f"  audit {i}/{len(paths)}", flush=True)
    return pd.DataFrame(rows)


def event_role(meta: pd.DataFrame) -> pd.Series:
    """Peran tiap instance dalam evaluasi (PROTOCOL.md bagian 3).

    lead_time   : punya transient DAN steady  -> lead time dan detection delay bisa dihitung
    censored    : punya transient, tanpa steady -> hanya detection delay
    no_onset    : kelas 3/4, seluruh rekaman sudah dalam kejadian -> dilaporkan terpisah
    normal      : folder kelas 0
    unlabeled_event : folder kelas kejadian tetapi semua label normal (banyak di kelas 9)
    """
    role = pd.Series("normal", index=meta.index)
    ev = meta["class_folder"] > 0
    role[ev & (meta.n_transient > 0) & (meta.n_steady > 0)] = "lead_time"
    role[ev & (meta.n_transient > 0) & (meta.n_steady == 0)] = "censored"
    role[ev & (meta.n_transient == 0) & (meta.n_steady > 0)] = "no_onset"
    role[ev & (meta.n_transient == 0) & (meta.n_steady == 0)] = "unlabeled_event"
    return role
