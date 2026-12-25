"""Loader instance 3W 2.0.0 (satu file Parquet = satu instance)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from ewa.contracts import (
    PHASE_NORMAL,
    PHASE_STEADY,
    PHASE_TRANSIENT,
    PHASE_UNLABELED,
    TRANSIENT_OFFSET,
    Timeline,
)


def parse_name(path: str | Path) -> dict:
    """Ambil kelas (nama folder), sumber, dan sumur dari path. Contoh: 8/WELL-00019_2012...parquet."""
    p = Path(path)
    name = p.name
    if name.startswith("WELL"):
        source, well = "real", name.split("_")[0]
    elif name.startswith("SIMULATED"):
        source, well = "simulated", "SIMULATED"
    else:
        source, well = "drawn", "DRAWN"
    return {"instance": name, "class_folder": int(p.parent.name), "source": source, "well": well}


def list_instances(root: str | Path) -> pd.DataFrame:
    """Daftar semua instance di folder dataset (subfolder 0..9)."""
    rows = [parse_name(p) | {"path": str(p)} for p in sorted(Path(root).glob("[0-9]/*.parquet"))]
    return pd.DataFrame(rows)


def read_instance(path: str | Path, columns: list[str] | None = None) -> pd.DataFrame:
    """Baca satu instance. Index = timestamp (1 Hz). Label Int64 diubah ke float supaya NaN mudah."""
    df = pd.read_parquet(path, columns=columns)
    for c in ("class", "state"):
        if c in df.columns:
            df[c] = df[c].astype("float64")
    return df


def phase_from_class(cls: np.ndarray) -> np.ndarray:
    """Ubah kolom `class` menjadi fase: normal 0, transient 1, steady 2, tanpa label -1."""
    phase = np.full(len(cls), PHASE_UNLABELED, dtype=np.int8)
    phase[cls == 0] = PHASE_NORMAL
    phase[cls >= TRANSIENT_OFFSET] = PHASE_TRANSIENT
    phase[(cls > 0) & (cls < TRANSIENT_OFFSET)] = PHASE_STEADY
    return phase


def make_timeline(cls: np.ndarray, instance: str, well: str, event_class: int) -> Timeline:
    """Garis waktu label: kapan transient dan steady mulai (detik sejak awal instance)."""
    phase = phase_from_class(np.asarray(cls, dtype="float64"))
    i_tr = np.flatnonzero(phase == PHASE_TRANSIENT)
    i_st = np.flatnonzero(phase == PHASE_STEADY)
    return Timeline(
        instance=instance, well=well, event_class=event_class, n_seconds=len(phase), phase=phase,
        t_transient=int(i_tr[0]) if len(i_tr) else None,
        t_steady=int(i_st[0]) if len(i_st) else None,
    )
