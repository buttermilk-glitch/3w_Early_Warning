"""Gambar dengan gaya seragam. Pemilik: B (tugas B7)."""
from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_tradeoff(curves: dict[str, pd.DataFrame], y: str = "detection_rate", title: str = "") -> plt.Figure:
    """Kurva trade-off: satu garis per metode. Sumbu x = alarm palsu per sumur-hari (skala log)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    for name, c in curves.items():
        c = c.sort_values("fa_per_well_day")
        ax.plot(c["fa_per_well_day"].clip(lower=1e-2), c[y], marker="o", markersize=3, label=name)
    for b in (0.5, 1, 2):  # tiga anggaran protokol
        ax.axvline(b, color="0.7", linewidth=0.8, linestyle="--")
    ax.set_xscale("log")
    ax.set_xlabel("Alarm palsu per sumur-hari")
    ax.set_ylabel({"detection_rate": "Tingkat deteksi", "median_lead_min": "Median lead time (menit)"}.get(y, y))
    ax.set_title(title)
    ax.legend(frameon=False)
    fig.tight_layout()
    return fig
