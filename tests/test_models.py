"""Uji model: bentuk tensor, LSTM vs GRU dari satu backbone, streaming = batch, baseline patuh kontrak."""
import numpy as np
import torch

from ewa.contracts import LONG_LEN, SENSORS_V0, SHORT_LEN, check_prediction_frame, long_channels, short_channels
from ewa.mocks.synthetic import make_instance
from ewa.models.backbone import SeqBackbone, count_parameters, predict_proba
from ewa.models.ewma import EwmaDetector
from ewa.models.rf import RfModel, instance_features
from ewa.models.streaming import StreamingRunner
from ewa.models.train import fit_temperature, multitask_loss
from ewa.preprocess.causal import Scaler, preprocess_instance
from ewa.windows.multiscale import make_windows

F = len(SENSORS_V0)


def _batch(seed=0, **kw):
    df = make_instance(seed=seed, **kw)
    pre = preprocess_instance(df, SENSORS_V0, Scaler.fit([df], SENSORS_V0))
    from ewa.data.loader import phase_from_class
    return df, pre, make_windows(pre, phase_from_class(df["class"].to_numpy()), event_class=8, step_s=60)


def test_window_shapes_follow_contract():
    _, _, b = _batch()
    b.check(F)
    assert b.x_short.shape[1:] == (SHORT_LEN, short_channels(F))
    assert b.x_long.shape[1:] == (LONG_LEN, long_channels(F))


def test_forward_shapes_and_gru_is_smaller():
    _, _, b = _batch()
    n = {}
    for cell in ("lstm", "gru"):
        m = SeqBackbone(F, cell_type=cell).eval()
        out = m(torch.as_tensor(b.x_short), torch.as_tensor(b.x_long), torch.as_tensor(b.m_long))
        assert out["event"].shape == (len(b.t_end),) and out["cls"].shape == (len(b.t_end), 10)
        assert out["phase"].shape == (len(b.t_end), 3)
        n[cell] = count_parameters(m)
    assert n["gru"] < n["lstm"]  # hanya sel rekuren yang berbeda


def test_loss_ignores_unlabeled_windows_and_backprops():
    _, _, b = _batch()
    m = SeqBackbone(F, cell_type="lstm")
    out = m(torch.as_tensor(b.x_short), torch.as_tensor(b.x_long), torch.as_tensor(b.m_long))
    assert (b.y_event == -1).any()  # 600 detik pertama tanpa label
    tts = torch.full((len(b.t_end),), float("nan"))
    loss, parts = multitask_loss(out, torch.as_tensor(b.y_event), torch.as_tensor(b.y_class),
                                 torch.as_tensor(b.y_phase), tts)
    loss.backward()
    assert torch.isfinite(loss) and set(parts) == {"event", "class", "phase", "tts"}


def test_streaming_exact_equals_batch():
    torch.manual_seed(0)
    df, pre, _ = _batch(n_normal=900, n_transient=600, n_steady=200)
    b = make_windows(pre)  # langkah 10 detik
    m = SeqBackbone(F, cell_type="gru").eval()
    ref = predict_proba(m, b.x_short, b.x_long, b.m_long)["p_event"]
    run, got = StreamingRunner(m, mode="exact"), []
    for t in range(len(pre["value"])):
        o = run.push(pre["value"][t], pre["missing"][t], pre["frozen"][t])
        if o is not None:
            got.append((o["t"], o["p_event"]))
    assert [t for t, _ in got] == b.t_end.tolist()
    assert np.allclose([p for _, p in got], ref, atol=1e-5)


def test_streaming_stateful_runs():
    _, pre, _ = _batch(n_normal=300, n_transient=300, n_steady=100)
    run = StreamingRunner(SeqBackbone(F, cell_type="lstm"), mode="stateful")
    outs = [run.push(pre["value"][t], pre["missing"][t], pre["frozen"][t]) for t in range(len(pre["value"]))]
    assert all(0 <= o["p_event"] <= 1 for o in outs if o is not None)


def test_baselines_follow_prediction_contract():
    df, pre, b = _batch()
    normal = (df["class"] == 0).to_numpy()
    ew = EwmaDetector().fit([pre["value"][normal]])
    check_prediction_frame(ew.predict_frame("x", pre["value"], pre["missing"]))
    from ewa.data.loader import phase_from_class
    t, x, y = instance_features(pre, F, phase_from_class(df["class"].to_numpy()), 8, step_s=60)
    assert len(t) == len(x) == len(y) == len(b.t_end)
    check_prediction_frame(RfModel(F, n_estimators=10).fit(x, y).predict_frame("x", t, x))


def test_temperature_scaling_softens_overconfident_logits():
    torch.manual_seed(0)
    y = (torch.rand(500) > 0.5).long()
    logit = (y * 2 - 1) * 1.0 + torch.randn(500) * 3
    assert fit_temperature(logit * 5, y) > 1.0  # logit terlalu yakin -> T > 1
