"""Buat tabel utama dan gambar dari results/*_summary.csv. Pemilik: B (tugas B7). Versi awal.

Pakai:  python scripts/make_figures.py
"""
from pathlib import Path

import pandas as pd

if __name__ == "__main__":
    files = sorted(Path("results").glob("*_summary.csv"))
    if not files:
        raise SystemExit("Belum ada results/*_summary.csv. Jalankan `make baseline` dulu.")
    main = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    main.to_csv("results/main_table.csv", index=False)
    cols = ["method", "filter", "budget", "fa_per_well_day", "n_events", "detection_rate",
            "n_lead_events", "n_lead_detected", "median_lead_min", "n_wells"]
    print(main[cols].round(2).to_string(index=False))
    print("tersimpan: results/main_table.csv  (gambar kurva: lihat ewa.viz.plots.plot_tradeoff, tugas B7)")
