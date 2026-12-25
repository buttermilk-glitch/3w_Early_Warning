"""Uji logika alarm: persistence, penggabungan episode, saringan operasi."""
import numpy as np

from ewa.alarm.logic import alarm_on, suppress_from_sensors, suppress_from_state, to_episodes
from ewa.alarm.threshold import select_at_budget, tradeoff_curve
from ewa.mocks.synthetic import make_timeline, proba_stream


def test_persistence_needs_k_consecutive():
    p = np.array([0.9, 0.9, 0.1, 0.9, 0.9, 0.9])
    assert alarm_on(p, 0.5, 3).tolist() == [False, False, False, False, False, True]
    assert alarm_on(p, 0.5, 1).tolist() == [True, True, False, True, True, True]


def test_episodes_merge_short_gaps():
    t = np.arange(0, 3000, 10)
    on = np.zeros(len(t), dtype=bool)
    on[10:20] = True   # 100..190
    on[25:30] = True   # 250..290, jeda 60 s -> digabung
    on[200:210] = True  # 2000.., jeda jauh -> episode baru
    ep = to_episodes(t, on, merge_gap_s=600)
    assert ep[["t_start", "t_end"]].values.tolist() == [[100, 290], [2000, 2090]]


def test_sensor_filter_only_looks_back():
    valves = np.ones((1000, 2))
    valves[500:, 0] = 0  # katup menutup di detik 500
    sup = suppress_from_sensors(valves, np.full((1000, 1), 50.0), hold_s=100)
    assert not sup[:500].any() and sup[500:600].all() and not sup[600:].any()


def test_state_filter_is_oracle():
    state = np.array([np.nan, 0, 0, 7, 7, 0])
    assert suppress_from_state(state).tolist() == [False, False, False, True, True, False]


def test_threshold_selection_respects_budget():
    tls, preds = {}, {}
    for i in range(4):
        tl = make_timeline(well=f"W{i}", instance=f"i{i}", n_normal=7200)
        tls[tl.instance] = tl
        preds[tl.instance] = proba_stream(tl, delay_s=300, fa_at=(1500, 4000), fa_len_s=40, high=0.9)
    curve = tradeoff_curve(preds, tls, thetas=[0.5], ks=(1, 6))
    # lonjakan palsu 40 s (4 keluaran): lolos dengan k=1, tersaring dengan k=6
    assert curve.loc[curve.k == 1, "fa_per_well_day"].iloc[0] > 0
    assert curve.loc[curve.k == 6, "fa_per_well_day"].iloc[0] == 0
    assert select_at_budget(curve, budget=0.5)["k"] == 6
    always_on = curve.assign(alarm_frac_normal=0.9)  # alarm menyala 90% waktu normal -> ditolak
    assert select_at_budget(always_on, budget=0.5) is None
