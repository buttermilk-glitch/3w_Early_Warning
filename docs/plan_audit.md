# Tahap 0: pemahaman, audit rencana, dan keputusan

Ringkasan 5 baris:
1. Rencana tim sehat arahnya: yang dijual adalah cara ukur, bukan model. Booklet mendukung arah itu.
2. Audit data pada 25 Des mengubah beberapa hal penting: hanya 48 kejadian real bisa diukur lead time-nya.
3. Kesebelas isu dari prompt sudah punya keputusan tertulis; ada 9 isu tambahan yang ditemukan.
4. Pembagian tugas dirombak: B dan C mulai hari pertama dengan versi awal dan tiruan yang sudah ada di repo.
5. Enam hal masih harus ditanyakan ke panitia; tidak satu pun boleh diperlakukan sebagai fakta.

## Pemahaman dalam 10 baris

1. Lomba: IPFEST 2027 Hackathon, Chamber 2, penyisihan berupa abstrak (tenggat 5 Jan 2027 pukul 23.59 WIB), tujuh tim ke final di Bandung.
2. Gagasan: peringatan dini kejadian sumur pada Petrobras 3W 2.0.0, diukur dengan lead time dan alarm palsu per sumur-hari.
3. Klaim: cara ukur yang operasional dan jujur. Bukan model baru, bukan siap pasang, bukan yang pertama.
4. Data: 2.228 instance, 1.119 real dari 40 sumur; uji hanya real, split per sumur.
5. Metode: EWMA, Random Forest, LSTM, GRU, di bawah satu protokol.
6. Tim: tiga mahasiswa geofisika, nyaman Python dan Jupyter, baru di PyTorch dan Git, GPU gratis Colab dan Kaggle.
7. Prioritas sampai 5 Jan: abstrak. Pekerjaan teknis dibatasi Sesi 0, walking skeleton, A0, B0, C0.
8. Setelah itu: toolkit yang bisa dipakai ulang harus jadi sebelum kasus final dirilis (sekitar 20 sampai 27 Jan).
9. Penilaian final (acuan 2026): presentasi 30, konten 40, tanya jawab 30; kemudahan menjalankan kode ikut penting.
10. Asumsi yang saya pakai karena belum dijawab: 10 jam per minggu per orang, nama tim belum ada.

## Keputusan untuk 11 isu dari prompt

| # | Isu | Keputusan | Di mana tertulis |
|---|---|---|---|
| 1 | Definisi lead time ambigu | Satu definisi: awal steady dikurangi awal episode alarm sah pertama. Dilengkapi detection delay dan fraksi transient (pembanding 12% Marins dkk.). Alarm sebelum transient = alarm palsu. Alarm setelah steady = terlewat. Alarm yang terbawa dari sebelum transient tidak dihitung deteksi | PROTOCOL bagian 6, ADR-0003, `tests/test_metrics.py` |
| 2 | EWMA tidak mengenali kelas | Dua tingkat hasil. Tingkat 1: deteksi kelas apa pun, semua metode. Tingkat 2: kelas tebakan tepat, hanya RF, LSTM, GRU | PROTOCOL bagian 6 |
| 3 | Window 60 sampai 300 detik terlalu pendek | Dua skala kausal: 180 detik pada 1 Hz ditambah 360 ringkasan per menit (6 jam). Window 60, 120, 300 detik jadi ablation | Spesifikasi arsitektur bagian 1, `windows/multiscale.py` |
| 4 | Kolom state adalah anotasi ahli | Tiga varian: none, sensor (hasil utama), oracle (batas atas). Temuan audit: 24,3% waktu transient berstatus state bukan 0, jadi oracle bisa menahan alarm benar | PROTOCOL bagian 8 |
| 5 | Kelas langka di sedikit sumur | Metrik per kelas dihitung pada gabungan prediksi out-of-fold, bukan rata-rata per fold. Bootstrap per sumur. Label indikatif untuk kelas dengan kurang dari 5 kejadian atau kurang dari 3 sumur | PROTOCOL bagian 3.4 dan 9 |
| 6 | Normal hanya dari 9 sumur | Penyebut alarm palsu 145,0 sumur-hari: 116,0 dari folder normal, 29,0 dari periode normal di instance kejadian. Asal ditulis | PROTOCOL bagian 2 |
| 7 | Satu anggaran terlalu longgar | Tiga anggaran (0,5; 1; 2) ditambah kurva penuh, ditambah batas beban alarm 5% waktu normal | PROTOCOL bagian 7 |
| 8 | Simulasi tidak boleh masuk uji | Tidak pernah di validasi atau uji. Hasil utama dilatih real saja. Real ditambah simulasi jadi ablation. Alasan dari audit: transient kelas 8 simulasi median 4,8 jam, real 63 jam | PROTOCOL bagian 2 dan 10 |
| 9 | Peran GRU lemah | GRU dipertahankan sebagai pembanding dari backbone yang sama, dipegang A. Tidak ditambah TCN. Peran ditulis "parameter lebih sedikit, hasil setara atau tidak", karena pengukuran awal menunjukkan GRU tidak lebih cepat di CPU | ADR-0007, tugas G3 |
| 10 | Fakta belum terverifikasi | Konfigurasi Maharsi dkk. sudah terverifikasi dari PDF. Bronstad t1 dan t3, kriteria 2027, jadwal, format final masih terbuka dan masuk log verifikasi | `docs/verification_log.md` |
| 11 | Kasus final bisa berbeda | Empat komponen bebas dari 3W. Rapat pemetaan 48 jam setelah rilis. Gerbang lanjutan sesudah rilis | `docs/final_case_fallback.md`, tugas L0 |

## Isu tambahan yang ditemukan

| # | Isu | Bukti | Keputusan |
|---|---|---|---|
| 12 | Hanya 48 kejadian real punya awal transient dan awal steady | audit: K1 4, K2 11, K5 7, K6 6, K7 5, K8 12, K9 3 | Lead time untuk 48 kejadian; detection delay untuk 107; ditulis terang di abstrak dan slide |
| 13 | 59 kejadian berakhir sebelum steady | audit | Peran `censored`: hanya detection delay |
| 14 | Kelas 3 dan 4 tidak punya periode normal di rekaman | audit: 375 instance berpola tanpa label lalu kejadian | Dilaporkan terpisah; normalisasi acuan awal diuji lewat ablation |
| 15 | 43 instance kelas 9 tanpa label kejadian | audit | Dikeluarkan dari hasil utama, uji sensitivitas |
| 16 | Selisih durasi transient kelas 8 | audit: 63,0 jam (n = 14) vs 48,4 jam (n = 12 yang mencapai steady) | Keduanya benar. Plafon lead time memakai 48,4 jam. Durasi steady 137 menit (n = 12), bukan 116 |
| 17 | Alarm yang menyala terus tampak sempurna bila hanya menghitung episode | uji asap EWMA: beban 64 sampai 100% | Aturan alarm terbawa dan batas beban alarm 5% |
| 18 | Window tidak bisa disimpan semuanya | 3,29 juta window x 158 kB | `iter_windows` dan `LazyWindowDataset` |
| 19 | Selisih 40 vs 42 sumur | nama file berjalan sampai WELL-00042, nomor 17 dan 18 tidak ada | Pakai 40; dijelaskan di tanya jawab |
| 20 | Beban jam melebihi kapasitas | 118 sampai 131 jam per orang vs sekitar 93 jam pada 10 jam per minggu | Daftar potong berurutan disepakati di depan |

## Hal yang masih kurang atau berisiko

- Kapasitas jam masih asumsi. Bila nyatanya di bawah 10 jam per minggu, potong sesuai urutan di rencana induk sebelum mulai M3.
- Waktu pelatihan di GPU gratis belum diukur. Jangan menjanjikan jumlah ablation sebelum tugas C2 selesai.
- EWMA versi awal belum memenuhi anggaran pada subset dev. Ini bukan kegagalan proyek, tetapi B1 harus dikerjakan lebih dulu dari B2.
- Jadwal setelah penyisihan belum dikonfirmasi panitia.

## Langkah berikutnya

1. Sesi 0 pada 26 Des: jalankan tugas S0.
2. 27 Des: kirim enam pertanyaan ke panitia (S2), unduh template abstrak.
3. Tiap peran mulai dari tugas nol (A0, B0, C0) tanpa menunggu siapa pun.
