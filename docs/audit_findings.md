# Temuan audit data (25 Des 2026)

Ringkasan 5 baris:
1. Semua angka di sini `[dihitung kode]` dari 2.228 file Parquet 3W 2.0.0 (commit `ecf94f6`), lewat `scripts/run_audit.py`.
2. Hanya **48** kejadian real yang punya awal transient dan awal steady; 59 lainnya berakhir sebelum steady.
3. Selisih durasi transient kelas 8 (63 jam vs 48 jam) terjelaskan: 14 instance vs 12 yang mencapai steady.
4. Kelas 3 dan 4 tidak punya periode normal di dalam rekaman; 43 dari 57 instance kelas 9 tidak punya label kejadian sama sekali.
5. Temuan ini mengubah protokol: lihat kolom "akibat".

| # | Temuan | Angka | Akibat pada rencana |
|---|---|---|---|
| 1 | Sumur real unik dari nama file | 40. Nama berjalan dari WELL-00001 sampai WELL-00042, nomor 00017 dan 00018 tidak ada | Menjelaskan selisih 40 vs 42 di README. Split memakai 40 sumur |
| 2 | Awal tiap instance real tanpa label | tepat 3.600 detik di 1.119 instance | Dipakai sebagai acuan normalisasi dan pemanasan; alarm di bagian ini diatur khusus |
| 3 | Kejadian dengan transient dan steady | K1 4, K2 11, K5 7, K6 6, K7 5, K8 12, K9 3. Jumlah 48 | Lead time hanya untuk 48 kejadian ini |
| 4 | Transient tanpa steady (tersensor kanan) | K2 11, K5 4, K7 31, K8 2, K9 11. Jumlah 59 | Dipakai untuk detection delay, bukan lead time |
| 5 | Durasi transient kelas 8 | semua 14 instance: median 63,0 jam (3.781 menit). 12 yang mencapai steady: median 48,4 jam | Dua angka sama-sama benar, populasinya berbeda. Untuk plafon lead time pakai 48,4 jam |
| 6 | Durasi steady kelas 8 | median 137 menit pada 12 instance; 116 menit bila dua instance tanpa steady dihitung nol | Dokumen lama menulis 116 menit; perbaiki jadi 137 menit (n = 12) |
| 7 | Kelas 3 dan 4 | 375 instance, semuanya berpola tanpa label lalu langsung label kejadian | Tidak ada awal kejadian. Dilaporkan sebagai terdeteksi atau tidak |
| 8 | Kelas 9 tanpa label kejadian | 43 dari 57 instance berpola tanpa label lalu normal saja | Dikeluarkan dari hasil utama (23,7 sumur-hari) |
| 9 | Sumur-hari berlabel normal | 116,0 (folder kelas 0, 9 sumur) + 29,0 (di instance kejadian) = 145,0 | Penyebut alarm palsu. Pada anggaran 0,5 per hari berarti sekitar 72 alarm palsu di seluruh uji |
| 10 | Plafon lead time (median, menit) | K6 12,3; K2 85,8; K9 103,4; K5 153,0; K1 163,6; K7 720,4; K8 2.902,5 | Lead time dilaporkan per kelas. Kelas 6 butuh deteksi dalam hitungan menit |
| 11 | Riwayat normal sebelum kejadian (median, menit) | K2 59; K6 69; K5 125; K9 303; K7 388; K1 726; K8 835 | Cabang panjang 6 jam sering hanya terisi sebagian; mask wajib |
| 12 | Sensor kosong | 4 sensor kosong di 100% instance real, 3 lagi di lebih dari 98,7% | 7 sensor dibuang dari daftar v0 |
| 13 | Sensor konstan sepanjang instance | P-PDG di 58,3% instance, T-PDG di 29,7% | Indikator frozen wajib; P-PDG tidak bisa jadi sensor andalan |
| 14 | Kolom state | 99,4% waktu normal berstatus 0 (Open); 24,3% waktu transient berstatus bukan 0 | Saringan oracle hanya menyentuh 0,6% waktu normal dan bisa menahan alarm benar |
| 15 | Simulasi vs real, transient kelas 8 | simulasi median 4,81 jam, real 63,0 jam | Simulasi tidak dipakai di hasil utama |
| 16 | Kelas tanpa simulasi | kelas 0, 4, 7 | Ablation simulasi tidak menyentuh scaling |

## Temuan dari uji asap (bukan hasil)
- EWMA v0 dengan acuan sejam pertama yang dibekukan menyala 64 sampai 100% waktu normal pada 10 instance dev, sehingga tidak ada ambang yang memenuhi anggaran. Ini pekerjaan pertama B1.
- Satu window berukuran sekitar 158 kB; 3,29 juta window real pada langkah 10 detik tidak mungkin disimpan. Karena itu ada `iter_windows` dan `LazyWindowDataset`.
- Pada CPU 2 thread (torch 2.16), GRU 102.801 parameter berjalan lebih lambat dari LSTM 127.761 parameter (median 13,5 ms vs 3,9 ms per window). Klaim "GRU lebih ringan untuk real-time" harus diukur ulang di G3.

## Langkah berikutnya
A menjalankan ulang audit di mesinnya (A0) dan memastikan `git diff results/` kosong.
