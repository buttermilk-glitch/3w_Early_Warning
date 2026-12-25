"""Uji kausalitas: mengubah MASA DEPAN tidak boleh mengubah keluaran pada waktu t."""
import numpy as np
import torch

from ewa.contracts import SENSORS_V0
from ewa.mocks.synthetic import make_instance
from ewa.models.backbone import SeqBackbone
from ewa.preprocess.causal import Scaler, preprocess_instance
from ewa.windows.multiscale import make_windows

T_CUT = 5000  # detik pemotongan


def _pre(df, scaler):
    return preprocess_instance(df, SENSORS_V0, scaler)


def test_preprocess_and_windows_do_not_see_future():
    df = make_instance(seed=1)
    scaler = Scaler.fit([df], SENSORS_V0)
    changed = df.copy()
    changed.iloc[T_CUT + 1:, :20] += 100.0  # rusak semua data setelah T_CUT
    a, b = _pre(df, scaler), _pre(changed, scaler)
    for key in a:
        assert np.array_equal(a[key][: T_CUT + 1], b[key][: T_CUT + 1]), key
    wa, wb = make_windows(a), make_windows(b)
    keep = wa.t_end <= T_CUT
    assert np.array_equal(wa.x_short[keep], wb.x_short[keep])
    assert np.array_equal(wa.x_long[keep], wb.x_long[keep])


def test_imputation_never_backfills():
    df = make_instance(seed=2)
    df.iloc[:100, df.columns.get_loc("P-TPT")] = np.nan  # kosong di awal
    pre = _pre(df, Scaler.fit([df], SENSORS_V0))
    j = SENSORS_V0.index("P-TPT")
    assert (pre["value"][:100, j] == 0).all() and (pre["missing"][:100, j] == 1).all()


def test_rnn_is_unidirectional():
    for cell in ("lstm", "gru"):
        m = SeqBackbone(len(SENSORS_V0), cell_type=cell)
        assert not m.short.rnn.bidirectional and not m.long.rnn.bidirectional


def test_model_output_at_t_ignores_later_rows():
    """Keluaran RNN pada langkah i tidak berubah bila langkah sesudahnya diubah."""
    torch.manual_seed(0)
    m = SeqBackbone(len(SENSORS_V0), cell_type="gru").eval()
    x = torch.randn(1, 180, 3 * len(SENSORS_V0))
    y = x.clone()
    y[:, 100:] += 5.0
    z1, z2 = m.short.proj(x), m.short.proj(y)
    h1, h2 = m.short.rnn(z1)[0], m.short.rnn(z2)[0]
    assert torch.allclose(h1[:, :100], h2[:, :100], atol=1e-6)
