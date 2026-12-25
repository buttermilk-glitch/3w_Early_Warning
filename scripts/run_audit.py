"""Audit data: tabel metadata per instance + ringkasan. Semua angka di dokumen berasal dari sini.

Pakai:  python scripts/run_audit.py --data data/3W/dataset --out results
"""
import argparse
from pathlib import Path

import pandas as pd

from ewa.contracts import ALL_SENSORS
from ewa.data.audit import build_metadata, event_role
from ewa.data.loader import list_instances

H = 3600.0


def summarize(meta: pd.DataFrame) -> str:
    """Ringkasan Markdown. Hanya data real, kecuali disebut lain."""
    real = meta[meta.source == "real"]
    out = ["# Ringkasan audit 3W (dibuat scripts/run_audit.py, jangan diedit manual)\n"]
    out.append(f"- Instance: {len(meta)} (real {len(real)}, simulasi {(meta.source == 'simulated').sum()}, "
               f"hand-drawn {(meta.source == 'drawn').sum()})")
    out.append(f"- Sumur real unik dari nama file: {real.well.nunique()}")
    out.append(f"- Instance real dengan lubang timestamp: {(real.gap_rows != 0).sum()}")
    out.append(f"- Observasi real tanpa label: {real.n_unlabeled.sum():,} dari {real.n_rows.sum():,}")
    t = real.groupby("class_folder").agg(
        instance=("instance", "size"), sumur=("well", "nunique"),
        durasi_median_jam=("n_rows", lambda s: round(s.median() / H, 2)))
    role = real.groupby(["class_folder", "role"]).size().unstack(fill_value=0)
    out += ["\n## Per kelas (real)\n", t.join(role).to_markdown()]
    tr = real[real.n_transient > 0].assign(jam=lambda d: d.n_transient / H)
    out += ["\n## Durasi transient (jam), semua instance yang punya transient\n",
            tr.groupby("class_folder").jam.agg(["size", "median", "min", "max"]).round(2).to_markdown()]
    lt = real[real.role == "lead_time"].assign(menit=lambda d: d.n_transient / 60)
    out += ["\n## Plafon lead time (menit) = durasi transient pada kejadian yang mencapai steady\n",
            lt.groupby("class_folder").agg(kejadian=("menit", "size"), sumur=("well", "nunique"),
                                           median=("menit", "median"), min=("menit", "min"),
                                           maks=("menit", "max")).round(1).to_markdown()]
    main = real[real.role != "unlabeled_event"]
    days = main.groupby(main.class_folder == 0).n_normal.sum() / 86400
    out += ["\n## Sumur-hari berlabel normal (tanpa instance 'unlabeled_event')\n",
            f"- dari folder kelas 0: {days.get(True, 0):.1f} sumur-hari",
            f"- dari periode normal di dalam instance kejadian: {days.get(False, 0):.1f} sumur-hari",
            f"- dari instance 'unlabeled_event' (dikeluarkan dari hasil utama): "
            f"{real[real.role == 'unlabeled_event'].n_normal.sum() / 86400:.1f} sumur-hari"]
    sens = pd.DataFrame({"kosong_total": [(real[f"miss::{s}"] == 1).mean() for s in ALL_SENSORS],
                         "konstan": [real[f"const::{s}"].mean() for s in ALL_SENSORS]},
                        index=ALL_SENSORS).round(3).sort_values("kosong_total")
    out += ["\n## Sensor: porsi instance real yang kosong total / konstan sepanjang instance\n", sens.to_markdown()]
    return "\n".join(out) + "\n"


def state_phase_table(real_paths: list[str]) -> str:
    """Tabulasi silang fase label (baris) x kode `state` (kolom), persen per fase. Data real."""
    counts: dict = {}
    for path in real_paths:
        t = pd.read_parquet(path, columns=["class", "state"]).astype("float64")
        phase = t["class"].map(lambda c: "tanpa_label" if c != c else "normal" if c == 0
                               else "transient" if c >= 100 else "steady")
        for key, v in pd.crosstab(phase, t["state"].fillna(-1).astype(int)).stack().items():
            counts[key] = counts.get(key, 0) + v
    x = pd.Series(counts).unstack(fill_value=0)
    x.columns = ["NaN" if c == -1 else str(c) for c in x.columns]
    pct = (100 * x.div(x.sum(axis=1), axis=0)).round(1)
    return ("\n## Fase label x kode state (% waktu per fase, data real)\n\n"
            "Kode state: 0 Open, 1 Shut-In, 2 Flushing Diesel, 3 Flushing Gas, 4 Bullheading, "
            "5 Closed With Diesel, 6 Closed With Gas, 7 Restart, 8 Depressurization.\n\n" + pct.to_markdown() + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/3W/dataset")
    ap.add_argument("--out", default="results")
    args = ap.parse_args()
    inst = list_instances(args.data)
    meta = build_metadata(inst["path"].tolist(), progress=True)
    meta["role"] = event_role(meta)
    out = Path(args.out)
    out.mkdir(exist_ok=True)
    meta.to_csv(out / "metadata_instances.csv", index=False)
    text = summarize(meta) + state_phase_table(inst.loc[inst.source == "real", "path"].tolist())
    (out / "audit_summary.md").write_text(text, encoding="utf-8")
    print(f"tersimpan: {out / 'metadata_instances.csv'} dan {out / 'audit_summary.md'}")
