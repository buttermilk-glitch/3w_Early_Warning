"""Backbone sekuens multi-skala. LSTM dan GRU memakai kode yang SAMA, hanya `cell_type` yang beda.

Alur tensor (B = batch, F = jumlah sensor, H = hidden):
  x_short (B,180,3F) -> proyeksi -> RNN searah 2 lapis -> LayerNorm -> pooling atensi -> (B,H)
  x_long  (B,360,4F) -> proyeksi -> RNN searah 1 lapis -> LayerNorm -> pooling atensi -> (B,H)
  gabung (B,2H) -> MLP -> 4 kepala: kejadian (1), kelas (10), fase (3), log-menit menuju steady (1)
Kausal: RNN searah (bukan bidirectional), dan window hanya berisi masa lalu.
"""
from __future__ import annotations

import torch
from torch import nn

from ewa.contracts import N_CLASSES, long_channels, short_channels


class AttnPool(nn.Module):
    """Rata-rata berbobot atas langkah waktu. Bobot dipelajari; langkah ber-mask False diabaikan."""

    def __init__(self, hidden: int):
        super().__init__()
        self.score = nn.Linear(hidden, 1)

    def forward(self, h: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        s = self.score(h).squeeze(-1)  # (B, T)
        if mask is not None:
            s = s.masked_fill(~mask, -1e9)
        w = torch.softmax(s, dim=1).unsqueeze(-1)  # (B, T, 1)
        return (w * h).sum(1)  # (B, H)


class Branch(nn.Module):
    """Satu cabang: proyeksi masukan -> RNN bertumpuk -> LayerNorm -> pooling atensi."""

    def __init__(self, in_ch: int, hidden: int, layers: int, cell_type: str, dropout: float):
        super().__init__()
        rnn = {"lstm": nn.LSTM, "gru": nn.GRU}[cell_type]
        self.proj = nn.Sequential(nn.Linear(in_ch, hidden), nn.ReLU(), nn.Dropout(dropout))
        self.rnn = rnn(hidden, hidden, num_layers=layers, batch_first=True,
                       dropout=dropout if layers > 1 else 0.0, bidirectional=False)
        self.norm = nn.LayerNorm(hidden)
        self.pool = AttnPool(hidden)

    def forward(self, x: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        z = self.proj(x)
        h, _ = self.rnn(z)
        h = self.norm(h + z)  # koneksi residual melewati RNN
        return self.pool(h, mask)


class SeqBackbone(nn.Module):
    def __init__(self, n_sensors: int, cell_type: str = "lstm", hidden: int = 64, short_layers: int = 2,
                 long_layers: int = 1, dropout: float = 0.2, sensor_dropout: float = 0.1,
                 use_long: bool = True):
        super().__init__()
        self.n_sensors, self.sensor_dropout, self.use_long = n_sensors, sensor_dropout, use_long
        self.short = Branch(short_channels(n_sensors), hidden, short_layers, cell_type, dropout)
        self.long = Branch(long_channels(n_sensors), hidden, long_layers, cell_type, dropout)
        self.trunk = nn.Sequential(nn.Linear(2 * hidden, 2 * hidden), nn.ReLU(), nn.Dropout(dropout))
        self.head_event = nn.Linear(2 * hidden, 1)  # logit ada kejadian
        self.head_class = nn.Linear(2 * hidden, N_CLASSES)  # logit kelas 0..9
        self.head_phase = nn.Linear(2 * hidden, 3)  # normal / transient / steady
        self.head_tts = nn.Linear(2 * hidden, 1)  # log(1 + menit menuju steady)

    def _drop_sensors(self, x_short: torch.Tensor) -> torch.Tensor:
        """Saat training, matikan beberapa sensor secara acak: nilai -> 0, indikator missing -> 1."""
        f = self.n_sensors
        drop = torch.rand(x_short.shape[0], 1, f, device=x_short.device) < self.sensor_dropout
        value = x_short[:, :, :f].masked_fill(drop, 0.0)
        miss = torch.maximum(x_short[:, :, f: 2 * f], drop.float().expand(-1, x_short.shape[1], -1))
        return torch.cat([value, miss, x_short[:, :, 2 * f:]], dim=-1)

    def forward(self, x_short: torch.Tensor, x_long: torch.Tensor, m_long: torch.Tensor) -> dict:
        if self.training and self.sensor_dropout > 0:
            x_short = self._drop_sensors(x_short)
        hs = self.short(x_short)
        # menit tanpa riwayat tidak boleh ikut dipooling; bila semua kosong, pakai langkah terakhir saja
        m = m_long.clone()
        m[:, -1] = True
        hl = self.long(x_long, m) if self.use_long else torch.zeros_like(hs)
        z = self.trunk(torch.cat([hs, hl], dim=-1))
        return {"event": self.head_event(z).squeeze(-1), "cls": self.head_class(z),
                "phase": self.head_phase(z), "tts": self.head_tts(z).squeeze(-1)}


def count_parameters(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


@torch.no_grad()
def predict_proba(model: SeqBackbone, x_short, x_long, m_long, temperature: float = 1.0) -> dict:
    """Keluaran untuk kontrak prediksi: p_event (B,), p_class (B,10), menit menuju steady (B,)."""
    model.eval()
    out = model(torch.as_tensor(x_short), torch.as_tensor(x_long), torch.as_tensor(m_long))
    return {"p_event": torch.sigmoid(out["event"] / temperature).numpy(),
            "p_class": torch.softmax(out["cls"] / temperature, dim=-1).numpy(),
            "tts_min": torch.expm1(out["tts"]).clamp(min=0).numpy()}
