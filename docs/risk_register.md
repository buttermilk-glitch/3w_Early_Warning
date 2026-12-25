# Risk register

| ID | Risiko | Kemungkinan | Dampak | Mitigasi | Pemilik |
|---|---|---|---|---|---|
| R1 | Kasus final berbeda dari 3W | Sedang | Tinggi | Toolkit (split per grup, window kausal, alarm, metrik) tidak bergantung pada nama sensor; rapat pemetaan dalam 48 jam setelah rilis; komponen khusus 3W ditunda | S |
| R2 | GPU gratis tidak cukup | Sedang | Tinggi | Ukur di C2 sebelum berkomitmen; tiga akun Kaggle bergantian; urutan pengurangan: window normal, hidden, jumlah seed, ablation | C |
| R3 | Kejadian real terlalu sedikit untuk kesimpulan (48 kejadian lead time) | Tinggi | Sedang | Interval bootstrap per sumur, label indikatif, detection delay pada 107 kejadian sebagai pendukung, jujur di slide | A |
| R4 | Demo gagal teknis saat final | Sedang | Sedang | Video cadangan, slide PDF, semua figur tertanam, tidak ada demo langsung yang butuh internet | B |
| R5 | Beban model dalam menumpuk di C | Tinggi | Tinggi | GRU dipegang A dengan kode yang sama; pair 60 menit; C7 dan C9 boleh dipotong | C |
| R6 | Tugas bersama tanpa penanggung jawab | Sedang | Tinggi | Satu DRI per tugas, bergilir, tertulis di tabel DRI; dicek tiap hari integrasi | S |
| R7 | Anggota sakit atau bentrok ujian | Sedang | Sedang | Tiap peran punya cadangan (A-B, B-C, C-A); semua bisa menjalankan pipa penuh; jadwal ujian dikumpulkan di Sesi 0 | S |
| R8 | Abstrak ditolak karena format atau identitas universitas | Rendah | Sangat tinggi | Daftar periksa format, periksa properti PDF, kirim 4 Jan, bukti kirim | S |
| R9 | EWMA tidak bisa memenuhi anggaran alarm palsu | Tinggi | Rendah | Itu hasil yang sah: dilaporkan 'tidak tercapai'; perbaikan dua kecepatan di B1 | B |
| R10 | Kebocoran data tak sengaja (ambang atau sensor dipilih di fold uji) | Sedang | Sangat tinggi | Ambang dibekukan lewat fungsi; uji tanpa-bocor; review silang; aturan emas protokol | A |
| R11 | Jadwal panitia berbeda dari pemetaan kita | Sedang | Tinggi | S2 menanyakan tertulis; kalender diperbarui hari itu juga; target internal selalu sehari lebih awal | S |
| R12 | Booklet rahasia atau identitas universitas bocor lewat repo publik | Rendah | Sangat tinggi | Repo privat sampai aturan jelas; hub tidak masuk repo; grep identitas sebelum tiap rilis | S |
| R13 | Normalisasi acuan sejam pertama keliru untuk kelas 3 dan 4 | Tinggi | Sedang | Ablation normalisasi global; kelas 3 dan 4 dilaporkan terpisah | A |
| R14 | Kapasitas jam kurang dari rencana | Tinggi | Sedang | Daftar potong berurutan sudah disepakati: B5, C9, C7, ablation 2, 3, 9, lalu G2 dipersempit | S |

Ditinjau tiap hari integrasi. Risiko baru ditambahkan lewat PR.
