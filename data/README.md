# data

- `dev_subset_manifest.csv`: 20 instance real untuk pengembangan (semua kelas, 15 sumur). Hasilnya tidak boleh dilaporkan.
- `dev_manifest_as_folds.csv`: subset dev yang sama dalam 3 fold per sumur, untuk mencoba `scripts/run_cv.py`.
- `split_manifest_v1.csv`: split resmi, dibuat A pada milestone A2 (belum ada).
- `3W/`: dataset mentah (tidak masuk Git). Unduh dengan `make data`.
- `cache/`: hasil preprocessing per instance (tidak masuk Git).
