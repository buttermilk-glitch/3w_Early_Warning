# Langkah rinci per tugas

Ringkasan 5 baris:
1. Tiap tugas punya: jadwal, estimasi jam, keluaran, definisi selesai, pengganti sementara, dan langkah bernomor.
2. Tugas pertama tiap peran (A0, B0, C0) tidak butuh hasil kerja orang lain.
3. Kolom 'pengganti sementara' menyebut apa yang dipakai sebelum komponen asli tersedia; semuanya sudah ada di repo.
4. Estimasi total sampai final: A 128 jam, B 118 jam, C 131 jam (termasuk tugas bersama).
5. Tugas berlabel boleh-dipotong (B5, C9, C7) dipotong lebih dulu bila waktu kurang.

## S. Bersama (bertiga, satu DRI bergilir)

### S0. Sesi 0: sepakati kontrak dan jalankan walking skeleton

- Jadwal: 26 Des sampai 26 Des (Abstrak dan Sesi 0)
- Estimasi: 3 jam per orang
- Butuh: tidak ada
- Pengganti sementara: tidak ada: repo sudah berisi v0 semua antarmuka
- Keluaran: docs/INTERFACES.md disetujui, skeleton jalan di tiga laptop, peran A/B/C dipilih
- Selesai bila: `make test` hijau dan `python scripts/run_skeleton.py` mencetak SKELETON OK di laptop ketiga anggota

Langkah:

1. (15 menit) Buat organisasi atau repo GitHub privat, unggah isi zip, undang dua anggota lain.
2. (20 menit) Tiap orang: clone, `make setup`, `make test`. Catat error instalasi di issue `S0-setup`.
3. (20 menit) Baca `README_TIM.md` bersama, lalu jalankan `python scripts/run_skeleton.py`. Semua harus melihat baris SKELETON OK.
4. (40 menit) Baca `docs/INTERFACES.md` baris demi baris. Untuk tiap kontrak tanyakan: siapa penulisnya, siapa pemakainya, apa yang terjadi kalau NaN.
5. (20 menit) Buka `src/ewa/contracts.py`, cocokkan dengan dokumen. Ubah hanya bila bertiga setuju, lalu `make test` lagi.
6. (20 menit) Pilih peran A, B, C. Tulis di `docs/decisions/0001-peran.md`. Tetapkan DRI abstrak dan DRI verifikasi panitia.
7. (25 menit) Susun kerangka abstrak 6 kalimat (lihat tugas S1 langkah 1) dan bagi bagian tulisnya.
8. (20 menit) Jalankan `bash scripts/create_issues.sh`, pasang proteksi branch `main`, sepakati jam standup asinkron.

### S1. Abstrak penyisihan (prioritas tertinggi sampai 5 Januari)

- Jadwal: 26 Des sampai 4 Jan (Abstrak dan Sesi 0)
- Estimasi: 10 jam per orang
- Butuh: S0
- Pengganti sementara: draf v0 ada di docs/abstract/abstract_draft_v0.md
- Keluaran: `Hackathon_IPFEST2027_Abstract_[Team Name].pdf` terkirim lewat situs resmi
- Selesai bila: Terkirim paling lambat 4 Januari malam, lolos seluruh daftar periksa format, dibaca satu orang luar tim

Langkah:

1. 26 Des: kerangka 6 kalimat bersama: masalah, celah, usulan, data dan protokol, hasil yang akan diukur, nilai operasional.
2. 27 Des: unduh template resmi dari tautan di booklet. Catat batas kata, font, margin, bagian wajib ke `docs/abstract/format_checklist.md`.
3. 27 sampai 28 Des: tiap orang menulis bagiannya dalam bahasa Inggris. A: data dan protokol. B: baseline, alarm, nilai operasional. C: metode sekuens dan batasannya.
4. 29 Des: satu orang (DRI) menggabung menjadi satu suara. Buang setiap angka yang tidak berlabel `[dihitung kode]` atau `[terverifikasi]`.
5. 30 Des: saling sunting silang (A menyunting bagian C, B bagian A, C bagian B). Fokus: klaim yang dilarang dan kalimat 'first'.
6. 31 Des: kirim ke pembaca luar (dosen atau teman di luar tim). Minta dua hal: bagian yang tidak dipahami dan klaim yang terasa berlebihan.
7. 2 Jan: masukkan revisi, pindahkan ke template resmi, periksa tidak ada nama universitas, logo, atau email kampus. Periksa juga properti file PDF (Author).
8. 3 Jan: pembacaan keras bersama, 30 menit. Tiap kalimat harus bisa dijelaskan oleh ketiga anggota.
9. 4 Jan: ekspor PDF, beri nama persis sesuai aturan, unggah, simpan tangkapan layar bukti kirim di `docs/abstract/bukti/` (jangan masuk repo publik).
10. 5 Jan: cadangan. Hanya dipakai bila situs bermasalah pada 4 Jan.

### S2. Verifikasi aturan dan jadwal ke panitia

- Jadwal: 27 Des sampai 8 Jan (Abstrak dan Sesi 0)
- Estimasi: 2 jam per orang
- Butuh: tidak ada
- Pengganti sementara: pakai asumsi di docs/verification_log.md
- Keluaran: docs/verification_log.md terisi jawaban panitia
- Selesai bila: Enam pertanyaan di log punya jawaban tertulis atau tanggal tindak lanjut

Langkah:

1. Kirim satu pesan ke narahubung panitia berisi enam pertanyaan: (1) tenggat abstrak 5 Jan 23.59 WIB, (2) tanggal pengumuman finalis dan rilis kasus final, (3) tenggat pengumpulan final, (4) kriteria dan bobot penilaian 2027, (5) format produk final dan batas durasi video, (6) apakah repo publik diperbolehkan sebelum final.
2. Catat bahwa ada situs pihak ketiga yang menulis batas penyisihan 20 Januari. Tetap pegang 5 Januari sampai panitia menulis lain.
3. Salin jawaban ke `docs/verification_log.md` dengan tanggal dan nama kanal (email, WhatsApp, Instagram).
4. Bila jadwal berubah, perbarui kalender .ics dan `Master_Output_List.xlsx` pada hari yang sama.

### S3. Riset literatur dan tabel verifikasi referensi

- Jadwal: 27 Des sampai 12 Jan (Abstrak dan Sesi 0)
- Estimasi: 4 jam per orang
- Butuh: tidak ada
- Pengganti sementara: tabel awal di docs/references.md
- Keluaran: docs/references.md: tiap referensi punya DOI, status verifikasi, dan satu kalimat pemakaian
- Selesai bila: Tidak ada sitasi di abstrak atau slide yang belum berstatus terverifikasi

Langkah:

1. Tiap orang membaca dua makalah sampai tuntas: A: Vargas dkk. (dataset 2.0.0) dan Marins dkk. 2021. B: Fernandes Jr. dkk. 2024 dan Turan dan Jaschke 2021. C: Maharsi dkk. 2025 dan Bronstad dkk. 2021.
2. Isi kolom: apa yang diukur, bagaimana split-nya, apakah uji hanya data real, angka utama, dan halaman sumber angka itu.
3. Verifikasi dua butir yang masih terbuka: definisi t1 dan t3 di Bronstad dkk., dan nomor artikel Scientific Data untuk makalah dataset.
4. Cari repo GitHub publik yang sudah mengukur lead time dan alarm palsu per sumur-hari pada 3W. Catat tautan dan bedanya dengan protokol kita.
5. Tulis satu paragraf posisi: 'dalam literatur yang kami tinjau', bukan 'belum pernah ada'.

### S4. Hari integrasi mingguan

- Jadwal: 9 Jan sampai 20 Feb (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 7 jam per orang
- Butuh: tidak ada
- Pengganti sementara: tidak ada
- Keluaran: main hijau tiap Sabtu, notulen di docs/notulen/
- Selesai bila: Setiap Sabtu: mock yang dijadwalkan sudah diganti komponen asli, CI hijau, satu angka baru dilihat bersama

Langkah:

1. Jumat malam: tiap orang membuka PR untuk pekerjaan minggu itu, minta review sesuai tabel reviewer.
2. Sabtu, 60 menit pertama: merge berurutan A lalu B lalu C. Setelah tiap merge jalankan `make test`.
3. 30 menit: jalankan `python scripts/run_skeleton.py --data ... --manifest data/dev_subset_manifest.csv`. Bandingkan dengan minggu lalu.
4. 20 menit: lihat papan dependensi. Tugas berlabel `blocker` yang telat dibahas pertama dan diberi bantuan saat itu juga.
5. 10 menit: tulis notulen 5 baris dan tiga target minggu depan per orang.

### S5. Interpretasi hasil dan pembekuan klaim

- Jadwal: 15 Feb sampai 17 Feb (Bekukan hasil dan paket final)
- Estimasi: 4 jam per orang
- Butuh: B7
- Pengganti sementara: tabel hasil dev (hanya untuk latihan membaca)
- Keluaran: docs/claims.md: tiap klaim menunjuk ke satu baris tabel di results/
- Selesai bila: Tag `results-v1` terpasang; tidak ada angka di slide yang tidak ada di results/

Langkah:

1. Baca tabel hasil per kelas bertiga. Untuk tiap kelas tulis: jumlah kejadian, jumlah sumur, apakah berlabel indikatif.
2. Tulis paling banyak lima klaim. Tiap klaim: kalimat, angka, interval, baris tabel sumbernya.
3. Tulis tiga hal yang TIDAK bisa disimpulkan dan alasannya. Ini masuk slide keterbatasan.
4. Minta persetujuan ketiga anggota di PR, lalu beri tag `results-v1`. Setelah ini tidak ada eksperimen baru yang masuk slide.

### S6. Slide dan naskah presentasi

- Jadwal: 16 Feb sampai 24 Feb (Bekukan hasil dan paket final)
- Estimasi: 8 jam per orang
- Butuh: S5
- Pengganti sementara: kerangka PPTX di paket (04_Slide)
- Keluaran: deck final PPTX dan naskah per pembicara
- Selesai bila: Tiga kali latihan penuh dengan stopwatch, tiap bagian dalam batas waktunya

Langkah:

1. Isi kerangka 12 slide dengan angka dari `results-v1`. Satu pesan per slide.
2. Tiap orang menulis naskah bagiannya (A: data dan protokol, B: baseline, alarm, hasil, C: model dan batasan).
3. Latihan 1: hanya alur. Latihan 2: dengan stopwatch. Latihan 3: direkam, ditonton ulang.
4. Periksa: tidak ada nama atau logo universitas, semua grafik punya satuan dan jumlah kejadian.

### S7. Video penjelasan (acuan 2026: maksimal 2 menit)

- Jadwal: 18 Feb sampai 24 Feb (Bekukan hasil dan paket final)
- Estimasi: 4 jam per orang
- Butuh: S5
- Pengganti sementara: naskah 2 menit di docs/video_script.md
- Keluaran: video final dan rekaman layar cadangan
- Selesai bila: Durasi di bawah batas, memuat instruksi menjalankan program, tanpa identitas universitas

Langkah:

1. Tulis naskah 280 sampai 300 kata: 20 detik masalah, 40 detik cara ukur, 40 detik hasil, 20 detik cara menjalankan.
2. Rekam layar: `make setup`, `make test`, `make skeleton`, lalu satu grafik hasil.
3. Sulih suara oleh satu orang, dua lainnya memeriksa istilah.
4. Ekspor, periksa durasi dan ukuran file sesuai aturan 2027 yang sudah diverifikasi di S2.

### S8. Bank tanya jawab dan latihan

- Jadwal: 10 Feb sampai 17 Mar (Bekukan hasil dan paket final)
- Estimasi: 8 jam per orang
- Butuh: tidak ada
- Pengganti sementara: docs/qna_bank.md (32 pertanyaan awal)
- Keluaran: bank tanya jawab final, peta penjawab utama dan cadangan
- Selesai bila: Tiap anggota menjawab 10 pertanyaan dasar tanpa catatan, tiap topik punya penjawab cadangan

Langkah:

1. Tiap orang menambah lima pertanyaan paling menakutkan dari bagiannya ke `docs/qna_bank.md`.
2. Sesi 30 menit, dua kali seminggu mulai 1 Maret: satu orang menjadi juri, dua menjawab, lalu bergilir.
3. Aturan jawaban: mulai dengan angka atau fakta, sebut keterbatasan, berhenti. Paling lama 40 detik.
4. Pertanyaan yang tidak terjawab dicatat dan dijawab tertulis dalam 24 jam.

### S9. Glosarium dan konsultasi domain flow assurance

- Jadwal: 6 Jan sampai 23 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 3 jam per orang
- Butuh: tidak ada
- Pengganti sementara: glosarium v0 di paket (07_Panduan_Cepat)
- Keluaran: notulen konsultasi, glosarium terkoreksi
- Selesai bila: Penjelasan fisis hidrat dan scaling di slide sudah dibaca satu dosen atau praktisi

Langkah:

1. Hubungi satu dosen atau praktisi produksi atau flow assurance. Minta 30 menit.
2. Bawa lima pertanyaan: apakah durasi transient hidrat 23 sampai 166 jam masuk akal, sensor mana yang pertama berubah, tindakan operator apa yang mungkin dalam 10 menit dan dalam 10 jam, apakah saringan operasi kita masuk akal, apa yang membuat alarm tidak dipercaya.
3. Catat jawabannya, perbaiki glosarium dan slide latar belakang.
4. Tanyakan apakah boleh disebut sebagai narasumber di ucapan terima kasih (tanpa nama institusi di berkas lomba).

### S10. Paket pengumpulan final

- Jadwal: 24 Feb sampai 26 Feb (Bekukan hasil dan paket final)
- Estimasi: 3 jam per orang
- Butuh: S6, S7, A4
- Pengganti sementara: daftar periksa di paket (07_Panduan_Cepat)
- Keluaran: zip kode, file presentasi, video, sesuai format panitia
- Selesai bila: Terkirim 26 Februari (satu hari sebelum tenggat), bukti kirim tersimpan

Langkah:

1. Clone bersih repo di folder baru, jalankan lima perintah README. Catat waktunya.
2. Jalankan `make release`: membuat zip tanpa data mentah, tanpa `.git`, tanpa berkas beridentitas.
3. Cari kata nama universitas, kota kampus, dan email di seluruh berkas (`grep -ri`).
4. Unggah 26 Feb. Simpan bukti. 27 Feb hanya cadangan.

### L0. Gerbang keputusan fase lanjutan

- Jadwal: 28 Jan sampai 30 Jan (Kasus final dan keputusan arah)
- Estimasi: 1 jam per orang
- Butuh: S1, A3, B3
- Pengganti sementara: tidak ada
- Keluaran: docs/decisions/0008-gerbang-lanjutan.md
- Selesai bila: Lima syarat gerbang dinilai ya atau tidak dan dicatat

Langkah:

1. Periksa lima syarat: abstrak terkirim, pipa inti di main, kasus final cocok, sisa waktu paling sedikit 21 hari sebelum 27 Feb, tidak ada anggota tertinggal.
2. Bila satu saja 'tidak': fase lanjutan dibatalkan, hanya versi minimum dashboard untuk video yang dipertimbangkan lagi 14 Feb.
3. Catat keputusan dan pembagian orangnya.

## A. Fondasi data dan evaluasi, lalu GRU

### A0. Loader, audit ulang, dan subset dev

- Jadwal: 27 Des sampai 28 Des (Abstrak dan Sesi 0)
- Estimasi: 4 jam
- Butuh: S0
- Pengganti sementara: tabel metadata dan subset dev sudah ada di results/ dan data/ (dibuat 25 Des)
- Keluaran: results/metadata_instances.csv, results/audit_summary.md, data/dev_subset_manifest.csv dari mesin A
- Selesai bila: Angka di PROTOCOL.md bagian 2 sama persis dengan hasil jalan ulang; subset dev terunduh di tiga laptop

Langkah:

1. `python scripts/download_3w.py --dest data/3W` (sekitar 4 GB). Skrip memeriksa versi 2.0.0 dan jumlah file per kelas.
2. `python scripts/run_audit.py --data data/3W/dataset --out results` (sekitar 1 menit).
3. `git diff results/audit_summary.md`. Harus kosong. Bila berbeda, catat commit 3W dan buka issue `audit-beda`.
4. Buka `results/metadata_instances.csv` di notebook `notebooks/01_eda.ipynb`. Buat tiga gambar: sensor kosong per sumur, sensor konstan, durasi transient per kelas.
5. Baca tiga temuan audit di `docs/audit_findings.md` dan periksa tiap temuan dengan membuka satu file contoh.
6. `python scripts/make_splits.py`. Bagikan folder 20 instance subset dev (sekitar 110 MB) ke B dan C lewat Drive supaya mereka tidak perlu unduh 4 GB di hari pertama.
7. Tulis kamus data 27 sensor di `docs/data_dictionary.md` dari `dataset.ini` (nama, satuan, porsi kosong).

### A1. Preprocessing kausal, windowing multi-skala, dan cache

- Jadwal: 6 Jan sampai 12 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 14 jam
- Butuh: A0
- Pengganti sementara: B dan C memakai preprocess_instance v0 dan iter_windows v0 yang sudah ada di repo
- Keluaran: src/ewa/preprocess, src/ewa/windows versi 1, cache per instance di data/cache/
- Selesai bila: Uji kausalitas hijau pada 20 instance dev asli; cache seluruh data real di bawah 4 GB; format cache tertulis di INTERFACES.md

Langkah:

1. Hari 1: jalankan `tests/test_causality.py` pada instance asli. Tambah uji: potong instance di detik acak, keluaran sebelum titik potong harus identik.
2. Hari 1: periksa `frozen_mask` pada WELL-00001 (P-PDG beku). Tentukan panjang jendela beku (600 detik awal) dari distribusi panjang segmen konstan sensor analog.
3. Hari 2: tulis `scripts/build_cache.py`: per instance simpan `value` float16, `missing` dan `frozen` uint8, `phase` int8, ringkasan menit float16 ke satu file `.npz`. Catat ukuran total.
4. Hari 2: umumkan format cache v0 ke B dan C (ini yang paling ditunggu). Mereka cukup mengganti satu fungsi pemuat.
5. Hari 3: pemilihan sensor dari fold training: fungsi `select_sensors(meta_train, min_available=0.5)`. Uji bahwa fold uji tidak ikut dihitung.
6. Hari 3: normalisasi. Bandingkan mode `instance` dan `global` pada 6 instance dev dengan plot sebelum dan sesudah. Catat di ADR-0004.
7. Hari 4: ukur waktu dan memori `iter_windows` pada instance terpanjang (kelas 7, 213 jam). Bila lebih dari 2 menit, vektorkan `window_at` dengan `sliding_window_view`.
8. Hari 5: tulis bagian 4 PROTOCOL.md versi final, minta review C (pemakai utama).

### A2. Split resmi dan penguncian protokol

- Jadwal: 11 Jan sampai 13 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 6 jam
- Butuh: A0
- Pengganti sementara: B dan C memakai kolom dev_split di data/dev_subset_manifest.csv
- Keluaran: data/split_manifest_v1.csv, tag Git protocol-v1
- Selesai bila: Uji tanpa-bocor hijau, tabel cakupan fold x kelas dibaca bertiga, PROTOCOL.md disetujui bertiga

Langkah:

1. Jalankan `scripts/make_splits.py` dengan 5 seed. Untuk tiap seed lihat `results/split_coverage.md`.
2. Pilih seed dengan aturan tertulis: tidak ada fold dengan nol kejadian `lead_time` kelas 8, sumur-hari normal per fold paling seimbang. Jangan memilih berdasarkan hasil model.
3. Tulis fold dalam (3 fold) ke manifest yang sama: kolom `fold`, `inner_fold`.
4. Tambah uji `tests/test_splits.py::test_official_manifest`: tiap sumur satu fold, 1.076 instance (1.119 dikurangi 43 unlabeled_event).
5. Bacakan tabel cakupan di hari integrasi. Tunjukkan kelas mana yang hanya ada di 2 atau 3 fold.
6. PR `protocol-v1`: PROTOCOL.md, manifest, ADR-0002. Tiga persetujuan, lalu `git tag protocol-v1`.

### A3. Metrik v1, bootstrap, dan laporan audit

- Jadwal: 13 Jan sampai 19 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 12 jam
- Butuh: A0
- Pengganti sementara: aliran probabilitas sintetis (ewa.mocks.proba_stream) dan prediksi EWMA dev dari B
- Keluaran: src/ewa/metrics versi 1, docs/metrics_definition.md, laporan audit PDF
- Selesai bila: Semua kasus tepi PROTOCOL.md bagian 6 punya uji; B dan C bisa menilai file prediksi dengan satu perintah

Langkah:

1. Baca `tests/test_metrics.py`. Untuk tiap baris tabel kasus tepi di PROTOCOL.md pastikan ada uji; tambah yang belum (toleransi 5 menit, dua kejadian dalam satu instance bila ada).
2. Tambah uji properti: menggeser semua alarm 60 detik lebih lambat harus menurunkan lead time tepat 1 menit.
3. Tulis `scripts/evaluate_predictions.py --pred results/predictions/x.parquet`: keluar tabel per kelas, per anggaran, dengan n kejadian dan n sumur.
4. Bootstrap: periksa bahwa interval melebar bila sumur dikurangi. Tulis catatan cara membacanya.
5. Tambah keluaran 'indikatif' otomatis untuk kelas dengan kurang dari 5 kejadian lead_time atau kurang dari 3 sumur.
6. Nilai prediksi EWMA dev dari B. Ini uji integrasi pertama A dan B.
7. Tulis `docs/metrics_definition.md` dengan satu gambar garis waktu (normal, transient, steady, tiga contoh alarm).
8. Susun laporan audit 4 halaman dari `results/audit_summary.md` dan tiga gambar EDA.

### A4. CI, reproduksibilitas, dan kemudahan menjalankan

- Jadwal: 20 Jan sampai 27 Jan (Kasus final dan keputusan arah)
- Estimasi: 6 jam
- Butuh: A1
- Pengganti sementara: CI awal sudah ada (.github/workflows/ci.yml)
- Keluaran: README final, Makefile, environment terkunci, `make all`
- Selesai bila: Orang luar tim bisa clone dan menjalankan lima perintah README tanpa bertanya

Langkah:

1. Kunci versi: `pip freeze > requirements.lock` dari lingkungan bersih; uji di Colab.
2. Tambah target `make all`: audit, split, CV baseline, figure. Catat lama jalannya.
3. Minta satu teman di luar tim mengikuti README. Catat tiap titik macet lalu perbaiki README.
4. Tambah uji asap di CI: `scripts/run_skeleton.py` dan `scripts/train_seq.py --synthetic --epochs 1`.
5. Tulis `docs/reproduce.md`: seed, versi paket, commit 3W, lama jalan per langkah.

### G1. GRU: konfigurasi dan pelatihan per fold

- Jadwal: 28 Jan sampai 6 Feb (Eksperimen penuh)
- Estimasi: 10 jam
- Butuh: A2, C3
- Pengganti sementara: skrip dan konfigurasi LSTM milik C; cukup ganti `cell_type: gru`
- Keluaran: configs/gru.yaml, results/predictions/gru_fold*.parquet
- Selesai bila: Lima fold selesai dengan anggaran komputasi yang sama dengan LSTM; file prediksi lolos check_prediction_frame

Langkah:

1. Pair 60 menit dengan C: jalankan satu fold LSTM bersama di Kaggle, pahami tiap sel notebook.
2. Salin `configs/lstm.yaml` menjadi `configs/gru.yaml`. Ubah hanya `cell_type`. Hyperparameter lain sama.
3. Latih fold 0 dengan seed 0. Bandingkan kurva loss dengan LSTM fold 0. Bila GRU tidak belajar, periksa learning rate dulu, bukan arsitektur.
4. Latih lima fold, tiga seed (15 pelatihan). Simpan log waktu per epoch.
5. Tulis file prediksi val dan uji per fold, jalankan `scripts/evaluate_predictions.py`.
6. Serahkan file prediksi ke B untuk agregasi (B7).

### G2. GRU: tuning terbatas dan ablation GRU

- Jadwal: 4 Feb sampai 13 Feb (Eksperimen penuh)
- Estimasi: 10 jam
- Butuh: G1, C4
- Pengganti sementara: ruang pencarian yang sama dengan LSTM (dari C4)
- Keluaran: results/tuning_gru.csv, baris GRU di tabel ablation
- Selesai bila: Jumlah trial sama dengan LSTM dan tertulis; ablation 1 dan 6 selesai untuk GRU

Langkah:

1. Pakai ruang pencarian C4 tanpa perubahan: hidden {32, 64, 96}, dropout {0,1; 0,2; 0,3}, lr {3e-4, 1e-3}, 8 trial per fold.
2. Tuning hanya memakai sumur validasi fold dalam. Tulis pernyataan itu di kepala notebook.
3. Jalankan ablation satu skala vs multi-skala untuk GRU (satu seed, lima fold).
4. Isi baris GRU di `results/ablation.csv` lewat skrip, bukan ketik manual.

### G3. Perbandingan efisiensi LSTM dan GRU

- Jadwal: 10 Feb sampai 14 Feb (Eksperimen penuh)
- Estimasi: 4 jam
- Butuh: G1, C6
- Pengganti sementara: scripts/bench_model.py (sudah jalan pada bobot acak)
- Keluaran: results/efficiency.csv: parameter, latensi median dan p95, waktu latih per epoch
- Selesai bila: Diukur pada mesin yang sama untuk kedua sel, 50 ulangan, mesin dan versi torch tertulis

Langkah:

1. Jalankan `python scripts/bench_model.py` di laptop dan di Colab CPU. Catat jumlah thread.
2. Catatan awal: pada uji 25 Des (CPU 2 thread, torch 2.16) GRU 102.801 parameter tetapi LEBIH LAMBAT dari LSTM. Jangan menulis 'GRU lebih cepat' sebelum diukur ulang.
3. Ukur mode streaming (`StreamingRunner`) untuk 1 jam data: total waktu dan waktu per keluaran.
4. Tulis kesimpulan satu kalimat: bandingkan latensi dengan langkah 10 detik. Bila keduanya jauh di bawah 10 detik, latensi bukan pembeda dan peran GRU adalah 'parameter lebih sedikit dengan hasil setara atau tidak'.

### A8. Alat uji ketahanan data

- Jadwal: 6 Feb sampai 12 Feb (Eksperimen penuh)
- Estimasi: 5 jam
- Butuh: A1
- Pengganti sementara: tidak ada
- Keluaran: src/ewa/preprocess/perturb.py, results/robustness.csv
- Selesai bila: Tiga gangguan bisa dipasang ke instance mana pun lewat satu fungsi; B dan C menjalankannya untuk modelnya

Langkah:

1. Tulis tiga fungsi yang bekerja pada DataFrame mentah: hilangkan satu sensor kunci, bekukan satu sensor mulai detik t, tambah derau k kali IQR.
2. Uji bahwa gangguan hanya mengubah sensor yang diminta dan label tidak berubah.
3. Sediakan `scripts/run_robustness.py --pred-fn ...` yang memanggil model lewat kontrak prediksi.
4. B menjalankan untuk EWMA dan RF, C untuk LSTM, A untuk GRU. Hasil digabung B di B7.

## B. Baseline dan logika alarm

### B0. Lingkungan dan aliran probabilitas sintetis

- Jadwal: 27 Des sampai 28 Des (Abstrak dan Sesi 0)
- Estimasi: 3 jam
- Butuh: S0
- Pengganti sementara: ewa.mocks.proba_stream sudah ada
- Keluaran: notebooks/b0_alarm_playground.ipynb
- Selesai bila: B bisa membuat aliran dengan delay dan alarm palsu tertentu lalu menebak hasil metriknya sebelum dijalankan

Langkah:

1. Buka `src/ewa/mocks/synthetic.py`. Buat satu garis waktu dan satu aliran dengan `delay_s=300, fa_at=(2000,)`.
2. Plot `p_event` terhadap waktu dengan pita warna fase. Tandai theta.
3. Jalankan `run_alarm` dengan k = 1, 3, 6. Tebak dulu jumlah episode, lalu cocokkan.
4. Ubah `merge_gap_s` dari 600 ke 60. Lihat episode terpecah. Catat intuisi di notebook.

### B1. EWMA control chart

- Jadwal: 6 Jan sampai 12 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 8 jam
- Butuh: A0
- Pengganti sementara: preprocess_instance v0 pada 20 instance subset dev
- Keluaran: src/ewa/models/ewma.py versi 1, results/predictions/ewma_dev.parquet
- Selesai bila: Pada subset dev ada pasangan (theta, k) yang memenuhi beban alarm di bawah 5%; desain tertulis di ADR-0005

Langkah:

1. Jalankan `python scripts/run_skeleton.py --data ... --manifest data/dev_subset_manifest.csv`. Catat hasil awal.
2. Temuan uji asap 25 Des: EWMA v0 dengan acuan sejam pertama yang dibekukan menyala 64 sampai 100% waktu normal pada 10 instance dev. Penyebab yang perlu diperiksa: sinyal sumur bergeser pelan dari acuan awal.
3. Plot untuk 4 instance normal: nilai ternormalisasi 3 sensor (P-TPT, T-TPT, P-MON-CKP) sepanjang instance. Lihat seberapa jauh ia menjauh dari nol.
4. Rancang perbaikan dua kecepatan: skor = |EWMA cepat (lam 0,01) dikurangi EWMA lambat (lam 0,0005)| dibagi sigma. Keduanya kausal. Tulis sebagai kelas `EwmaDiffDetector`.
5. Kalibrasi sigma dari statistik itu sendiri pada periode normal training (MAD), seperti di `EwmaDetector.fit`.
6. Uji per sensor: sensor mana yang paling sering memicu saat normal. Pertimbangkan hanya memakai sensor analog (bukan ESTADO).
7. Susun kurva dengan `tradeoff_curve` pada sumur val subset dev. Hanya untuk memilih desain, bukan untuk dilaporkan.
8. Tulis ADR-0005: varian mana yang dipakai dan kenapa. Simpan file prediksi dev untuk A3.

### B3. Logika alarm dan pemilihan ambang pada anggaran

- Jadwal: 8 Jan sampai 16 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 8 jam
- Butuh: B0
- Pengganti sementara: aliran sintetis, lalu prediksi EWMA dev sendiri
- Keluaran: src/ewa/alarm versi 1, uji tambahan
- Selesai bila: Pemilihan ambang di validasi lalu dibekukan di uji berjalan untuk tiga anggaran; uji kasus tepi hijau

Langkah:

1. Tambah uji: aliran dengan lonjakan palsu 30, 60, 120 detik. Tentukan k terkecil yang menyaring masing-masing.
2. Tambah uji `select_at_budget`: bila tidak ada pasangan yang memenuhi anggaran, hasil None dan pelaporan menulis 'tidak tercapai'.
3. Tulis fungsi `apply_frozen_threshold(preds_test, pick)` supaya ambang uji tidak bisa terpilih ulang secara tidak sengaja.
4. Periksa batas beban alarm 5%: plot beban terhadap theta pada dev. Usulkan nilai lain lewat PR protokol bila perlu (sebelum A2 dikunci).
5. Tentukan jeda penggabungan episode: bandingkan 5, 10, 30 menit pada dev. Usulkan satu nilai ke PROTOCOL.md sebelum A2.
6. Hubungkan ke `scripts/run_cv.py` dan jalankan pada subset dev dengan `configs/ewma_dev.yaml`.

### B2. Random Forest dengan fitur window

- Jadwal: 13 Jan sampai 23 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 10 jam
- Butuh: A0
- Pengganti sementara: iter_windows v0 pada subset dev; setelah A1 pakai cache
- Keluaran: src/ewa/models/rf.py versi 1, results/predictions/rf_fold*.parquet
- Selesai bila: RF lima fold selesai di laptop dalam waktu yang tercatat; fitur terpenting per kelas terdokumentasi

Langkah:

1. Jalankan `instance_features` pada 20 instance dev. Catat jumlah window dan waktu.
2. Latih RF pada dev train, nilai di dev val. Lihat confusion matrix per window (hanya diagnosis).
3. Tambah fitur beda tekanan antar titik: P-MON-CKP dikurangi P-JUS-CKGL, P-PDG dikurangi P-TPT. Tangani sensor kosong dengan indikator.
4. Atur jumlah window training: langkah 60 detik untuk normal, 10 detik untuk transient. Periksa memori.
5. Setelah A2: jalankan lima fold resmi lewat `scripts/run_cv.py --config configs/rf.yaml`.
6. Simpan `feature_importances_` per fold ke `results/rf_importance.csv`.
7. Bandingkan dengan satu jalan LightGBM pada fold 0 saja. Bila bedanya kecil, tetap RF dan catat di ADR-0006.

### B4. Saringan operasi: tiga varian

- Jadwal: 20 Jan sampai 30 Jan (Kasus final dan keputusan arah)
- Estimasi: 8 jam
- Butuh: B3
- Pengganti sementara: kolom ESTADO-* dan state pada subset dev
- Keluaran: suppress_from_sensors versi 1, tabel pengaruh saringan
- Selesai bila: Tiga varian jalan lewat konfigurasi; pengaruh pada alarm palsu DAN pada deteksi dilaporkan

Langkah:

1. Hitung pada dev: berapa kali katup berubah status per hari normal, berapa kali choke bergeser lebih dari 5%.
2. Plot 5 alarm palsu EWMA: apakah didahului perubahan katup atau choke dalam 30 menit.
3. Tentukan `hold_s` dan `choke_delta` di validasi, bukan di uji.
4. Jalankan tiga varian (none, sensor, oracle) untuk EWMA dan RF.
5. Laporkan dua kolom: alarm palsu yang hilang dan kejadian yang jadi terlewat. Audit menunjukkan 24,3% waktu transient berstatus state bukan 0, jadi saringan oracle bisa menahan alarm benar.

### B5. Baseline aturan fisika sederhana (boleh dipotong pertama)

- Jadwal: 28 Jan sampai 3 Feb (Eksperimen penuh)
- Estimasi: 4 jam
- Butuh: B3
- Pengganti sementara: tidak ada
- Keluaran: src/ewa/models/rules.py
- Selesai bila: Satu aturan per kelompok kejadian, dinilai dengan protokol yang sama

Langkah:

1. Aturan 1: penurunan T-TPT lebih dari x IQR dalam 6 jam (arah hidrat).
2. Aturan 2: kenaikan beda tekanan melintasi choke produksi dalam 6 jam (arah scaling atau restriksi).
3. Bungkus sebagai `predict_frame` supaya masuk pipa alarm dan metrik yang sama.
4. Margin suhu hidrat hanya sebagai catatan: komposisi gas tidak diketahui, jadi tidak dihitung.

### B6. Kalibrasi probabilitas lintas model

- Jadwal: 1 Feb sampai 10 Feb (Eksperimen penuh)
- Estimasi: 4 jam
- Butuh: B2, C3
- Pengganti sementara: prediksi RF sendiri
- Keluaran: plot kalibrasi per model, results/calibration.csv
- Selesai bila: Reliability diagram RF, LSTM, GRU pada sumur validasi dan uji; ECE tercatat

Langkah:

1. Tulis `scripts/calibration_report.py`: baca file prediksi, buat reliability diagram 10 bin dan ECE.
2. RF: bandingkan tanpa kalibrasi dan temperature scaling pada p_event.
3. LSTM dan GRU: pakai suhu yang dipasang C dan A di validasi.
4. Catat bahwa pemilihan ambang pada anggaran tidak bergantung pada kalibrasi; kalibrasi berguna untuk tampilan probabilitas ke operator.

### B7. Agregasi hasil, tabel, dan grafik akhir

- Jadwal: 8 Feb sampai 17 Feb (Eksperimen penuh)
- Estimasi: 10 jam
- Butuh: B2, C3, G1, A3
- Pengganti sementara: file prediksi dev dari tiap metode
- Keluaran: scripts/make_figures.py, results/main_table.csv, figur kurva trade-off
- Selesai bila: Satu perintah `make figures` membuat semua tabel dan gambar dari file prediksi

Langkah:

1. Kumpulkan file prediksi empat metode. Periksa tiap file dengan `check_prediction_frame`.
2. Tabel utama: metode x anggaran x kelas: tingkat deteksi, median delay, median lead time, n kejadian, n sumur, interval.
3. Gambar 1: kurva lead time (atau tingkat deteksi) terhadap alarm palsu per sumur-hari, satu garis per metode, kelas 8 dan kelas 2.
4. Gambar 2: garis waktu satu instance uji dengan alarm empat metode.
5. Gambar 3: ablation sebagai diagram batang dengan interval.
6. Gaya seragam: satu file `src/ewa/viz/style.py`, satuan di sumbu, n kejadian di judul.
7. Jalankan `make figures` dari clone bersih.

### B8. Ablation terkait alarm

- Jadwal: 6 Feb sampai 14 Feb (Eksperimen penuh)
- Estimasi: 6 jam
- Butuh: B4
- Pengganti sementara: tidak ada
- Keluaran: baris alarm di results/ablation.csv
- Selesai bila: Ablation 7, 8, 10 dari PROTOCOL.md selesai untuk EWMA dan RF

Langkah:

1. Split acak per instance vs per sumur untuk RF: jalankan sekali, laporkan selisihnya sebagai besarnya kebocoran.
2. Dengan dan tanpa instance unlabeled_event dihitung normal.
3. Tiga varian saringan (dari B4) masuk tabel.
4. Toleransi label 0 dan 5 menit.

## C. Arsitektur sekuens dan LSTM

### C0. Lingkungan GPU dan backbone pada tensor sintetis

- Jadwal: 27 Des sampai 29 Des (Abstrak dan Sesi 0)
- Estimasi: 4 jam
- Butuh: S0
- Pengganti sementara: tensor acak dan instance sintetis
- Keluaran: notebooks/c0_colab_setup.ipynb, catatan waktu per epoch
- Selesai bila: `scripts/train_seq.py --synthetic` jalan di Colab dan Kaggle dengan GPU; C bisa menjelaskan bentuk tiap tensor

Langkah:

1. Buat notebook Colab: clone repo (token pribadi), `pip install -e .[deep]`, `make test`.
2. Jalankan `python scripts/train_seq.py --cell lstm --synthetic --epochs 3` di CPU dan GPU. Catat detik per epoch.
3. Ulangi di Kaggle. Catat kuota GPU mingguan yang tersisa.
4. Baca `src/ewa/models/backbone.py` dari atas ke bawah. Di notebook cetak bentuk tensor setelah tiap blok.
5. Hitung parameter per blok dengan tangan untuk LSTM dan GRU, cocokkan dengan `count_parameters`.
6. Tulis `docs/learning/lstm_gru_notes.md`: satu halaman dengan kata-kata sendiri.

### C1. Dataset malas, sampler seimbang, augmentasi

- Jadwal: 6 Jan sampai 12 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 8 jam
- Butuh: A0
- Pengganti sementara: iter_windows v0 dan subset dev; setelah A1 pakai cache
- Keluaran: src/ewa/windows/lazy.py versi 1, src/ewa/models/augment.py
- Selesai bila: Satu epoch pada subset dev selesai; distribusi kelas per batch tercetak dan seimbang

Langkah:

1. Baca `LazyWindowDataset`. Buat dari 20 instance dev, cetak `len`, jumlah window per kelas.
2. Periksa `sample_weights`: ambil 2.000 sampel, hitung porsi per kelas dan per sumur.
3. Tentukan `max_normal_per_instance` supaya kelas 0 dan 4 tidak menenggelamkan kelas lain.
4. Tulis augmentasi yang bekerja pada window: derau Gauss kecil, skala acak 0,9 sampai 1,1, bekukan satu sensor acak, kosongkan satu sensor acak. Semua hanya saat training.
5. Uji: augmentasi tidak mengubah label dan tidak menghasilkan NaN.
6. Ukur `DataLoader` dengan `num_workers` 0, 2, 4 di Colab: window per detik.

### C2. Loop pelatihan LSTM dan benchmark waktu

- Jadwal: 10 Jan sampai 17 Jan (Toolkit v1 (sebelum pengumuman finalis))
- Estimasi: 10 jam
- Butuh: C1
- Pengganti sementara: subset dev dengan dev_split
- Keluaran: scripts/train_seq.py jalur data asli, results/timing.md
- Selesai bila: LSTM overfit pada 2 instance (uji kewarasan), lalu belajar pada dev; estimasi GPU-jam untuk lima fold tertulis

Langkah:

1. Uji kewarasan 1: latih pada 2 instance sampai loss mendekati nol. Bila tidak bisa, ada bug di label atau loss.
2. Uji kewarasan 2: acak label. Loss validasi harus tidak turun.
3. Latih pada dev train, pantau empat komponen loss secara terpisah.
4. Pasang bobot kelas dari frekuensi training (akar kebalikan frekuensi), focal gamma 2.
5. Early stopping pada loss validasi sumur val, patience 5.
6. Catat detik per 1.000 batch di T4. Hitung: window per epoch x epoch x 5 fold x 3 seed. Tulis `results/timing.md` dengan label [diukur].
7. Bila estimasi melebihi 25 GPU-jam, turunkan dulu jumlah window normal, lalu hidden, lalu jumlah seed.

### C3. Pelatihan LSTM per fold dan file prediksi

- Jadwal: 20 Jan sampai 3 Feb (Kasus final dan keputusan arah)
- Estimasi: 12 jam
- Butuh: A2, C2, A1
- Pengganti sementara: split dev dan cache v0 sampai A1 dan A2 selesai
- Keluaran: results/predictions/lstm_fold*.parquet, checkpoint per fold
- Selesai bila: Lima fold, tiga seed selesai; file prediksi lolos kontrak; A bisa menjalankan ulang dengan cell_type gru

Langkah:

1. Ganti pemuat data ke cache A1 dan manifest A2. Jalankan ulang uji kewarasan 1.
2. Notebook Kaggle `train_fold.ipynb`: parameter `fold`, `seed`, `cell_type`. Satu sesi = satu fold.
3. Simpan checkpoint terbaik, riwayat loss, dan konfigurasi ke satu folder per jalan.
4. Inferensi langkah 10 detik pada sumur val dan uji fold itu. Tulis file prediksi dengan kolom `split`.
5. Rata-rata probabilitas tiga seed sebelum alarm (ensemble). Simpan juga simpangan antar seed.
6. Jalankan `scripts/run_cv.py --config configs/lstm.yaml --predictions-only` untuk mendapat tabel.
7. Serah terima ke A (G1): 60 menit pair, lalu A menjalankan sendiri fold 0 GRU.

### C4. Tuning hyperparameter terbatas

- Jadwal: 30 Jan sampai 8 Feb (Eksperimen penuh)
- Estimasi: 10 jam
- Butuh: C3
- Pengganti sementara: tidak ada
- Keluaran: results/tuning_lstm.csv, configs/lstm.yaml final
- Selesai bila: 8 trial per fold, hanya memakai sumur validasi; ruang pencarian dan jumlah trial tertulis sebelum dijalankan

Langkah:

1. Tulis ruang pencarian di `configs/search_space.yaml` SEBELUM menjalankan: hidden {32, 64, 96}, dropout {0,1; 0,2; 0,3}, lr {3e-4, 1e-3}.
2. Optuna, 8 trial per fold, pruner median, anggaran 10 menit per trial.
3. Tujuan tuning: loss validasi. Bukan lead time uji.
4. Catat semua trial, termasuk yang gagal.
5. Latih ulang konfigurasi terpilih dengan tiga seed. Bagikan ruang pencarian ke A untuk G2.

### C5. Kalibrasi dan ketidakpastian

- Jadwal: 4 Feb sampai 10 Feb (Eksperimen penuh)
- Estimasi: 6 jam
- Butuh: C3
- Pengganti sementara: tidak ada
- Keluaran: suhu per fold, interval antar seed
- Selesai bila: Temperature scaling dipasang di validasi tiap fold; sebaran tiga seed dilaporkan di tabel utama

Langkah:

1. Kumpulkan logit p_event sumur validasi per fold, pasang suhu dengan `fit_temperature`.
2. Terapkan suhu ke prediksi uji. Simpan suhu di file konfigurasi jalan.
3. Untuk tiap anggaran hitung metrik per seed. Laporkan rentang antar seed di samping interval bootstrap.
4. Serahkan file prediksi terkalibrasi ke B6.

### C6. Inferensi streaming dan latensi

- Jadwal: 6 Feb sampai 12 Feb (Eksperimen penuh)
- Estimasi: 5 jam
- Butuh: C3
- Pengganti sementara: bobot acak (uji sudah ada)
- Keluaran: StreamingRunner versi 1 dengan bobot terlatih, angka latensi
- Selesai bila: Mode exact sama dengan batch pada satu instance uji asli (selisih di bawah 1e-4)

Langkah:

1. Muat checkpoint fold 0. Jalankan `StreamingRunner(mode='exact')` pada satu instance uji detik demi detik.
2. Bandingkan dengan file prediksi batch. Selisih maksimum harus di bawah 1e-4.
3. Jalankan mode `stateful`. Laporkan selisihnya terhadap exact sebagai ablation, bukan hasil utama.
4. Ukur milidetik per keluaran. Serahkan ke A untuk G3.

### C7. Replikasi sederhana Maharsi dkk. (boleh jadi lampiran)

- Jadwal: 8 Feb sampai 13 Feb (Eksperimen penuh)
- Estimasi: 5 jam
- Butuh: C3
- Pengganti sementara: tidak ada
- Keluaran: configs/maharsi_like.yaml, satu baris pembanding
- Selesai bila: LSTM 1 lapis 50 unit, dropout 0,2, biner, 4 sensor, 120 detik, dinilai dengan protokol kita

Langkah:

1. Konfigurasi dari makalah [terverifikasi 25 Des]: satu lapis LSTM 50 unit, dropout 0,2, keluaran sigmoid, 4 fitur (P-TPT, T-TPT, P-MON-CKP, T-JUS-CKP), window 120 detik.
2. Catat bedanya secara jujur: mereka memakai 300 sampel, split 60/40 berstrata (bukan per sumur), dan mengeluarkan kelas 3, 4, 8.
3. Latih dengan split per sumur kita, nilai dengan metrik kejadian kita.
4. Tulis satu kalimat: ini bukan reproduksi angka mereka, ini model sekelas mereka di bawah protokol kita.

### C8. Ablation model dalam

- Jadwal: 6 Feb sampai 15 Feb (Eksperimen penuh)
- Estimasi: 10 jam
- Butuh: C3
- Pengganti sementara: tidak ada
- Keluaran: baris model dalam di results/ablation.csv
- Selesai bila: Ablation 1 sampai 5 dan 9 selesai untuk LSTM, satu seed, lima fold

Langkah:

1. Urutan menurut nilai untuk juri: (1) multi-skala vs satu skala, (5) dengan vs tanpa simulasi, (4) kanal missing dan frozen, (3) multi-task, (9) normalisasi, (2) panjang window.
2. Tiap ablation hanya mengubah satu saklar di konfigurasi. Simpan konfigurasinya.
3. Untuk simulasi: tambahkan instance simulasi hanya ke training. Catat bahwa transient kelas 8 simulasi median 4,8 jam, real 63 jam.
4. Bila GPU habis, berhenti setelah tiga ablation pertama dan tulis yang tidak dijalankan di LIMITATIONS.md.

### C9. Penjelasan per alarm (boleh dipotong)

- Jadwal: 12 Feb sampai 16 Feb (Eksperimen penuh)
- Estimasi: 4 jam
- Butuh: C3
- Pengganti sementara: tidak ada
- Keluaran: scripts/explain_alarm.py, satu gambar
- Selesai bila: Untuk satu alarm benar dan satu alarm palsu: sensor mana yang paling menurunkan p_event bila dikosongkan

Langkah:

1. Metode oklusi: kosongkan satu sensor pada window saat alarm, hitung penurunan p_event.
2. Urutkan sensor, tampilkan lima teratas.
3. Lakukan untuk satu alarm benar kelas 8 dan satu alarm palsu.
4. Tulis batasannya: oklusi menunjukkan kepekaan model, bukan sebab fisis.

## L. Lanjutan (opsional, setelah gerbang)

### L1. Dashboard replay minimum (usulan pemilik: B)

- Jadwal: 8 Feb sampai 18 Feb (Lanjutan (opsional))
- Estimasi: 8 jam
- Butuh: L0, B7
- Pengganti sementara: file prediksi tersimpan
- Keluaran: dashboard/replay.py, video cadangan
- Selesai bila: Satu halaman memutar ulang satu instance uji dari file prediksi, tanpa menjalankan model

Langkah:

1. Baca `dashboard/README.md` (spesifikasi).
2. Streamlit satu halaman: sinyal 3 sensor, p_event, status alarm, label ahli, penanda lead time.
3. Hanya membaca `results/` dan file prediksi.
4. Rekam layar 60 detik sebagai cadangan.

### L2. Kalkulator nilai minimum (usulan pemilik: A)

- Jadwal: 8 Feb sampai 18 Feb (Lanjutan (opsional))
- Estimasi: 6 jam
- Butuh: L0, B7
- Pengganti sementara: kurva trade-off
- Keluaran: satu grafik biaya terhadap ambang, satu slide
- Selesai bila: Semua biaya berlabel asumsi; frekuensi kejadian adalah masukan, bukan dari 3W

Langkah:

1. Baca `src/ewa/value/README.md` (spesifikasi).
2. Masukan: biaya satu alarm palsu, biaya kejadian tak terdeteksi, nilai tiap jam lead time, frekuensi kejadian per sumur-tahun. Semua rentang asumsi.
3. Keluaran: biaya harapan relatif terhadap ambang, dengan pita rentang asumsi.
4. Tidak ada angka rupiah atau dolar yang disajikan sebagai hasil.

## Langkah berikutnya
Sesi 0 (26 Des): tiap orang membaca bagian perannya dan menandai langkah yang belum jelas.
