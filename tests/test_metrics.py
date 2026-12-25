"""Uji metrik pada garis waktu sintetis yang jawabannya diketahui pasti."""
import numpy as np
import pandas as pd

from ewa.alarm.logic import run_alarm
from ewa.metrics.events import bootstrap_by_well, evaluate_instance, summarize
from ewa.mocks.synthetic import make_timeline, proba_stream

# garis waktu: 600 s tanpa label, 3600 s normal, transient mulai 4200, steady mulai 6000
TL = make_timeline(k=8, n_unlabeled=600, n_normal=3600, n_transient=1800, n_steady=600)


def ep(*rows):
    return pd.DataFrame(rows, columns=["t_start", "t_end", "pred_class"]).astype(int)


def test_lead_time_and_delay_exact():
    r = evaluate_instance(TL, ep((4500, 6500, 8)))  # alarm 300 s setelah transient mulai
    assert r["kind"] == "lead_time" and r["detected"]
    assert r["delay_min"] == 5.0 and r["lead_min"] == 25.0
    assert np.isclose(r["frac_transient"], 300 / 1800)
    assert r["false_alarms"] == 0


def test_alarm_before_transient_is_false_alarm_not_detection():
    r = evaluate_instance(TL, ep((3000, 3100, 8)))
    assert r["false_alarms"] == 1 and not r["detected"] and not r["carried"]


def test_carried_alarm_is_not_credited():
    r = evaluate_instance(TL, ep((4000, 5000, 8)))  # mulai saat normal, masih menyala saat transient mulai
    assert r["false_alarms"] == 1 and r["carried"] and not r["detected"]


def test_alarm_after_steady_is_late_missed():
    r = evaluate_instance(TL, ep((6100, 6200, 8)))
    assert not r["detected"] and r["late"] and np.isnan(r["lead_min"])


def test_alarm_in_unlabeled_area_not_counted():
    r = evaluate_instance(TL, ep((100, 200, 8)))
    assert r["false_alarms"] == 0


def test_alarm_from_unlabeled_into_normal_is_false_alarm():
    r = evaluate_instance(TL, ep((100, 3000, 8)))  # mulai tanpa label, masih menyala 2400 s saat normal
    assert r["false_alarms"] == 1 and np.isclose(r["alarm_frac_normal"], 2401 / 3600)


def test_always_on_alarm_is_penalised_not_rewarded():
    r = evaluate_instance(TL, ep((100, 6500, 8)))  # menyala terus dari awal sampai akhir
    assert r["false_alarms"] == 1 and r["carried"] and not r["detected"]
    assert r["alarm_frac_normal"] == 1.0


def test_class_correct_is_second_tier():
    r = evaluate_instance(TL, ep((4300, 4400, 7), (5000, 5100, 8)))  # alarm pertama salah kelas
    assert r["lead_min"] == (6000 - 4300) / 60 and r["cls_lead_min"] == (6000 - 5000) / 60


def test_censored_event_has_delay_but_no_lead():
    tl = make_timeline(k=7, n_steady=0)
    r = evaluate_instance(tl, ep((4800, 5000, 7)))
    assert r["kind"] == "censored" and r["delay_min"] == 10.0 and np.isnan(r["lead_min"])


def test_no_onset_class_reports_first_alarm_only():
    tl = make_timeline(k=4, n_normal=0, n_transient=0, n_steady=3000)
    r = evaluate_instance(tl, ep((900, 1000, 4)))
    assert r["kind"] == "no_onset" and r["detected"] and r["first_alarm_min"] == 5.0


def test_false_alarm_rate_per_well_day():
    tl = make_timeline(k=0, n_unlabeled=0, n_normal=86400, n_transient=0, n_steady=0)  # tepat 1 hari normal
    r = evaluate_instance(tl, ep((1000, 1100, -1), (50000, 50100, -1)))
    s = summarize(pd.DataFrame([r]))
    assert s["fa_per_well_day"] == 2.0


def test_end_to_end_stream_to_metric():
    pred = proba_stream(TL, delay_s=300, fa_at=(2000,))
    r = evaluate_instance(TL, run_alarm(pred, theta=0.5, k=3))
    assert r["false_alarms"] == 1 and r["detected"]
    assert 5.0 <= r["delay_min"] <= 5.0 + 3 * 10 / 60 + 0.2  # 300 s + k langkah persistence


def test_bootstrap_runs_and_brackets_estimate():
    rows = []
    for w in range(6):
        tl = make_timeline(well=f"W{w}", instance=f"i{w}")
        rows.append(evaluate_instance(tl, run_alarm(proba_stream(tl, delay_s=120 * (w + 1)), 0.5, 1)))
    ci = bootstrap_by_well(pd.DataFrame(rows), n_boot=200)
    lo, est, hi = ci.loc["median_lead_min", ["ci_low", "estimate", "ci_high"]]
    assert lo <= est <= hi
