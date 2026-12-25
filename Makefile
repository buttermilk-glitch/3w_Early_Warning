# Lima perintah utama: setup, test, skeleton, audit, baseline
.PHONY: setup test lint skeleton data audit splits baseline figures bench release
DATA ?= data/3W/dataset

setup:        ## pasang paket dalam mode editable (tambahkan [deep] untuk PyTorch)
	pip install -e ".[dev,deep]"
	pre-commit install || true

test:         ## semua uji unit (sekitar 15 detik)
	pytest

lint:
	ruff check .

skeleton:     ## jalur ujung ke ujung pada data sintetis
	python scripts/run_skeleton.py

data:         ## unduh 3W 2.0.0 (sekitar 4 GB) dan verifikasi
	python scripts/download_3w.py --dest data/3W

audit:        ## tabel metadata + ringkasan audit
	python scripts/run_audit.py --data $(DATA) --out results

splits:       ## subset dev + kandidat split per sumur
	python scripts/make_splits.py --meta results/metadata_instances.csv

baseline:     ## CV per sumur untuk EWMA dan RF
	python scripts/run_cv.py --config configs/ewma.yaml
	python scripts/run_cv.py --config configs/rf.yaml

figures:      ## semua tabel dan gambar dari file prediksi (tugas B7)
	python scripts/make_figures.py

bench:        ## parameter dan latensi LSTM vs GRU
	python scripts/bench_model.py

release:      ## zip kode tanpa data mentah, tanpa .git
	git archive --format=zip --output=../3w-early-warning-submission.zip HEAD
