# INTERFACES.md: kontrak antar peran

Ringkasan 5 baris:
1. Tiga peran hanya bertukar tiga bentuk data: **window** (A ke B dan C), **prediksi** (B dan C ke alarm), **episode alarm** (B ke metrik A).
2. Tiap bentuk punya pemeriksa di `src/ewa/contracts.py`. Kode yang lolos pemeriksa boleh digabung kapan saja.
3. Tiap bentuk punya **tiruan** di `src/ewa/mocks/`, sehingga tidak ada peran yang menunggu peran lain.
4. Mengubah kontrak butuh PR dengan tiga persetujuan.
5. Status: v0 disepakati di Sesi 0 (26 Des 2026).

## Peta kontrak

| # | Kontrak | Penulis | Pemakai | Pemeriksa | Tiruan |
|---|---|---|---|---|---|
| K1 | Tabel metadata instance | A | B, C | kolom di bawah | `results/metadata_instances.csv` (sudah ada) |
| K2 | Manifest split | A | B, C | `check_no_leak` | `data/dev_subset_manifest.csv`, `data/dev_manifest_as_folds.csv` |
| K3 | Array hasil preprocessing | A | B, C | bentuk di bawah | `preprocess_instance` v0, `make_instance` sintetis |
| K4 | Window multi-skala | A | B (RF), C | `WindowBatch.check` | `iter_windows` v0 |
| K5 | File prediksi | B, C, A (GRU) | B (alarm) | `check_prediction_frame` | `mocks.proba_stream`, `DummyModel` |
| K6 | Episode alarm | B | A (metrik) | kolom di bawah | uji `ep(...)` di `tests/test_metrics.py` |
| K7 | Baris hasil kejadian | A | B (agregasi) | kolom `evaluate_instance` | keluaran `run_skeleton.py` |

## K1. Tabel metadata (`results/metadata_instances.csv`)
Satu baris per instance. Kolom wajib: `instance`, `class_folder`, `source` (real, simulated, drawn), `well`, `n_rows`, `n_unlabeled`, `n_normal`, `n_transient`, `n_steady`, `t_transient`, `t_steady` (detik, -1 bila tidak ada), `pattern`, `role`, `miss::<sensor>`, `const::<sensor>`.

## K2. Manifest split
Kolom: `instance`, `class_folder`, `well`, `role`, `fold` (0 sampai 4), `inner_fold` (0 sampai 2, dibuat A2).
Nama file resmi: `data/split_manifest_v1.csv`. Sebelum itu ada: pakai `data/dev_manifest_as_folds.csv`.

## K3. Hasil preprocessing satu instance
`dict` dengan tiga array `(n_detik, F)`, tanpa NaN:
- `value` float32: nilai ternormalisasi (0 = seperti acuan awal instance).
- `missing` float32 0/1: 1 bila sensor kosong pada detik itu.
- `frozen` float32 0/1: 1 bila sensor tidak berubah selama 600 detik terakhir.

Format cache (A1): satu file `data/cache/<instance>.npz` berisi `value` float16, `missing` uint8, `frozen` uint8, `phase` int8, `summ` float16.

## K4. Window (`ewa.contracts.WindowBatch`)
| Medan | Bentuk | Tipe | Arti |
|---|---|---|---|
| `x_short` | (B, 180, 3F) | float32 | nilai, missing, frozen untuk 180 detik terakhir |
| `x_long` | (B, 360, 4F) | float32 | mean, std, kemiringan, fraksi missing per menit, 360 menit terakhir |
| `m_long` | (B, 360) | bool | True bila menit itu punya data |
| `t_end` | (B,) | int | detik prediksi sejak awal instance |
| `y_event`, `y_class`, `y_phase` | (B,) | int64 | label di `t_end`; -1 = tanpa label |

F = 20 pada daftar sensor v0, jadi `x_short` 60 kanal dan `x_long` 80 kanal. Satu window sekitar 158 kB: **jangan menyimpan semua window**, pakai `iter_windows` atau `LazyWindowDataset`.

## K5. File prediksi (`results/predictions/<metode>_fold<k>.parquet`)
| Kolom | Arti |
|---|---|
| `instance` | nama file instance |
| `t` | detik sejak awal instance, naik, kelipatan 10 detik mulai 179 |
| `p_event` | skor ada kejadian, 0 sampai 1. EWMA boleh skor monoton yang tidak terkalibrasi |
| `p_class_0` ... `p_class_9` | probabilitas kelas, jumlah 1. Metode tanpa kelas mengisi NaN |
| `split` | `val` atau `test` (ditambahkan saat menyimpan) |

Tanda tangan model: `predict_frame(instance, ...) -> DataFrame` dengan kolom di atas. Untuk model dalam: `predict_proba(model, x_short, x_long, m_long, temperature) -> {"p_event", "p_class", "tts_min"}`.

## K6. Episode alarm
Kolom: `instance`, `t_start`, `t_end` (detik), `pred_class` (1 sampai 9, atau -1 bila metode tanpa kelas).
Dibuat `ewa.alarm.logic.run_alarm(pred, theta, k, suppress)`.

## K7. Baris hasil kejadian (`evaluate_instance`)
`instance`, `well`, `event_class`, `kind` (lead_time, censored, no_onset, normal), `normal_days`, `false_alarms`, `alarm_frac_normal`, `detected`, `carried`, `late`, `delay_min`, `lead_min`, `frac_transient`, `cls_delay_min`, `cls_lead_min`, `cls_frac_transient`.

## Penamaan dan seed
- Seed proyek: 2027. Seed model: 0, 1, 2. Seed selalu ditulis di konfigurasi YAML.
- Nama jalan: `<metode>_fold<k>_seed<s>`.
- Waktu selalu dalam **detik sejak awal instance** di kode, **menit** di tabel hasil.

## Langkah berikutnya
1. Sesi 0: baca tabel peta kontrak, sepakati, ubah status jadi "disetujui".
2. A1: tetapkan format cache dan umumkan (target 9 Jan).
3. A2: tambahkan `inner_fold` ke manifest.
