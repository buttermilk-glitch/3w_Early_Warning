"""Cross-validation per sumur untuk baseline (EWMA, RF). Menulis file prediksi + tabel hasil.

Pakai:  python scripts/run_cv.py --config configs/ewma.yaml
Alur per fold uji: latih di sumur training -> pilih (theta, k) di sumur validasi pada tiap anggaran
-> bekukan -> nilai di sumur uji. Fold uji tidak pernah dipakai untuk memilih apa pun.
Model dalam (LSTM/GRU) dilatih lewat scripts/train_seq.py dan menulis file prediksi berformat sama,
lalu dinilai dengan:  python scripts/run_cv.py --config configs/lstm.yaml --predictions-only
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from ewa.alarm.logic import suppress_from_sensors, suppress_from_state
from ewa.alarm.threshold import evaluate_setting, select_at_budget, tradeoff_curve
from ewa.contracts import CHOKE_SENSORS, SENSORS_V0, VALVE_SENSORS
from ewa.data.loader import make_timeline, read_instance
from ewa.metrics.events import bootstrap_by_well, summarize
from ewa.models.ewma import EwmaDetector
from ewa.models.rf import RfModel, instance_features
from ewa.preprocess.causal import Scaler, preprocess_instance
from ewa.splits.grouped import inner_folds


def load_fold_data(cfg, rows):
    """Baca instance, kembalikan dict nama -> (DataFrame, Timeline)."""
    out = {}
    for r in rows.itertuples():
        df = read_instance(f"{cfg['data']}/{r.class_folder}/{r.instance}")
        out[r.instance] = (df, make_timeline(df["class"].to_numpy(), r.instance, r.well, r.class_folder))
    return out


def suppress_masks(data, variant):
    """Tiga varian saringan operasi: none, sensor, oracle."""
    if variant == "none":
        return None
    if variant == "oracle":
        return {n: suppress_from_state(df["state"].to_numpy()) for n, (df, _) in data.items()}
    return {n: suppress_from_sensors(df[VALVE_SENSORS].to_numpy(), df[CHOKE_SENSORS].to_numpy())
            for n, (df, _) in data.items()}


def predict(cfg, train, others):
    """Latih di `train`, kembalikan prediksi untuk tiap kumpulan di `others`."""
    scaler = Scaler.fit([df for df, _ in train.values()], SENSORS_V0, mode=cfg["norm_mode"])
    pre = lambda df: preprocess_instance(df, SENSORS_V0, scaler, mode=cfg["norm_mode"])  # noqa: E731
    if cfg["method"] == "ewma":
        normal = [pre(df)["value"][tl.phase == 0] for df, tl in train.values()]
        model = EwmaDetector(cfg["lam"], cfg["limit"]).fit([x for x in normal if len(x)])
        return [{n: model.predict_frame(n, (p := pre(df))["value"], p["missing"]) for n, (df, _) in d.items()}
                for d in others]
    # RF: fitur dihitung per instance; window training tiap train_step_s detik, prediksi tiap 10 detik
    feats = lambda df, tl, step: instance_features(pre(df), len(SENSORS_V0), tl.phase, tl.event_class, step)  # noqa: E731
    parts = [feats(df, tl, cfg["train_step_s"]) for df, tl in train.values()]
    x, y = np.concatenate([p[1] for p in parts]), np.concatenate([p[2] for p in parts])
    model = RfModel(len(SENSORS_V0), cfg["n_estimators"], cfg["min_samples_leaf"], cfg["seed"]).fit(x, y)
    out = []
    for d in others:
        frames = {}
        for n, (df, tl) in d.items():
            t, xf, _ = feats(df, tl, 10)
            frames[n] = model.predict_frame(n, t, xf)
        out.append(frames)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--predictions-only", action="store_true", help="nilai file prediksi yang sudah ada")
    args = ap.parse_args()
    cfg = yaml.safe_load(Path(args.config).read_text())
    man = pd.read_csv(cfg["manifest"])
    man = man[man.role != "unlabeled_event"]  # PROTOCOL 3.3: dikeluarkan dari hasil utama
    fold_of_well = man.drop_duplicates("well").set_index("well")["fold"]
    out_dir = Path(cfg["out"])
    (out_dir / "predictions").mkdir(parents=True, exist_ok=True)
    all_rows, chosen = [], []
    for fold in sorted(man.fold.unique()):
        inner = inner_folds(fold_of_well, fold, seed=cfg["seed"])
        val_wells = set(inner.index[inner == 0])
        test = load_fold_data(cfg, man[man.fold == fold])
        val = load_fold_data(cfg, man[man.well.isin(val_wells)])
        pred_file = out_dir / "predictions" / f"{cfg['name']}_fold{fold}.parquet"
        if args.predictions_only:
            both = pd.read_parquet(pred_file)
            p_val = {n: g for n, g in both[both.split == "val"].groupby("instance")}
            p_test = {n: g for n, g in both[both.split == "test"].groupby("instance")}
        else:
            train = load_fold_data(cfg, man[(man.fold != fold) & ~man.well.isin(val_wells)])
            p_val, p_test = predict(cfg, train, [val, test])
            pd.concat([pd.concat(p_val.values()).assign(split="val"),
                       pd.concat(p_test.values()).assign(split="test")]).to_parquet(pred_file)
        tl_val = {n: tl for n, (_, tl) in val.items()}
        tl_test = {n: tl for n, (_, tl) in test.items()}
        for variant in cfg["filters"]:
            curve = tradeoff_curve(p_val, tl_val, suppress_masks(val, variant))  # dipilih di VALIDASI
            for budget in cfg["budgets"]:
                pick = select_at_budget(curve, budget, cfg.get("max_burden", 0.05))
                if pick is None:  # tidak ada (theta, k) di validasi yang memenuhi anggaran dan batas beban
                    chosen.append({"fold": fold, "filter": variant, "budget": budget, "tercapai": False})
                    continue
                rows = evaluate_setting(p_test, tl_test, pick["theta"], pick["k"], suppress_masks(test, variant))
                all_rows.append(rows.assign(fold=fold, filter=variant, budget=budget))
                chosen.append(pick | {"fold": fold, "filter": variant, "tercapai": True})
        print(f"fold {fold} selesai")
    picks = pd.DataFrame(chosen)
    picks.to_csv(out_dir / f"{cfg['name']}_thresholds.csv", index=False)
    print("anggaran tercapai di validasi (jumlah fold):")
    print(picks.groupby(["filter", "budget"])["tercapai"].sum().unstack().to_string())
    if not all_rows:
        raise SystemExit(f"{cfg['name']}: tidak ada anggaran yang tercapai di fold mana pun (dilaporkan apa adanya).")
    res = pd.concat(all_rows, ignore_index=True)
    res.to_csv(out_dir / f"{cfg['name']}_events.csv", index=False)
    table = []
    for (variant, budget), g in res.groupby(["filter", "budget"]):
        ci = bootstrap_by_well(g, n_boot=cfg["n_boot"], seed=cfg["seed"])
        table.append({"method": cfg["name"], "filter": variant, "budget": budget, "n_folds": g.fold.nunique()}
                     | summarize(g) | {f"{k}_ci": f"[{r.ci_low:.2f}, {r.ci_high:.2f}]" for k, r in ci.iterrows()})
    pd.DataFrame(table).to_csv(out_dir / f"{cfg['name']}_summary.csv", index=False)
    print(pd.DataFrame(table).to_string(index=False))
