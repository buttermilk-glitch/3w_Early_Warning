"""Walking skeleton: satu jalur ujung ke ujung yang menghasilkan SATU angka lead time.

Pakai (tanpa data):  python scripts/run_skeleton.py
Pakai (subset dev):  python scripts/run_skeleton.py --data data/3W/dataset --manifest data/dev_subset_manifest.csv
Angka dari skrip ini hanya bukti pipa tersambung. TIDAK BOLEH dilaporkan.
"""
import argparse

import pandas as pd

from ewa.alarm.logic import run_alarm
from ewa.contracts import SENSORS_V0, check_prediction_frame
from ewa.data.loader import make_timeline, read_instance
from ewa.metrics.events import evaluate_instance, summarize
from ewa.mocks.synthetic import DummyModel, make_instance
from ewa.models.ewma import EwmaDetector
from ewa.preprocess.causal import Scaler, preprocess_instance


def load(args) -> list[tuple[str, str, int, pd.DataFrame]]:
    """Daftar (nama, sumur, kelas, DataFrame). Sintetis bila --data tidak diberikan."""
    if not args.data:
        return [(f"syn{i}", f"WELL-S{i % 3}", 8, make_instance(k=8, seed=i)) for i in range(6)]
    man = pd.read_csv(args.manifest)
    return [(r.instance, r.well, r.class_folder, read_instance(f"{args.data}/{r.class_folder}/{r.instance}"))
            for r in man.itertuples()]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="")
    ap.add_argument("--manifest", default="data/dev_subset_manifest.csv")
    ap.add_argument("--model", default="ewma", choices=["ewma", "dummy"])
    ap.add_argument("--theta", type=float, default=0.5)
    ap.add_argument("--k", type=int, default=6)
    args = ap.parse_args()

    items = load(args)
    scaler = Scaler.fit([df for *_, df in items], SENSORS_V0)  # skeleton: semua data dev dipakai
    pres = {n: preprocess_instance(df, SENSORS_V0, scaler) for n, _, _, df in items}
    normal = [pres[n]["value"][(df["class"] == 0).to_numpy()] for n, _, _, df in items]
    model = EwmaDetector().fit([x for x in normal if len(x)]) if args.model == "ewma" else DummyModel()

    rows = []
    for name, well, k, df in items:
        pre = pres[name]
        pred = (model.predict_frame(name, pre["value"], pre["missing"]) if args.model == "ewma"
                else model.predict_frame(name, pre["value"]))
        check_prediction_frame(pred)  # kontrak model -> alarm
        episodes = run_alarm(pred, args.theta, args.k)  # kontrak alarm -> metrik
        rows.append(evaluate_instance(make_timeline(df["class"].to_numpy(), name, well, k), episodes))
    res = pd.DataFrame(rows)
    s = summarize(res)
    print(res[[c for c in ["instance", "kind", "false_alarms", "detected", "delay_min", "lead_min"]
               if c in res.columns]].to_string(index=False))
    print(f"\nSKELETON OK | kejadian {s['n_events']} | terdeteksi {s['detection_rate']:.0%} | "
          f"median lead time {s['median_lead_min']:.1f} menit | FA/sumur-hari {s['fa_per_well_day']:.2f}")
