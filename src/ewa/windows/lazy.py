"""Dataset malas untuk PyTorch: window dibuat saat diminta, bukan disimpan.

Alasan: 3,29 juta window real (langkah 10 s) x ~158 kB = ratusan GB. Yang disimpan hanya array
hasil preprocessing per instance (kecil), lalu window dipotong di __getitem__.
"""
from __future__ import annotations

import numpy as np
import torch
from torch.utils.data import Dataset

from ewa.contracts import PHASE_TRANSIENT
from ewa.windows.multiscale import minute_summaries, window_at, window_times


class LazyWindowDataset(Dataset):
    def __init__(self, items: list[dict], step_s: int = 30, max_normal_per_instance: int | None = None,
                 seed: int = 0):
        """items: daftar dict {pre, phase, event_class, t_steady}. Indeks = pasangan (instance ke-i, detik t).

        max_normal_per_instance: batasi window normal per instance (kelas 0 dan 4 mendominasi data).
        Window tanpa label dibuang di sini, jadi tidak pernah masuk batch.
        """
        rng = np.random.default_rng(seed)
        self.items, self.index = items, []
        for i, it in enumerate(items):
            it["summ"] = minute_summaries(it["pre"]["value"], it["pre"]["missing"])
            t = window_times(len(it["phase"]), step_s)
            ph = it["phase"][t]
            t_lab = t[ph >= 0]
            normal, event = t_lab[it["phase"][t_lab] == 0], t_lab[it["phase"][t_lab] > 0]
            if max_normal_per_instance and len(normal) > max_normal_per_instance:
                normal = rng.choice(normal, max_normal_per_instance, replace=False)
            self.index += [(i, int(x)) for x in np.concatenate([normal, event])]

    def __len__(self) -> int:
        return len(self.index)

    def __getitem__(self, j: int) -> dict:
        i, t = self.index[j]
        it = self.items[i]
        xs, xl, ml = window_at(it["pre"], it["summ"], t)
        ph = int(it["phase"][t])
        known = ph == PHASE_TRANSIENT and it.get("t_steady") is not None
        return {"x_short": torch.from_numpy(xs), "x_long": torch.from_numpy(xl), "m_long": torch.from_numpy(ml),
                "y_event": torch.tensor(int(ph > 0)), "y_class": torch.tensor(it["event_class"] if ph > 0 else 0),
                "y_phase": torch.tensor(ph),
                "tts": torch.tensor((it["t_steady"] - t) / 60.0 if known else float("nan"), dtype=torch.float32)}

    def sample_weights(self) -> np.ndarray:
        """Bobot untuk WeightedRandomSampler: tiap (kelas, sumur) mendapat peluang total yang sama."""
        keys = [(self.items[i]["event_class"] if self.items[i]["phase"][t] > 0 else 0, self.items[i].get("well", ""))
                for i, t in self.index]
        uniq, inv, cnt = np.unique(np.array(keys, dtype=object).astype(str), axis=0, return_inverse=True,
                                   return_counts=True)
        return 1.0 / cnt[inv.ravel()]
