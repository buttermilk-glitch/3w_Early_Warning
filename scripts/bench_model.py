"""Ukur jumlah parameter dan latensi inferensi LSTM vs GRU (dasar perbandingan efisiensi, tugas A-G3).

Pakai:  python scripts/bench_model.py
"""
import time

import numpy as np
import torch

from ewa.contracts import LONG_LEN, SENSORS_V0, SHORT_LEN, long_channels, short_channels
from ewa.models.backbone import SeqBackbone, count_parameters

if __name__ == "__main__":
    f = len(SENSORS_V0)
    torch.manual_seed(0)
    xs, xl = torch.randn(1, SHORT_LEN, short_channels(f)), torch.randn(1, LONG_LEN, long_channels(f))
    ml = torch.ones(1, LONG_LEN, dtype=torch.bool)
    print(f"1 window, CPU, {torch.get_num_threads()} thread")
    print(f"{'sel':5s} {'parameter':>10s} {'median ms':>10s} {'p95 ms':>8s}")
    for cell in ("lstm", "gru"):
        m = SeqBackbone(f, cell_type=cell).eval()
        with torch.no_grad():
            for _ in range(5):
                m(xs, xl, ml)  # pemanasan
            ts = []
            for _ in range(50):
                t0 = time.perf_counter()
                m(xs, xl, ml)
                ts.append((time.perf_counter() - t0) * 1000)
        print(f"{cell:5s} {count_parameters(m):>10,d} {np.median(ts):>10.2f} {np.percentile(ts, 95):>8.2f}")
