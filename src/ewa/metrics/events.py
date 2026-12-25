"""Metrik tingkat kejadian. Definisi lengkap dan kasus tepi ada di PROTOCOL.md bagian 5.

Semua waktu dalam detik sejak awal instance. Sebuah alarm = awal sebuah episode (t_start).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ewa.contracts import NO_TRANSIENT, PHASE_NORMAL, PHASE_UNLABELED, Timeline

DAY = 86400.0


def evaluate_instance(tl: Timeline, episodes: pd.DataFrame) -> dict:
    """Nilai satu instance: alarm palsu pada periode normal + deteksi kejadian (bila ada)."""
    starts = episodes["t_start"].to_numpy(dtype=int)
    ends = episodes["t_end"].to_numpy(dtype=int)
    cls = episodes["pred_class"].to_numpy(dtype=int)
    row = {"instance": tl.instance, "well": tl.well, "event_class": tl.event_class,
           "normal_days": tl.normal_seconds / DAY}

    # --- alarm palsu: episode yang MULAI saat label = normal, ATAU mulai di area tanpa label lalu masih
    #     menyala ketika periode normal berjalan. Episode yang seluruhnya di area tanpa label: tidak dihitung.
    normal_s = [int((tl.phase[a: b + 1] == PHASE_NORMAL).sum()) for a, b in zip(starts, ends, strict=True)]
    is_fa = np.array([tl.phase[a] == PHASE_NORMAL or (tl.phase[a] == PHASE_UNLABELED and n > 0)
                      for a, n in zip(starts, normal_s, strict=True)], dtype=bool)
    row["false_alarms"] = int(is_fa.sum())
    on_normal = sum(normal_s)
    row["alarm_frac_normal"] = on_normal / max(tl.normal_seconds, 1)  # beban alarm: porsi waktu normal menyala

    # --- jenis kejadian
    if tl.t_transient is None:
        if tl.event_class in NO_TRANSIENT and tl.t_steady is not None:
            # kelas 3/4: tidak ada awal kejadian di rekaman -> hanya 'terdeteksi atau tidak' + waktu alarm pertama
            hit = starts[starts >= tl.t_steady]
            row |= {"kind": "no_onset", "detected": bool(len(hit)),
                    "first_alarm_min": (hit[0] - tl.t_steady) / 60 if len(hit) else np.nan}
        else:
            row["kind"] = "normal"
        return row

    t_tr, t_st = tl.t_transient, tl.t_steady
    censored = t_st is None  # rekaman berakhir sebelum steady
    t_stop = tl.n_seconds if censored else t_st
    in_win = (starts >= t_tr) & (starts < t_stop)  # alarm sah: mulai di dalam transient
    row |= {"kind": "censored" if censored else "lead_time", "detected": bool(in_win.any()),
            "transient_min": (t_stop - t_tr) / 60,
            # alarm palsu yang masih menyala saat transient mulai: TIDAK dihitung sebagai deteksi
            "carried": bool(((starts < t_tr) & (ends >= t_tr)).any()),
            "late": bool(not in_win.any() and not censored and (starts >= t_st).any())}

    def timing(mask: np.ndarray, prefix: str) -> dict:
        if not mask.any():
            return {f"{prefix}delay_min": np.nan, f"{prefix}lead_min": np.nan, f"{prefix}frac_transient": np.nan}
        t_alarm = starts[mask][0]
        return {f"{prefix}delay_min": (t_alarm - t_tr) / 60,  # detection delay dari awal transient
                f"{prefix}lead_min": np.nan if censored else (t_st - t_alarm) / 60,  # lead time ke steady
                f"{prefix}frac_transient": np.nan if censored else (t_alarm - t_tr) / (t_st - t_tr)}

    row |= timing(in_win, "")  # tingkat 1: deteksi, kelas apa pun
    row |= timing(in_win & (cls == tl.event_class), "cls_")  # tingkat 2: kelas tebakan tepat
    return row


def summarize(rows: pd.DataFrame) -> dict:
    """Ringkasan satu kumpulan instance (mis. satu fold uji, atau satu kelas)."""
    ev = rows[rows["kind"].isin(["lead_time", "censored"])]
    lt = rows[rows["kind"] == "lead_time"]
    days = rows["normal_days"].sum()
    return {
        "n_wells": rows["well"].nunique(), "normal_days": days,
        "fa_per_well_day": rows["false_alarms"].sum() / days if days > 0 else np.nan,
        "alarm_frac_normal": float(np.average(rows["alarm_frac_normal"], weights=rows["normal_days"]))
        if days > 0 else np.nan,
        "n_events": len(ev), "detection_rate": ev["detected"].mean() if len(ev) else np.nan,
        "median_delay_min": ev["delay_min"].median() if len(ev) else np.nan,
        "n_lead_events": len(lt), "n_lead_detected": int(lt["detected"].sum()) if len(lt) else 0,
        "median_lead_min": lt["lead_min"].median() if len(lt) else np.nan,
        "median_frac_transient": lt["frac_transient"].median() if len(lt) else np.nan,
        "missed": int((~ev["detected"].astype(bool)).sum()) if len(ev) else 0,
        "median_cls_lead_min": lt["cls_lead_min"].median() if len(lt) else np.nan,
    }


CI_KEYS = ("fa_per_well_day", "detection_rate", "median_lead_min", "median_delay_min")


def bootstrap_by_well(rows: pd.DataFrame, n_boot: int = 2000, seed: int = 0, keys=CI_KEYS) -> pd.DataFrame:
    """Interval kepercayaan 95% dengan mengambil ulang SUMUR (bukan instance), karena instance satu sumur mirip."""
    rng = np.random.default_rng(seed)
    wells = rows["well"].unique()
    groups = {w: g for w, g in rows.groupby("well")}
    stats = []
    for _ in range(n_boot):
        pick = rng.choice(wells, size=len(wells), replace=True)
        s = summarize(pd.concat([groups[w] for w in pick], ignore_index=True))
        stats.append([s[k] for k in keys])
    arr = np.array(stats, dtype=float)
    point = summarize(rows)
    return pd.DataFrame({"estimate": [point[k] for k in keys],
                         "ci_low": np.nanpercentile(arr, 2.5, axis=0),
                         "ci_high": np.nanpercentile(arr, 97.5, axis=0)}, index=list(keys))
