# Spesifikasi arsitektur: EWMA, Random Forest, LSTM, GRU

Ringkasan 5 baris:
1. Empat metode menerima informasi yang sama (20 sensor, 180 detik terakhir ditambah tren 6 jam) dan mengeluarkan format prediksi yang sama.
2. LSTM dan GRU adalah **satu backbone** dengan parameter `cell_type`; hanya sel rekuren yang berbeda.
3. Backbone punya dua cabang (pendek dan panjang), pooling atensi, dan empat kepala keluaran.
4. Jumlah parameter pada hidden 64: LSTM 127.761, GRU 102.801 `[dihitung kode]`.
5. Semua kausal: RNN searah, window hanya berisi masa lalu, diuji di `tests/test_causality.py`.

## 1. Kenapa dua skala waktu

Durasi transient pada data real `[dihitung kode]`: kelas 6 median 12 menit, kelas 2 median 39 menit, kelas 7 median 40 jam, kelas 8 median 63 jam. Window 60 sampai 300 detik bisa melihat lonjakan kelas 6, tetapi buta terhadap penurunan suhu yang berlangsung berjam-jam pada hidrat. Menaikkan window 1 Hz ke 6 jam berarti 21.600 langkah per window, terlalu mahal untuk RNN.

Jalan keluarnya: cabang pendek tetap 1 Hz selama 180 detik, cabang panjang membaca **ringkasan per menit** selama 360 menit (mean, std, kemiringan, fraksi missing). Cabang panjang hanya 360 langkah tetapi mencakup 6 jam. Riwayat normal sebelum kejadian sering lebih pendek dari 6 jam (kelas 2 median 59 menit), jadi menit yang belum ada diberi mask dan tidak ikut dipooling.

## 2. Alur tensor (B = ukuran batch, F = 20 sensor, H = 64)

| Tahap | Bentuk keluaran | Isi |
|---|---|---|
| `x_short` | (B, 180, 60) | nilai, missing, frozen |
| proyeksi pendek: Linear 60 ke 64, ReLU, dropout | (B, 180, 64) | campuran antar sensor per detik |
| RNN pendek: 2 lapis searah, dropout antar lapis | (B, 180, 64) | pola berurutan dalam 3 menit |
| residual + LayerNorm | (B, 180, 64) | menstabilkan pelatihan |
| pooling atensi | (B, 64) | ringkasan berbobot atas 180 langkah |
| `x_long` + `m_long` | (B, 360, 80), (B, 360) | ringkasan per menit dan mask |
| proyeksi panjang: Linear 80 ke 64 | (B, 360, 64) | |
| RNN panjang: 1 lapis searah | (B, 360, 64) | tren jam-jaman |
| residual + LayerNorm + pooling atensi ber-mask | (B, 64) | menit tanpa data diabaikan |
| gabung + MLP 128 | (B, 128) | |
| kepala kejadian | (B,) | logit ada kejadian |
| kepala kelas | (B, 10) | logit kelas 0 sampai 9 |
| kepala fase | (B, 3) | normal, transient, steady |
| kepala waktu | (B,) | log(1 + menit menuju steady) |

## 3. Jumlah parameter per blok `[dihitung kode]`

| Blok | LSTM | GRU |
|---|---|---|
| proyeksi pendek | 3.904 | 3.904 |
| RNN pendek (2 lapis) | 66.560 | 49.920 |
| norm + atensi pendek | 193 | 193 |
| proyeksi panjang | 5.184 | 5.184 |
| RNN panjang (1 lapis) | 33.280 | 24.960 |
| norm + atensi panjang | 193 | 193 |
| MLP gabungan | 16.512 | 16.512 |
| empat kepala | 1.935 | 1.935 |
| **Jumlah** | **127.761** | **102.801** |

GRU punya 3 gerbang-setara per sel dan LSTM 4, jadi blok RNN GRU tepat tiga perempat LSTM (49.920 / 66.560 = 0,75). Untuk seluruh model rasionya 0,80 karena blok lain sama.

## 4. Alasan tiap keputusan

| Keputusan | Pilihan | Alasan |
|---|---|---|
| Arah RNN | searah | bidirectional membaca masa depan di dalam window; dilarang protokol |
| Kedalaman | 2 lapis pendek, 1 lapis panjang | cukup untuk 48 kejadian lead time; model lebih besar hanya menghafal sumur |
| Normalisasi lapis | LayerNorm setelah residual | BatchNorm tidak cocok untuk batch dengan campuran sumur dan sensor kosong |
| Pooling | atensi atas langkah masa lalu | langkah terakhir saja membuang informasi; rata-rata polos meratakan lonjakan |
| Data kotor | kanal missing dan frozen + sensor dropout 10% saat training | 7 sensor nyaris selalu kosong, P-PDG konstan di 58% instance; model harus tetap jalan saat sensor hilang |
| Multi-task | kejadian, kelas, fase, waktu | kepala kejadian memberi alarm; kelas memberi jenis; fase dan waktu memberi "transient, perkiraan sisa X menit" |
| Kepala waktu | hanya dilatih pada window transient dari 48 kejadian yang mencapai steady | pada kejadian tersensor waktu menuju steady tidak diketahui |
| Ketidakseimbangan | focal loss (gamma 2) untuk kejadian, bobot kelas, sampler seimbang per (kelas, sumur), batas window normal per instance | kelas 0 dan 4 adalah 937 dari 1.119 instance |
| Anti menghafal sumur | sampler per sumur, augmentasi ringan, early stopping pada sumur validasi | validasi acak per window akan selalu tampak bagus |
| Kalibrasi | temperature scaling (1 parameter) | isotonic butuh banyak data validasi; sumur validasi hanya sekitar 10 |
| Ketidakpastian | 3 seed, probabilitas dirata-rata, rentang antar seed dilaporkan | lebih murah dari MC dropout dan mudah dijelaskan |
| Tuning | 8 trial per fold, ruang pencarian ditulis dulu | mencegah tuning tanpa batas terhadap fold uji |

## 5. Dari keluaran model ke peringatan

Tiap 10 detik model memberi: `p_event`, kelas paling mungkin, fase, dan perkiraan menit menuju steady. Logika alarm (bagian 5 PROTOCOL.md) memutuskan kapan alarm berbunyi. Kalimat untuk operator: "Sumur X: kemungkinan hidrat di lini produksi, fase transient, perkiraan 9 jam menuju steady." Perkiraan waktu dilatih dari sedikit kejadian, jadi di slide disebut sebagai fitur percobaan dan galatnya dilaporkan terpisah.

## 6. Inferensi streaming

`StreamingRunner` menerima satu detik data per panggilan.
- Mode `exact`: menyimpan 180 detik terakhir dan 360 ringkasan menit terakhir, lalu menghitung ulang kedua cabang tiap 10 detik. Hasilnya sama persis dengan mode batch (uji `test_streaming_exact_equals_batch`). **Ini yang dipakai untuk hasil.**
- Mode `stateful`: cabang panjang membawa hidden state antar menit, satu langkah RNN per menit. Lebih murah, tetapi konteksnya tidak terpotong di 360 menit sehingga berbeda dari saat training. Dilaporkan sebagai ablation dan untuk pengukuran latensi.

Catatan: prompt awal meminta hidden state dibawa antar langkah. Kami memilih `exact` sebagai utama karena kesamaan dengan batch bisa diuji; `stateful` tetap tersedia.

Latensi satu window pada CPU 2 thread, bobot acak, 50 ulangan `[dihitung kode, 25 Des]`: LSTM median 3,9 ms; GRU median 13,5 ms. GRU lebih lambat pada mesin itu walau parameternya lebih sedikit. Keduanya jauh di bawah langkah 10 detik. Ukur ulang di G3 sebelum menyimpulkan apa pun.

## 7. Anggaran komputasi

| Besaran | Nilai | Status |
|---|---|---|
| Baris data real | 32,87 juta | dihitung kode |
| Window real pada langkah 10 detik | 3,29 juta | dihitung kode |
| Ukuran satu window float32 | sekitar 158 kB | dihitung kode |
| Preprocessing | 2,6 detik per juta baris (CPU) | dihitung kode, subset dev |
| Window training per epoch setelah pembatasan normal | 200 sampai 300 ribu | asumsi, ditetapkan di C1 |
| Waktu per epoch di GPU T4 | belum diukur | **asumsi, diukur di C2** |
| Total pelatihan: 5 fold x 3 seed x 2 sel + tuning + ablation | target di bawah 40 GPU-jam | asumsi |

Urutan penghematan bila melebihi kuota: kurangi window normal, turunkan hidden ke 32, kurangi seed dari 3 ke 2, potong ablation dari belakang daftar.

## 8. Baseline yang sebanding

**EWMA.** Masukan: nilai ternormalisasi yang sama. Skor = simpangan EWMA terbesar antar sensor dibagi sigma, sigma dihitung dari statistik EWMA itu sendiri pada periode normal training (bukan rumus teoretis). Tidak mengenali kelas. Hanya ikut hasil tingkat 1. Versi dua kecepatan dirancang di B1.

**Random Forest.** Masukan: fitur dari window yang sama: mean, std, min, maks, kemiringan, fraksi missing dan frozen untuk 180 detik, ditambah tren 1 jam dan 6 jam dari ringkasan menit. 300 pohon, `min_samples_leaf` 20, bobot kelas seimbang. Mengeluarkan probabilitas 10 kelas; `p_event` = 1 dikurangi probabilitas normal.

**Model sekelas Maharsi dkk. (2025).** LSTM 1 lapis 50 unit, dropout 0,2, biner, 4 sensor, 120 detik `[terverifikasi]`, dinilai dengan protokol kita. Bukan reproduksi angka mereka.

## 9. Ablation

Daftar ada di PROTOCOL.md bagian 10. Tiap ablation mengubah satu saklar di `configs/lstm.yaml` (`use_long`, `multitask`, `cell_type`, `norm_mode`, dan seterusnya).

## Langkah berikutnya
1. C membaca `src/ewa/models/backbone.py` dan mencetak bentuk tensor tiap blok (tugas C0).
2. C mengukur waktu per epoch di T4 (tugas C2) dan mengganti baris "belum diukur".
3. A mengukur ulang latensi LSTM dan GRU (tugas G3).
