# Daftar periksa pengumpulan dan kerahasiaan

Ringkasan 5 baris:
1. Dua tenggat: abstrak 5 Jan (target kirim 4 Jan) dan produk final 27 Feb (target kirim 26 Feb).
2. Tiap daftar diperiksa dua orang berbeda.
3. Identitas universitas tidak boleh muncul di berkas lomba, termasuk di properti file.
4. Booklet kasus tidak masuk repo, Drive publik, atau chat publik.
5. Simpan bukti kirim.

## Tenggat 1: abstrak (kirim 4 Jan 2027)

- [ ] Template resmi dipakai, format tidak diubah
- [ ] Bahasa Inggris, dalam batas kata atau halaman
- [ ] Chamber 2 tertulis
- [ ] Tidak ada nama universitas, logo, email kampus, kota kampus
- [ ] Properti PDF bersih (Author, Title, Company)
- [ ] Nama file `Hackathon_IPFEST2027_Abstract_[Team Name].pdf`
- [ ] Semua angka cocok dengan `results/audit_summary.md`
- [ ] Tidak ada klaim terlarang
- [ ] Dibaca satu orang luar tim
- [ ] Terkirim lewat situs resmi, bukti tersimpan

## Tenggat 2: produk final (kirim 26 Feb 2027; format menunggu jawaban panitia)

- [ ] Clone bersih menjalankan lima perintah README
- [ ] Zip dibuat `make release`: tanpa data mentah, tanpa `.git`, tanpa checkpoint besar
- [ ] `grep -rniE "universitas|university|institut"` pada isi zip: kosong
- [ ] NOTICE memuat atribusi CC BY 4.0 data 3W
- [ ] Slide: 12 slide, tiap angka ada di `results/main_table.csv`
- [ ] Video: durasi dalam batas, memuat instruksi menjalankan, tanpa identitas
- [ ] Nama berkas sesuai aturan 2027
- [ ] Terkirim, bukti tersimpan

## Kerahasiaan (tiap kali sebelum push atau membagikan tautan)

- [ ] Booklet kasus tidak ada di repo (`.gitignore` memuat `*booklet*`)
- [ ] Hub `00_BACA_DULU.html` tidak ada di repo
- [ ] Repo privat sampai panitia menjawab boleh publik
- [ ] GitHub Pages mati (halaman Pages dari repo publik bisa dibuka siapa saja)
- [ ] Tidak ada kredensial Kaggle atau Drive di repo

## Hari final (18 sampai 20 Mar, Bandung)

- [ ] Slide PPTX dan PDF di dua laptop dan satu flashdisk
- [ ] Video dan rekaman demo luring
- [ ] Repo ter-clone luring, `make test` hijau tanpa internet
- [ ] Kartu ringkas tercetak
- [ ] Tiket Surabaya ke Bandung dan penginapan (acuan biaya finalis 2026: sekitar Rp450.000 sampai Rp650.000 per orang, belum termasuk perjalanan)
