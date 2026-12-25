# Log verifikasi fakta

Ringkasan 5 baris:
1. Tiga status: `terverifikasi` (ada sumber yang dibuka), `dihitung kode` (ada skrip), `asumsi` (belum ada bukti).
2. Tidak ada butir berstatus `asumsi` yang boleh masuk abstrak atau slide sebagai fakta.
3. Diverifikasi 25 Des 2026 lewat penelusuran web dan pembacaan PDF makalah.
4. Enam butir masih terbuka dan harus ditanyakan ke panitia (tugas S2).
5. Perbarui tabel ini tiap kali ada jawaban baru, dengan tanggal.

| # | Pernyataan | Status | Sumber atau catatan |
|---|---|---|---|
| 1 | Marins dkk. (2021): akurasi 94% pada kejadian real, deteksi rata-rata pada 12% periode transient | terverifikasi | abstrak di NTNU Open, handle 11250/2773987 |
| 2 | Maharsi dkk. (2025): satu lapis LSTM 50 unit, dropout 0,2, biner | terverifikasi | PDF SCOG 48(4), DOI 10.29017/scog.v48i4.1819 |
| 3 | Maharsi dkk.: 4 fitur (P-TPT, T-TPT, P-MON-CKP, T-JUS-CKP), window 60/120/180 detik, terbaik 120 | terverifikasi | PDF yang sama |
| 4 | Maharsi dkk.: F1 LSTM 0,92, RNN 0,91, GRU 0,90 | terverifikasi | PDF yang sama |
| 5 | Maharsi dkk.: 300 sampel, split 60/40 berstrata, bukan per sumur; kelas 3, 4, 8 dikeluarkan | terverifikasi | PDF yang sama. Catatan: makalah itu memakai dataset versi 1.984 instance |
| 6 | Maharsi dkk.: epoch, batch, learning rate | tidak disebut di makalah | jangan mengarang nilainya |
| 7 | 3W 2.0.0: 2.228 instance (1.119 real, 1.089 simulasi, 20 hand-drawn), CC BY 4.0 | terverifikasi + dihitung kode | arXiv:2507.01048 Tabel 6; hitungan file sama |
| 8 | 3W 2.0.0: 42 sumur real | terverifikasi (klaim makalah); 40 dari nama file (dihitung kode) | nomor 00017 dan 00018 tidak ada di nama file |
| 9 | Kode state: 0 Open, 1 Shut-In, 2 Flushing Diesel, 3 Flushing Gas, 4 Bullheading, 5 Closed With Diesel, 6 Closed With Gas, 7 Restart, 8 Depressurization | terverifikasi | arXiv:2507.01048 Tabel 5 |
| 10 | Kelas 3 dan 4 tanpa transient | terverifikasi + dihitung kode | dataset.ini `TRANSIENT = False` |
| 11 | Makalah dataset terbit di Scientific Data 13, artikel 949, DOI 10.1038/s41597-026-07225-z | **belum terverifikasi** | halaman DOI tidak bisa dibuka saat pengecekan. Buka manual sebelum dikutip; arXiv:2507.01048 aman dikutip |
| 12 | Bronstad dkk. (2021): random forest, 3W, SENSORDEVICES 2021 | terverifikasi (keberadaan makalah) | arsip USN, handle 11250/3022500 |
| 13 | Bronstad dkk.: definisi waktu deteksi t1 dan waktu tersisa t3, akurasi sekitar 90% | **belum terverifikasi** | arsip sudah pindah ke nva.sikt.no; baca PDF-nya (tugas S3) |
| 14 | Turan dan Jaschke (2021): decision tree multikelas pada fase transient | terverifikasi (isi abstrak) | pracetak penulis. Angka F1 0,85 belum dicek |
| 15 | Fernandes Jr. dkk. (2024): pembanding one-class, LOF terbaik, DOI 10.1007/s13202-023-01710-6 | terverifikasi (keberadaan dan topik) | angka F1 91,5% dan 87,0% belum dicek di PDF |
| 16 | Situs resmi IPFEST 2027 ada di ipfest2027.com | terverifikasi | halaman kompetisi lain terbuka; halaman hackathon tidak bisa dibuka saat pengecekan |
| 17 | Tenggat abstrak hackathon 5 Jan 2027 23.59 WIB | dari booklet (dibaca tim); **konfirmasi panitia** | Halaman kompetisi lain di situs resmi konsisten dengan 5 Jan sebagai batas penyisihan. Satu situs pihak ketiga (halokampus) menulis 20 Jan. Pegang 5 Jan |
| 18 | Pengumuman finalis 20 Jan, rilis kasus final 20 sampai 27 Jan, pengumpulan final 27 Feb, technical meeting 18 Mar, final 19 Mar | asumsi yang didukung sebagian | Urutan tanggal di halaman kompetisi lain cocok dengan pemetaan ini bila tanggal dibaca sebagai milik label sesudahnya. Bila dibaca sebaliknya, semuanya bergeser satu langkah. **Wajib ditanyakan** |
| 19 | Kriteria dan bobot penilaian 2027 | asumsi | angka 2026: penyisihan Delivery 20, Content 80; final Presentasi 30, Konten 40, Tanya jawab 30 |
| 20 | Bobot tanya jawab 30% (bukan 35%) | asumsi | surat undangan 2026 menulis 30%; dokumen tim menulis 35% |
| 21 | Format produk final 2027 (zip kode, presentasi, video maksimal 2 menit) | asumsi | aturan 2026 |
| 22 | Juara hackathon 2026 adalah tim tiga mahasiswa dengan solusi AI untuk industri migas | terverifikasi | berita itb.ac.id. Rincian "evaluasi ekonomi stokastik" belum dicek |
| 23 | Ada repo GitHub publik yang sudah mengukur lead time dan alarm palsu per sumur-hari pada 3W | belum terverifikasi | cari dan catat tautannya (tugas S3) |
| 24 | Semua angka audit di PROTOCOL.md bagian 2 | dihitung kode | `scripts/run_audit.py`, `results/audit_summary.md` |
| 25 | Estimasi GPU-jam untuk lima fold | asumsi | diukur di tugas C2 |

## Enam pertanyaan untuk panitia (S2)
1. Apakah tenggat abstrak hackathon 5 Januari 2027 pukul 23.59 WIB?
2. Kapan pengumuman finalis dan kapan kasus final dirilis?
3. Kapan tenggat pengumpulan produk final?
4. Apa kriteria dan bobot penilaian penyisihan dan final tahun ini?
5. Apa format produk final (kode, presentasi, video) dan batas durasi video?
6. Apakah repo kode boleh publik sebelum final, dan apa peran mitra kasus dalam penjurian?

## Langkah berikutnya
DRI S2 mengirim enam pertanyaan pada 27 Des dan menyalin jawabannya ke tabel ini.
