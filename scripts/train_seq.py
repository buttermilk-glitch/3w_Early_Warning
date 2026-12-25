"""Latih backbone LSTM/GRU. Dengan --synthetic, loop diuji tanpa data (beberapa detik di CPU).

Pakai:  python scripts/train_seq.py --cell lstm --synthetic
Pemilik: C (kode), A (konfigurasi dan hasil GRU). Lihat docs/langkah_rinci.md bagian C3 untuk
langkah menghubungkan skrip ini ke data asli dan menulis file prediksi per fold.
"""
import argparse
import time

import numpy as np
import torch
from torch.utils.data import DataLoader, WeightedRandomSampler

from ewa.contracts import SENSORS_V0
from ewa.data.loader import phase_from_class
from ewa.mocks.synthetic import make_instance
from ewa.models.backbone import SeqBackbone, count_parameters
from ewa.models.train import fit
from ewa.preprocess.causal import Scaler, preprocess_instance
from ewa.windows.lazy import LazyWindowDataset


def synthetic_items(seeds) -> list[dict]:
    """Instance sintetis dalam bentuk yang diminta LazyWindowDataset."""
    out = []
    for s in seeds:
        df = make_instance(k=8, seed=s, n_normal=1800, n_transient=1200, n_steady=600)
        pre = preprocess_instance(df, SENSORS_V0, Scaler.fit([df], SENSORS_V0))
        ph = phase_from_class(df["class"].to_numpy())
        out.append({"pre": pre, "phase": ph, "event_class": 8, "well": f"WELL-S{s % 3}",
                    "t_steady": int(np.flatnonzero(ph == 2)[0])})
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", default="lstm", choices=["lstm", "gru"])
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--hidden", type=int, default=64)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    if not args.synthetic:
        raise SystemExit("Jalur data asli dikerjakan di tugas C3 (lihat docs/langkah_rinci.md). Pakai --synthetic.")
    torch.manual_seed(args.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    ds = LazyWindowDataset(synthetic_items(range(4)), step_s=60)
    sampler = WeightedRandomSampler(ds.sample_weights(), num_samples=len(ds), replacement=True)  # seimbang
    train = DataLoader(ds, batch_size=32, sampler=sampler)
    val = DataLoader(LazyWindowDataset(synthetic_items(range(4, 6)), step_s=60), batch_size=64)
    model = SeqBackbone(len(SENSORS_V0), cell_type=args.cell, hidden=args.hidden).to(device)
    t0 = time.time()
    hist = fit(model, train, val, epochs=args.epochs, device=device)
    print(f"{args.cell}: {count_parameters(model):,} parameter | {len(hist)} epoch | {time.time() - t0:.1f} s | "
          f"loss train {hist[0]['train']:.3f} -> {hist[-1]['train']:.3f} | val {hist[-1]['val']:.3f}")
