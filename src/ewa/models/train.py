"""Loss multi-task, loop pelatihan, kalibrasi suhu. Sengaja pendek supaya mudah dibaca dan diubah."""
from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from ewa.contracts import PHASE_TRANSIENT


def focal_bce(logit: torch.Tensor, target: torch.Tensor, gamma: float = 2.0) -> torch.Tensor:
    """Focal loss biner: contoh yang sudah mudah diberi bobot kecil (untuk data tidak seimbang)."""
    bce = F.binary_cross_entropy_with_logits(logit, target, reduction="none")
    p_t = torch.exp(-bce)  # probabilitas pada kelas yang benar
    return ((1 - p_t) ** gamma * bce).mean()


def multitask_loss(out: dict, y_event, y_class, y_phase, tts_min, class_weight=None,
                   w=(1.0, 0.5, 0.3, 0.2)) -> tuple[torch.Tensor, dict]:
    """Jumlah berbobot 4 loss. Window tanpa label (y = -1) dan tts tak diketahui (NaN) dilewati.

    tts_min: menit menuju steady, hanya ada untuk window transient pada kejadian yang mencapai steady.
    """
    ok = y_event >= 0
    l_event = focal_bce(out["event"][ok], y_event[ok].float())
    l_class = F.cross_entropy(out["cls"][ok], y_class[ok], weight=class_weight)
    l_phase = F.cross_entropy(out["phase"][ok], y_phase[ok])
    has_tts = ok & (y_phase == PHASE_TRANSIENT) & torch.isfinite(tts_min)
    l_tts = (F.huber_loss(out["tts"][has_tts], torch.log1p(tts_min[has_tts]))
             if has_tts.any() else out["tts"].sum() * 0)
    total = w[0] * l_event + w[1] * l_class + w[2] * l_phase + w[3] * l_tts
    return total, {"event": l_event.item(), "class": l_class.item(), "phase": l_phase.item(),
                   "tts": float(l_tts.detach())}


def train_one_epoch(model: nn.Module, loader, optimizer, device="cpu", class_weight=None) -> float:
    """Satu epoch. `loader` menghasilkan dict tensor: x_short, x_long, m_long, y_event, y_class, y_phase, tts."""
    model.train()
    losses = []
    for b in loader:
        b = {k: v.to(device) for k, v in b.items()}
        out = model(b["x_short"], b["x_long"], b["m_long"])
        loss, _ = multitask_loss(out, b["y_event"], b["y_class"], b["y_phase"], b["tts"], class_weight)
        optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)  # cegah gradien meledak pada RNN
        optimizer.step()
        losses.append(loss.item())
    return float(np.mean(losses))


@torch.no_grad()
def evaluate_loss(model: nn.Module, loader, device="cpu") -> float:
    """Loss validasi (sumur validasi, bukan sumur uji) untuk early stopping."""
    model.eval()
    losses = []
    for b in loader:
        b = {k: v.to(device) for k, v in b.items()}
        out = model(b["x_short"], b["x_long"], b["m_long"])
        losses.append(multitask_loss(out, b["y_event"], b["y_class"], b["y_phase"], b["tts"])[0].item())
    return float(np.mean(losses))


def fit(model, train_loader, val_loader, epochs=30, lr=1e-3, patience=5, device="cpu", class_weight=None):
    """Latih dengan early stopping pada loss validasi per sumur. Mengembalikan riwayat loss."""
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    best, best_state, wait, hist = np.inf, None, 0, []
    for ep in range(epochs):
        tr = train_one_epoch(model, train_loader, opt, device, class_weight)
        va = evaluate_loss(model, val_loader, device)
        hist.append({"epoch": ep, "train": tr, "val": va})
        if va < best - 1e-4:
            best, wait = va, 0
            best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
        else:
            wait += 1
            if wait >= patience:
                break
    if best_state is not None:
        model.load_state_dict(best_state)  # kembali ke bobot terbaik
    return hist


def fit_temperature(logit: torch.Tensor, target: torch.Tensor) -> float:
    """Temperature scaling: satu angka T > 0 yang dipasang di validasi supaya p_event tidak terlalu yakin.

    Hanya satu parameter, jadi aman walau sumur validasi sedikit (isotonic butuh data jauh lebih banyak).
    """
    log_t = torch.zeros(1, requires_grad=True)
    opt = torch.optim.LBFGS([log_t], lr=0.1, max_iter=100)

    def closure():
        opt.zero_grad()
        loss = F.binary_cross_entropy_with_logits(logit / log_t.exp(), target.float())
        loss.backward()
        return loss

    opt.step(closure)
    return float(log_t.exp())
