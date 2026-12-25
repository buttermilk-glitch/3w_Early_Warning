"""Kontrak antarmuka (disepakati di Sesi 0). Semua modul A, B, C hanya bicara lewat bentuk di file ini.

Aturan: mengubah file ini = mengubah kontrak. Butuh PR yang disetujui ketiga anggota.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- konstanta dataset 3W 2.0.0
TRANSIENT_OFFSET = 100  # label transient = label kelas + 100 (dataset.ini)
N_CLASSES = 10  # 0 normal, 1..9 kejadian
CLASS_NAMES = {
    0: "Normal", 1: "Abrupt increase of BSW", 2: "Spurious closure of DHSV", 3: "Severe slugging",
    4: "Flow instability", 5: "Rapid productivity loss", 6: "Quick restriction in PCK",
    7: "Scaling in PCK", 8: "Hydrate in production line", 9: "Hydrate in service line",
}
NO_TRANSIENT = (3, 4)  # dataset.ini: TRANSIENT = False
PHASE_NORMAL, PHASE_TRANSIENT, PHASE_STEADY, PHASE_UNLABELED = 0, 1, 2, -1

# 27 variabel sensor (urutan sama dengan file Parquet)
ALL_SENSORS = [
    "ABER-CKGL", "ABER-CKP", "ESTADO-DHSV", "ESTADO-M1", "ESTADO-M2", "ESTADO-PXO", "ESTADO-SDV-GL",
    "ESTADO-SDV-P", "ESTADO-W1", "ESTADO-W2", "ESTADO-XO", "P-ANULAR", "P-JUS-BS", "P-JUS-CKGL",
    "P-JUS-CKP", "P-MON-CKGL", "P-MON-CKP", "P-MON-SDV-P", "P-PDG", "PT-P", "P-TPT", "QBS", "QGL",
    "T-JUS-CKP", "T-MON-CKP", "T-PDG", "T-TPT",
]
# Sensor v0 untuk pengembangan. Daftar final dipilih HANYA dari fold training (lihat PROTOCOL.md 4.2).
# Tujuh sensor dibuang karena kosong di >= 98,7% instance real (audit, results/audit_summary.md).
DROPPED_SENSORS = ["P-JUS-BS", "QBS", "PT-P", "P-MON-SDV-P", "T-MON-CKP", "P-JUS-CKP", "P-MON-CKGL"]
SENSORS_V0 = [s for s in ALL_SENSORS if s not in DROPPED_SENSORS]  # 20 sensor
VALVE_SENSORS = [s for s in SENSORS_V0 if s.startswith("ESTADO-")]  # status katup, untuk saringan operasi
CHOKE_SENSORS = ["ABER-CKP", "ABER-CKGL"]

# ---------------------------------------------------------------- ukuran window (detik / menit)
STEP_S = 10  # satu keluaran model tiap 10 detik
SHORT_LEN = 180  # cabang pendek: 180 detik terakhir, 1 Hz
LONG_LEN = 360  # cabang panjang: 360 ringkasan per menit terakhir (6 jam)
LONG_STATS = ("mean", "std", "slope", "missfrac")  # ringkasan per menit per sensor


def short_channels(n_sensors: int) -> int:
    """Kanal cabang pendek = nilai + indikator missing + indikator frozen."""
    return 3 * n_sensors


def long_channels(n_sensors: int) -> int:
    """Kanal cabang panjang = 4 ringkasan per sensor."""
    return len(LONG_STATS) * n_sensors


@dataclass
class WindowBatch:
    """Masukan model. Semua array kausal: baris terakhir = waktu prediksi t.

    x_short : (B, SHORT_LEN, 3F)   float32
    x_long  : (B, LONG_LEN, 4F)    float32
    m_long  : (B, LONG_LEN)        bool, True = menit itu ada datanya (riwayat pendek => False di depan)
    t_end   : (B,)                 detik sejak awal instance
    y_event/y_class/y_phase : (B,) label di ujung window; -1 = tanpa label (jangan dihitung loss/metrik)
    """

    x_short: np.ndarray
    x_long: np.ndarray
    m_long: np.ndarray
    t_end: np.ndarray
    y_event: np.ndarray | None = None
    y_class: np.ndarray | None = None
    y_phase: np.ndarray | None = None

    def check(self, n_sensors: int) -> None:
        b = len(self.t_end)
        assert self.x_short.shape == (b, SHORT_LEN, short_channels(n_sensors)), self.x_short.shape
        assert self.x_long.shape == (b, LONG_LEN, long_channels(n_sensors)), self.x_long.shape
        assert self.m_long.shape == (b, LONG_LEN) and self.m_long.dtype == bool
        assert np.isfinite(self.x_short).all() and np.isfinite(self.x_long).all(), "tidak boleh ada NaN"


# ---------------------------------------------------------------- keluaran model -> masukan alarm
PRED_COLS = ["instance", "t", "p_event"] + [f"p_class_{k}" for k in range(N_CLASSES)]


def check_prediction_frame(df: pd.DataFrame) -> None:
    """Format file prediksi (results/predictions/*.parquet). Satu baris per keluaran model.

    instance : nama file instance      t : detik sejak awal instance (kelipatan STEP_S, naik)
    p_event  : skor ada kejadian, 0..1 (EWMA boleh skor monoton, tidak harus terkalibrasi)
    p_class_k: probabilitas kelas k, jumlah = 1. Metode tanpa kelas (EWMA) mengisi NaN semua.
    """
    missing = [c for c in PRED_COLS if c not in df.columns]
    assert not missing, f"kolom hilang: {missing}"
    assert df["p_event"].between(0, 1).all(), "p_event harus 0..1"
    for _, g in df.groupby("instance", sort=False):
        assert g["t"].is_monotonic_increasing, "t harus naik per instance"


# ---------------------------------------------------------------- keluaran alarm -> masukan metrik
EPISODE_COLS = ["instance", "t_start", "t_end", "pred_class"]  # satu baris per episode alarm


@dataclass
class Timeline:
    """Garis waktu label satu instance (dibuat dari kolom `class`). Waktu dalam detik sejak awal."""

    instance: str
    well: str
    event_class: int  # nomor folder kelas (0..9)
    n_seconds: int
    phase: np.ndarray  # (n_seconds,) nilai PHASE_*
    t_transient: int | None  # detik pertama berlabel transient (None bila tidak ada)
    t_steady: int | None  # detik pertama berlabel steady (None bila tidak ada = tersensor kanan)

    @property
    def normal_seconds(self) -> int:
        return int((self.phase == PHASE_NORMAL).sum())
