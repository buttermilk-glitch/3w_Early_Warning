"""Inferensi streaming: data datang detik demi detik, keluaran tiap STEP_S detik.

mode="exact"   : menyimpan penyangga (180 detik + 360 ringkasan menit) dan menghitung ulang window.
                 Hasilnya SAMA PERSIS dengan mode batch (diuji di tests/test_models.py).
mode="stateful": cabang panjang membawa hidden state antar menit (satu langkah RNN per menit).
                 Lebih murah, tetapi konteksnya tak terbatas sehingga hasilnya hanya mendekati
                 mode batch. Dipakai untuk pengukuran latensi dan sebagai ablation, bukan hasil utama.
"""
from __future__ import annotations

from collections import deque

import numpy as np
import torch

from ewa.contracts import LONG_LEN, SHORT_LEN, STEP_S
from ewa.models.backbone import SeqBackbone
from ewa.windows.multiscale import minute_summaries


class StreamingRunner:
    def __init__(self, model: SeqBackbone, mode: str = "exact", temperature: float = 1.0):
        self.model, self.mode, self.temperature = model.eval(), mode, temperature
        self.sec = deque(maxlen=SHORT_LEN)  # baris cabang pendek (3F)
        self.minute_buf: list[tuple[np.ndarray, np.ndarray]] = []  # 60 detik yang sedang berjalan
        self.summ = deque(maxlen=LONG_LEN)  # ringkasan menit yang sudah selesai (4F)
        self.h_long = None  # hidden state cabang panjang (mode stateful)
        self.long_out = deque(maxlen=LONG_LEN)  # keluaran RNN per menit (mode stateful)
        self.t = -1

    @torch.no_grad()
    def push(self, value: np.ndarray, missing: np.ndarray, frozen: np.ndarray) -> dict | None:
        """Masukkan satu detik data (masing-masing (F,)). Mengembalikan prediksi tiap STEP_S detik."""
        self.t += 1
        self.sec.append(np.concatenate([value, missing, frozen]))
        self.minute_buf.append((value, missing))
        if len(self.minute_buf) == 60:  # satu menit selesai -> ringkas, lalu kosongkan
            v, m = (np.stack(a) for a in zip(*self.minute_buf, strict=True))
            s = minute_summaries(v, m)[0]
            self.summ.append(s)
            self.minute_buf.clear()
            if self.mode == "stateful":
                self._step_long(s)
        ready = self.t >= SHORT_LEN - 1 and (self.t - (SHORT_LEN - 1)) % STEP_S == 0
        return self._predict() if ready else None

    def _step_long(self, s: np.ndarray) -> None:
        """Satu langkah RNN cabang panjang, hidden state dibawa ke menit berikutnya."""
        br = self.model.long
        z = br.proj(torch.as_tensor(s)[None, None])
        h, self.h_long = br.rnn(z, self.h_long)
        self.long_out.append(br.norm(h + z)[0, 0])

    def _predict(self) -> dict:
        m = self.model
        x_short = torch.as_tensor(np.stack(self.sec))[None]
        hs = m.short(x_short)
        if self.mode == "stateful" and len(self.long_out):
            hl = m.long.pool(torch.stack(list(self.long_out))[None])
        else:  # exact: susun ulang window panjang dari penyangga, sama seperti window_at()
            x_long = torch.zeros(1, LONG_LEN, len(self.summ[0]) if self.summ else m.long.proj[0].in_features)
            mask = torch.zeros(1, LONG_LEN, dtype=torch.bool)
            if self.summ:
                x_long[0, -len(self.summ):] = torch.as_tensor(np.stack(self.summ))
                mask[0, -len(self.summ):] = True
            mask[:, -1] = True
            hl = m.long(x_long, mask)
        z = m.trunk(torch.cat([hs, hl], dim=-1))
        return {"t": self.t,
                "p_event": float(torch.sigmoid(m.head_event(z) / self.temperature)),
                "p_class": torch.softmax(m.head_class(z) / self.temperature, -1)[0].numpy(),
                "tts_min": float(torch.expm1(m.head_tts(z)).clamp(min=0))}
