# 3w-early-warning

Peringatan dini kejadian sumur tidak diinginkan pada dataset Petrobras 3W 2.0.0, dinilai dengan **lead time** dan **alarm palsu per sumur-hari**, bukan hanya akurasi per window.

Ringkasan 5 baris:
1. Empat metode (EWMA, Random Forest, LSTM, GRU) dibandingkan dengan protokol yang sama (`PROTOCOL.md`).
2. Uji hanya pada data real, split per sumur, ambang alarm dipilih di sumur validasi lalu dibekukan.
3. Semua langkah kausal: tidak ada informasi masa depan yang masuk ke model (diuji di `tests/test_causality.py`).
4. Status saat ini: kerangka kode dan 36 uji unit berjalan; audit data selesai; **belum ada hasil model yang boleh dilaporkan**.
5. Kode ini dirancang agar bisa dipakai ulang pada deret waktu multivariat lain (lihat `docs/final_case_fallback.md`).

## Menjalankan dalam 5 perintah

```bash
git clone <alamat-repo> && cd 3w-early-warning
make setup        # pasang paket (Python 3.10 ke atas)
make test         # 36 uji unit, sekitar 15 detik
make skeleton     # jalur ujung ke ujung pada data sintetis, mencetak SKELETON OK
make data audit   # unduh 3W 2.0.0 (sekitar 4 GB), lalu buat ulang tabel audit
```

Lanjutannya: `make splits`, lalu `make baseline` (setelah split resmi ada), lalu `make figures`.

## Hasil

Belum ada. Tabel hasil akan dibuat `make figures` ke `results/` dan tidak pernah diketik manual.
Yang sudah ada dan berasal dari kode: `results/audit_summary.md`, `results/metadata_instances.csv`, `results/split_coverage.md`.

## Peta repo

| Folder | Isi | Pemilik |
|---|---|---|
| `src/ewa/contracts.py`, `docs/INTERFACES.md` | kontrak antarmuka antar peran | bertiga |
| `src/ewa/data`, `splits`, `preprocess`, `windows`, `metrics` | fondasi data dan evaluasi | A |
| `src/ewa/models/ewma.py`, `rf.py`, `src/ewa/alarm` | baseline dan logika alarm | B |
| `src/ewa/models/backbone.py`, `train.py`, `streaming.py`, `windows/lazy.py` | model sekuens | C (GRU: A) |
| `src/ewa/mocks` | data dan model tiruan untuk kerja paralel | bertiga |
| `scripts/` | titik masuk yang bisa dijalankan | lihat kepala tiap file |
| `docs/` | protokol pendukung, keputusan, abstrak, tanya jawab | bertiga |

## Data dan lisensi

Kode: Apache-2.0 (`LICENSE`). Data 3W: CC BY 4.0, milik Petrobras, tidak disertakan di repo ini (`NOTICE`).
Pakai `CITATION.cff` untuk mengutip repo ini dan makalah dataset untuk mengutip data.

## Keterbatasan

Lihat `LIMITATIONS.md`. Singkatnya: hanya 48 kejadian real yang punya awal steady berlabel, dari 40 sumur satu operator; hasil tidak boleh dibaca sebagai kinerja di lapangan lain.
