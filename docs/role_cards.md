# Role card A, B, C

Ringkasan 5 baris:
1. Tiga peran teknis; ketiganya membangun sistem. Tidak ada peran yang hanya mengurus komunikasi.
2. Peran netral terhadap orang: pilih di Sesi 0, catat di `docs/decisions/0001-peran.md`.
3. Tiap peran punya berkas milik sendiri supaya konflik merge jarang.
4. Tiap peran punya cadangan: A dicadangkan B, B dicadangkan C, C dicadangkan A.
5. Estimasi jam sampai final (inti + bersama): A 128, B 118, C 131.

## Peran A: Fondasi data dan evaluasi, lalu GRU

**Tugas dan tenggat**

| ID | Tugas | Jadwal | Jam | Selesai bila |
|---|---|---|---|---|
| A0 | Loader, audit ulang, dan subset dev | 27 Des sampai 28 Des | 4 | Angka di PROTOCOL.md bagian 2 sama persis dengan hasil jalan ulang; subset dev terunduh di tiga laptop |
| A1 | Preprocessing kausal, windowing multi-skala, dan cache | 6 Jan sampai 12 Jan | 14 | Uji kausalitas hijau pada 20 instance dev asli; cache seluruh data real di bawah 4 GB; format cache tertulis di INTERFACES.md |
| A2 | Split resmi dan penguncian protokol | 11 Jan sampai 13 Jan | 6 | Uji tanpa-bocor hijau, tabel cakupan fold x kelas dibaca bertiga, PROTOCOL.md disetujui bertiga |
| A3 | Metrik v1, bootstrap, dan laporan audit | 13 Jan sampai 19 Jan | 12 | Semua kasus tepi PROTOCOL.md bagian 6 punya uji; B dan C bisa menilai file prediksi dengan satu perintah |
| A4 | CI, reproduksibilitas, dan kemudahan menjalankan | 20 Jan sampai 27 Jan | 6 | Orang luar tim bisa clone dan menjalankan lima perintah README tanpa bertanya |
| G1 | GRU: konfigurasi dan pelatihan per fold | 28 Jan sampai 6 Feb | 10 | Lima fold selesai dengan anggaran komputasi yang sama dengan LSTM; file prediksi lolos check_prediction_frame |
| G2 | GRU: tuning terbatas dan ablation GRU | 4 Feb sampai 13 Feb | 10 | Jumlah trial sama dengan LSTM dan tertulis; ablation 1 dan 6 selesai untuk GRU |
| G3 | Perbandingan efisiensi LSTM dan GRU | 10 Feb sampai 14 Feb | 4 | Diukur pada mesin yang sama untuk kedua sel, 50 ulangan, mesin dan versi torch tertulis |
| A8 | Alat uji ketahanan data | 6 Feb sampai 12 Feb | 5 | Tiga gangguan bisa dipasang ke instance mana pun lewat satu fungsi; B dan C menjalankannya untuk modelnya |

**Berkas milik peran ini**

- `src/ewa/data/`
- `src/ewa/splits/`
- `src/ewa/preprocess/`
- `src/ewa/windows/multiscale.py`
- `src/ewa/metrics/`
- `tests/test_metrics.py, test_causality.py, test_splits.py`
- `PROTOCOL.md`
- `.github/, Makefile, README.md`
- `configs/gru.yaml`

**Keterampilan dan rencana belajar**

| Keterampilan | Rencana |
|---|---|
| pandas dan Parquet | sudah |
| pytest | 2 jam: tulis 3 uji sendiri di minggu pertama |
| Git branch dan PR | 1 jam: latihan di Sesi 0 |
| PyTorch dasar | 4 jam sebelum G1: ikuti notebook C0 milik C |

**Fase lanjutan (tidak dihitung di beban inti)**

- L2: Kalkulator nilai minimum (usulan pemilik: A) (6 jam)

## Peran B: Baseline dan logika alarm

**Tugas dan tenggat**

| ID | Tugas | Jadwal | Jam | Selesai bila |
|---|---|---|---|---|
| B0 | Lingkungan dan aliran probabilitas sintetis | 27 Des sampai 28 Des | 3 | B bisa membuat aliran dengan delay dan alarm palsu tertentu lalu menebak hasil metriknya sebelum dijalankan |
| B1 | EWMA control chart | 6 Jan sampai 12 Jan | 8 | Pada subset dev ada pasangan (theta, k) yang memenuhi beban alarm di bawah 5%; desain tertulis di ADR-0005 |
| B3 | Logika alarm dan pemilihan ambang pada anggaran | 8 Jan sampai 16 Jan | 8 | Pemilihan ambang di validasi lalu dibekukan di uji berjalan untuk tiga anggaran; uji kasus tepi hijau |
| B2 | Random Forest dengan fitur window | 13 Jan sampai 23 Jan | 10 | RF lima fold selesai di laptop dalam waktu yang tercatat; fitur terpenting per kelas terdokumentasi |
| B4 | Saringan operasi: tiga varian | 20 Jan sampai 30 Jan | 8 | Tiga varian jalan lewat konfigurasi; pengaruh pada alarm palsu DAN pada deteksi dilaporkan |
| B5 | Baseline aturan fisika sederhana (boleh dipotong pertama) | 28 Jan sampai 3 Feb | 4 | Satu aturan per kelompok kejadian, dinilai dengan protokol yang sama |
| B6 | Kalibrasi probabilitas lintas model | 1 Feb sampai 10 Feb | 4 | Reliability diagram RF, LSTM, GRU pada sumur validasi dan uji; ECE tercatat |
| B7 | Agregasi hasil, tabel, dan grafik akhir | 8 Feb sampai 17 Feb | 10 | Satu perintah `make figures` membuat semua tabel dan gambar dari file prediksi |
| B8 | Ablation terkait alarm | 6 Feb sampai 14 Feb | 6 | Ablation 7, 8, 10 dari PROTOCOL.md selesai untuk EWMA dan RF |

**Berkas milik peran ini**

- `src/ewa/models/ewma.py, rf.py, rules.py`
- `src/ewa/alarm/`
- `tests/test_alarm.py`
- `scripts/run_cv.py, make_figures.py`
- `src/ewa/viz/`
- `configs/ewma.yaml, rf.yaml`
- `results/ (tabel akhir)`

**Keterampilan dan rencana belajar**

| Keterampilan | Rencana |
|---|---|
| scikit-learn | sudah atau 2 jam |
| control chart EWMA | 1 jam: baca ADR-0005 dan satu bab SPC |
| matplotlib untuk figur akhir | 2 jam |
| Git branch dan PR | 1 jam: latihan di Sesi 0 |

**Fase lanjutan (tidak dihitung di beban inti)**

- L1: Dashboard replay minimum (usulan pemilik: B) (8 jam)

## Peran C: Arsitektur sekuens dan LSTM

**Tugas dan tenggat**

| ID | Tugas | Jadwal | Jam | Selesai bila |
|---|---|---|---|---|
| C0 | Lingkungan GPU dan backbone pada tensor sintetis | 27 Des sampai 29 Des | 4 | `scripts/train_seq.py --synthetic` jalan di Colab dan Kaggle dengan GPU; C bisa menjelaskan bentuk tiap tensor |
| C1 | Dataset malas, sampler seimbang, augmentasi | 6 Jan sampai 12 Jan | 8 | Satu epoch pada subset dev selesai; distribusi kelas per batch tercetak dan seimbang |
| C2 | Loop pelatihan LSTM dan benchmark waktu | 10 Jan sampai 17 Jan | 10 | LSTM overfit pada 2 instance (uji kewarasan), lalu belajar pada dev; estimasi GPU-jam untuk lima fold tertulis |
| C3 | Pelatihan LSTM per fold dan file prediksi | 20 Jan sampai 3 Feb | 12 | Lima fold, tiga seed selesai; file prediksi lolos kontrak; A bisa menjalankan ulang dengan cell_type gru |
| C4 | Tuning hyperparameter terbatas | 30 Jan sampai 8 Feb | 10 | 8 trial per fold, hanya memakai sumur validasi; ruang pencarian dan jumlah trial tertulis sebelum dijalankan |
| C5 | Kalibrasi dan ketidakpastian | 4 Feb sampai 10 Feb | 6 | Temperature scaling dipasang di validasi tiap fold; sebaran tiga seed dilaporkan di tabel utama |
| C6 | Inferensi streaming dan latensi | 6 Feb sampai 12 Feb | 5 | Mode exact sama dengan batch pada satu instance uji asli (selisih di bawah 1e-4) |
| C7 | Replikasi sederhana Maharsi dkk. (boleh jadi lampiran) | 8 Feb sampai 13 Feb | 5 | LSTM 1 lapis 50 unit, dropout 0,2, biner, 4 sensor, 120 detik, dinilai dengan protokol kita |
| C8 | Ablation model dalam | 6 Feb sampai 15 Feb | 10 | Ablation 1 sampai 5 dan 9 selesai untuk LSTM, satu seed, lima fold |
| C9 | Penjelasan per alarm (boleh dipotong) | 12 Feb sampai 16 Feb | 4 | Untuk satu alarm benar dan satu alarm palsu: sensor mana yang paling menurunkan p_event bila dikosongkan |

**Berkas milik peran ini**

- `src/ewa/models/backbone.py, train.py, streaming.py, augment.py`
- `src/ewa/windows/lazy.py`
- `tests/test_models.py`
- `scripts/train_seq.py, bench_model.py`
- `configs/lstm.yaml, search_space.yaml`
- `MODEL_CARD.md`

**Keterampilan dan rencana belajar**

| Keterampilan | Rencana |
|---|---|
| PyTorch: Dataset, DataLoader, nn.Module | 6 jam: tutorial resmi 60 menit + notebook C0 |
| LSTM dan GRU | 3 jam: catatan satu halaman dengan kata sendiri |
| Colab dan Kaggle GPU | 1 jam |
| Optuna | 1 jam sebelum C4 |

**Fase lanjutan (tidak dihitung di beban inti)**

- tidak ada usulan bawaan

## Siapa mereview siapa

- PR dari A: direview B (kode data dipakai B lebih dulu)
- PR dari B: direview C
- PR dari C: direview A (A akan menjalankan GRU dengan kode itu)
- PR yang menyentuh contracts.py atau PROTOCOL.md: tiga persetujuan

## Langkah berikutnya
Pilih peran di Sesi 0. Ganti `@anggota-a/b/c` di `.github/CODEOWNERS`.
