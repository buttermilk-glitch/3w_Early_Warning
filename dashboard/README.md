# dashboard (FASE LANJUTAN, belum dikerjakan)

Spesifikasi versi minimum, dikerjakan hanya setelah gerbang L0 terbuka.

- Satu halaman (Streamlit). Masukan: satu file prediksi `results/predictions/*.parquet` dan satu instance uji.
- Tidak menjalankan model. Hanya membaca prediksi tersimpan.
- Tampilan: 3 sensor utama terhadap waktu, `p_event`, status alarm, kelas tebakan, pita label ahli, garis awal transient dan steady, angka lead time.
- Kontrol: tombol putar, kecepatan, pemilih anggaran alarm palsu (0,5; 1; 2).
- Tidak mengubah apa pun di `src/ewa`.
- Selesai bila: jalan dari clone bersih dengan satu perintah, dan ada rekaman layar 60 detik sebagai cadangan.

Versi penuh: pemilih instance, perbandingan empat metode berdampingan.
