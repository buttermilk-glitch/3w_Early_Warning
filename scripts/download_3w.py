"""Unduh dataset 3W 2.0.0 (git clone dangkal) lalu verifikasi isinya.

Pakai:  python scripts/download_3w.py --dest data/3W
Data mentah TIDAK masuk Git kita (lihat .gitignore). Ukuran sekitar 4 GB.
"""
import argparse
import configparser
import subprocess
import sys
from pathlib import Path

REPO = "https://github.com/petrobras/3W.git"
# jumlah instance per kelas: (real, simulasi, hand-drawn). Sumber: Tabel 6 paper 3W 2.0.0 dan hitungan file.
EXPECTED = {0: (594, 0, 0), 1: (4, 114, 10), 2: (22, 16, 0), 3: (32, 74, 0), 4: (343, 0, 0),
            5: (11, 439, 0), 6: (6, 215, 0), 7: (36, 0, 10), 8: (14, 81, 0), 9: (57, 150, 0)}


def verify(dataset_dir: Path) -> bool:
    """Cek versi dataset.ini dan jumlah file per kelas. Kembalikan True bila semua cocok."""
    ini = configparser.ConfigParser()
    ini.read(dataset_dir / "dataset.ini")
    version = ini["VERSION"]["DATASET"]
    ok = version == "2.0.0"
    print(f"versi dataset: {version} {'OK' if ok else 'BEDA DARI 2.0.0'}")
    for k, exp in EXPECTED.items():
        names = [p.name for p in (dataset_dir / str(k)).glob("*.parquet")]
        got = (sum(n.startswith("WELL") for n in names), sum(n.startswith("SIMULATED") for n in names),
               sum(n.startswith("DRAWN") for n in names))
        ok &= got == exp
        print(f"kelas {k}: real/sim/drawn = {got} {'OK' if got == exp else f'HARUSNYA {exp}'}")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default="data/3W")
    args = ap.parse_args()
    dest = Path(args.dest)
    if not (dest / "dataset").exists():
        subprocess.run(["git", "clone", "--depth", "1", REPO, str(dest)], check=True)
    commit = subprocess.run(["git", "-C", str(dest), "rev-parse", "HEAD"], capture_output=True, text=True).stdout
    print("commit repo 3W:", commit.strip(), "(catat di results/audit_summary.md)")
    sys.exit(0 if verify(dest / "dataset") else 1)
