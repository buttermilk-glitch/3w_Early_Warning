# Rencana proyek: kerja paralel, dependensi, kalender, RACI

Ringkasan 5 baris:
1. B dan C tidak menunggu A: repo sudah berisi versi awal (v0) semua antarmuka beserta tiruannya.
2. Pekerjaan A dipecah jadi empat serahan kecil (A0 sampai A3), diurutkan menurut siapa yang paling menunggu.
3. Tiap Sabtu ada hari integrasi: tiruan diganti komponen asli, CI harus hijau.
4. Jalur kritis: A2 (split resmi, 13 Jan), C3 (prediksi LSTM, 3 Feb), B7 (tabel akhir, 17 Feb).
5. Tenggat internal selalu sehari lebih awal dari tenggat panitia.

## Kenapa rencana lama membuat B dan C menunggu

Rencana lama berurutan: minggu 1 sampai 2 data dan split (A), minggu 3 sampai 4 baseline (B), minggu 5 sampai 6 model dalam (C). B dan C baru bisa mulai setelah A selesai. Rencana baru memutus ketergantungan itu dengan empat cara:

| Cara | Isi | Status |
|---|---|---|
| Kontrak dulu | bentuk data antar peran ditetapkan di `contracts.py` sebelum ada yang menulis isinya | sudah ada, disahkan di Sesi 0 |
| Tiruan untuk tiap kontrak | data sintetis, aliran probabilitas tiruan, model tiruan | sudah ada di `src/ewa/mocks/` |
| Subset dev tetap | 20 instance real, semua kelas, 15 sumur, dengan split dev | sudah ada di `data/dev_subset_manifest.csv` |
| Serahan A bertahap | cache v0 (9 Jan), window v1 (12 Jan), split resmi (13 Jan), metrik v1 (19 Jan) | dijadwalkan |

Akibatnya tiap tugas B dan C dimulai dari versi awal yang sudah jalan, lalu komponennya diganti dengan versi asli pada hari integrasi.

## Graf dependensi

| Tugas | Butuh dari | Versi asli tersedia | Pengganti sementara (sudah ada) | Jalur kritis |
|---|---|---|---|---|
| B1 EWMA | A: nilai ternormalisasi | A1, 12 Jan | `preprocess_instance` v0 + 20 instance subset dev |  |
| B3 logika alarm | C/B: deret probabilitas | B1, 12 Jan | `ewa.mocks.proba_stream` (delay dan alarm palsu bisa diatur) |  |
| B3 pemilihan ambang | A: metrik kejadian | A3, 19 Jan | `ewa.metrics.events` v0 (36 uji hijau) |  |
| B2 Random Forest | A: window dan label | A1, 12 Jan | `iter_windows` v0 pada subset dev |  |
| B2 lima fold | A: split resmi | A2, 13 Jan | kolom `dev_split` di manifest dev | ya |
| C1 dataset | A: array hasil preprocessing | A1 cache v0, 9 Jan | `preprocess_instance` v0 langsung dari Parquet |  |
| C2 loop pelatihan | A: label per window | A1, 12 Jan | `LazyWindowDataset` v0 + instance sintetis |  |
| C3 pelatihan per fold | A: split resmi dan cache | A2, 13 Jan; A1, 12 Jan | split dev sampai 13 Jan | ya |
| A3 metrik | B/C: file prediksi | B1, 12 Jan | `proba_stream` sintetis dengan jawaban yang diketahui |  |
| G1 GRU (A) | C: skrip pelatihan dan konfigurasi | C3 fold 0, sekitar 27 Jan | `scripts/train_seq.py --cell gru --synthetic` | ya |
| B7 tabel akhir | A, C: file prediksi 4 metode | 13 Feb | file prediksi dev | ya |
| S5 klaim | B: tabel utama | B7, 17 Feb | tabel dev untuk latihan membaca | ya |

Issue berlabel `blocker`: S0, S1, S5, S10, A0, A1, A2, A3, B3, B7, C2, C3.

## Kalender harian, 26 Des sampai 5 Jan

| Tanggal | Hari | Bersama | A | B | C |
|---|---|---|---|---|---|
| 26 Des | Sab | Sesi 0 (3 jam, bertiga): clone, uji, skeleton, kontrak, pilih peran, kerangka abstrak | Sesi 0 | Sesi 0 | Sesi 0 |
| 27 Des | Min | Unduh template abstrak, catat format. Kirim pertanyaan ke panitia (S2) | A0: unduh 3W, jalankan audit ulang | B0: taman bermain alarm sintetis | C0: Colab dan Kaggle, train sintetis |
| 28 Des | Sen | Menulis bagian abstrak masing-masing (draf Inggris) | A0: subset dev dibagikan; tulis bagian data dan protokol | Tulis bagian baseline, alarm, nilai operasional | Tulis bagian metode sekuens dan batasan |
| 29 Des | Sel | DRI menggabung draf jadi satu suara. Sinkron 30 menit malam | Baca Vargas dkk. dan Marins dkk. | Baca Fernandes Jr. dkk. dan Turan dan Jaschke | C0 selesai; baca Maharsi dkk. dan Bronstad dkk. |
| 30 Des | Rab | Sunting silang (A sunting C, B sunting A, C sunting B) | Sunting bagian C | Sunting bagian A | Sunting bagian B |
| 31 Des | Kam | Kirim draf ke pembaca luar. Sinkron 30 menit | Periksa semua angka terhadap audit_summary.md | Periksa klaim terlarang | Periksa konsistensi metode dengan repo |
| 1 Jan | Jum | Libur. Cadangan untuk yang tertinggal | - | - | - |
| 2 Jan | Sab | Masukkan revisi pembaca luar, pindah ke template resmi, cek identitas universitas | Daftar periksa format | Daftar periksa format | Daftar periksa format |
| 3 Jan | Min | Pembacaan keras bersama (30 menit). Bekukan teks | Bisa menjelaskan tiap kalimat | Bisa menjelaskan tiap kalimat | Bisa menjelaskan tiap kalimat |
| 4 Jan | Sen | KIRIM ABSTRAK (target). Ekspor PDF, nama file, unggah, simpan bukti | Pemeriksa nama file dan properti PDF | Pengunggah | Saksi dan penyimpan bukti |
| 5 Jan | Sel | Tenggat resmi 23.59 WIB. Hanya cadangan bila situs bermasalah | - | - | - |

Selama periode ini pekerjaan teknis dibatasi pada Sesi 0, walking skeleton, A0, B0, C0. Abstrak didahulukan.

## Kalender mingguan, 6 Jan sampai 20 Mar

| Minggu | Tema | A | B | C | Titik temu |
|---|---|---|---|---|---|
| 6 Jan sampai 10 Jan | Toolkit: fondasi | A1 preprocessing, cache v0 diumumkan (9 Jan) | B1 EWMA dua kecepatan; B3 mulai | C1 dataset malas; C2 mulai | Sab 9 Jan: integrasi 1 |
| 11 Jan sampai 17 Jan | Toolkit: kunci protokol | A2 split resmi, tag protocol-v1 (13 Jan); A3 mulai | B3 selesai; B2 mulai di dev | C2 selesai, estimasi GPU-jam | Sab 16 Jan: integrasi 2, baca tabel cakupan fold |
| 18 Jan sampai 24 Jan | Pengumuman finalis (sekitar 20 Jan) | A3 selesai (19 Jan); A4 mulai | B2 lima fold; B4 mulai | C3 mulai di Kaggle | Rab 20 Jan: pengumuman. Sab 23 Jan: integrasi 3 |
| 25 Jan sampai 31 Jan | Kasus final dirilis (20 sampai 27 Jan), keputusan arah | A4 selesai; G1 mulai (pair dengan C) | B4 selesai; B5 opsional | C3 lanjut; C4 mulai | Dalam 48 jam setelah rilis: rapat pemetaan kasus. Sab 30 Jan: gerbang lanjutan (L0) |
| 1 Feb sampai 7 Feb | Eksperimen penuh 1 | G1 lima fold; A8 mulai | B6 kalibrasi; B8 mulai | C3 selesai (3 Feb); C4, C5, C8 | Sab 6 Feb: integrasi 5, tabel utama pertama |
| 8 Feb sampai 14 Feb | Eksperimen penuh 2 | G2, G3, A8 selesai | B7 tabel dan figur; B8 selesai | C6, C7, C8; C9 bila sempat | Sab 13 Feb: integrasi 6, semua prediksi terkumpul |
| 15 Feb sampai 21 Feb | Bekukan hasil | S5 klaim; naskah bagian data | B7 selesai (17 Feb), `results-v1` | S5 klaim; naskah bagian model | Rab 17 Feb: results-v1. Sab 20 Feb: latihan 1 |
| 22 Feb sampai 27 Feb | Paket final | S10 clone bersih, zip | Slide hasil, video | Slide model, latihan | Jum 26 Feb: KIRIM. Sab 27 Feb: tenggat (cadangan) |
| 28 Feb sampai 6 Mar | Latihan presentasi | Tanya jawab topik data, metrik, GRU | Tanya jawab topik baseline, alarm | Tanya jawab topik arsitektur, LSTM | Dua sesi tanya jawab; pesan tiket Surabaya ke Bandung |
| 7 Mar sampai 13 Mar | Latihan dengan juri tiruan | Latihan penuh | Latihan penuh | Latihan penuh | Satu sesi dengan dosen atau senior sebagai juri |
| 14 Mar sampai 20 Mar | Bandung | Cadangan demo luring di laptop A | Cadangan slide PDF di flashdisk | Cadangan video | Rab 17 Mar: berangkat. Kam 18: technical meeting. Jum 19: final. Sab 20: gala |

## Estimasi jam dan keseimbangan beban

| Peran | Tugas sendiri | Tugas bersama | Jumlah |
|---|---|---|---|
| A | 71 | 57 | 128 |
| B | 61 | 57 | 118 |
| C | 74 | 57 | 131 |

Asumsi kapasitas: 10 jam per minggu per orang setelah abstrak (pertanyaan ini belum dijawab, jadi masih asumsi). Dari 26 Des sampai 27 Feb ada sekitar 9 minggu, jadi kapasitas sekitar 90 jam per orang, ditambah 3 minggu latihan sesudahnya. Rencana inti melebihi kapasitas itu sekitar 25 sampai 38 jam per orang (lembar Estimasi Jam di buku kerja menghitungnya). Dua jalan keluar: naik ke sekitar 14 jam per minggu, atau memotong. Daftar potong di bawah menghemat 10 sampai 25 jam per orang, jadi dengan 10 jam per minggu sebagian ablation memang tidak akan terkejar. Putuskan ini di Sesi 0, bukan di bulan Februari.

Urutan pemotongan yang disepakati di depan: (1) B5 aturan fisika, (2) C9 penjelasan per alarm, (3) C7 model sekelas Maharsi jadi lampiran, (4) ablation 2, 3, 9, (5) G2 dipersempit jadi tanpa tuning terpisah, (6) seed dari 3 ke 2.

B paling ringan pada tugas sendiri, karena itu tugas lintas-model (kalibrasi B6, agregasi dan figur B7) ada di B.

## RACI

| Kegiatan | A | B | C |
|---|---|---|---|
| Audit data dan kamus data | A/R | I | I |
| Preprocessing dan windowing | A/R | C | C |
| Split resmi dan PROTOCOL.md | A/R | C | C |
| Metrik dan bootstrap | A/R | C | I |
| EWMA dan Random Forest | C | A/R | I |
| Logika alarm dan ambang | C | A/R | I |
| Saringan operasi | I | A/R | I |
| Arsitektur backbone | C | I | A/R |
| Pelatihan dan tuning LSTM | I | I | A/R |
| Pelatihan dan tuning GRU | A/R | I | C |
| Efisiensi LSTM vs GRU | A/R | I | C |
| Kalibrasi lintas model | I | A/R | C |
| Agregasi hasil dan figur | C | A/R | C |
| Ablation model dalam | I | I | A/R |
| CI dan reproduksibilitas | A/R | I | I |
| Abstrak | R | R | R |
| Slide, naskah, video | R | R | R |
| Bank tanya jawab | R | R | R |
| Verifikasi ke panitia | R | R | R |

A/R = penanggung jawab akhir sekaligus pelaksana, R = pelaksana, C = dimintai pendapat, I = diberi tahu.

## Penanggung jawab bergilir (DRI) tugas bersama

| Tugas | DRI | Catatan |
|---|---|---|
| Abstrak (S1) | ditentukan di Sesi 0 | bergilir tidak berlaku: satu DRI sampai terkirim |
| Verifikasi panitia (S2) | anggota yang paling cepat balas pesan |  |
| Literatur (S3) | C | karena replikasi Maharsi ada di C |
| Hari integrasi (S4) | bergilir A, B, C tiap Sabtu | DRI menulis notulen |
| Klaim (S5) | B | pemilik tabel utama |
| Slide dan naskah (S6) | A |  |
| Video (S7) | B |  |
| Tanya jawab (S8) | C |  |
| Konsultasi domain (S9) | A |  |
| Paket final (S10) | A | pemilik README dan CI |

## Mitigasi bus factor

- Semua anggota menjalankan `make test` dan `make skeleton` di laptopnya sejak Sesi 0.
- Tiap hari integrasi, DRI bergilir menjalankan seluruh pipa di laptopnya, bukan pemilik komponen.
- Reviewer PR wajib menjalankan kode, bukan hanya membaca.
- Notebook Kaggle `train_fold.ipynb` dipakai C dan A, jadi dua orang bisa melatih model dalam.
- Kredensial bersama (Kaggle, Drive) dicatat di satu catatan privat tim, bukan di repo.

## Ritme kerja

- Standup asinkron tiap hari kerja, tiga baris di grup.
- Sinkron Rabu malam 30 menit: hanya hambatan.
- Sabtu hari integrasi 2 jam (tugas S4).
- Gerbang fase lanjutan: 30 Jan, setelah kasus final dirilis (tugas L0). Usulan syarat sisa waktu: paling sedikit 21 hari sebelum 27 Feb, karena versi minimum dashboard dan kalkulator butuh sekitar 14 jam dan minggu terakhir dipakai untuk slide dan video.

## Langkah berikutnya
Sesi 0, 26 Des. Lihat tugas S0 di `docs/langkah_rinci.md`.
