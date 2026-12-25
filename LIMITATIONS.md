# Keterbatasan

Ringkasan 5 baris:
1. Data real berasal dari 40 sumur lepas pantai satu operator. Tidak ada dasar untuk mengklaim hasil berlaku di lapangan lain.
2. Lead time hanya terdefinisi pada 48 kejadian real; beberapa kelas hanya punya 3 sampai 6 kejadian.
3. Label awal transient dan steady adalah anotasi ahli, jadi ada ketidakpastian yang tidak kami ukur.
4. Saringan operasi berbasis sensor adalah pendekatan; informasi operasi yang sebenarnya dimiliki operator tidak ada di data.
5. Tidak ada uji daring. Semua hasil adalah putar ulang data historis.

## Rinci

| Hal | Akibat | Yang kami lakukan |
|---|---|---|
| 48 kejadian `lead_time`, 59 kejadian tersensor kanan | interval lebar, kelas 1, 6, 9 hanya indikatif | bootstrap per sumur, n ditulis di tiap angka |
| Kelas 3 dan 4 tanpa awal kejadian di rekaman | lead time tidak bisa dihitung | dilaporkan terpisah sebagai terdeteksi atau tidak |
| 43 instance kelas 9 tanpa label kejadian | tidak jelas normal atau kejadian | dikeluarkan dari hasil utama, uji sensitivitas |
| Sumur-hari normal 145,0, 116,0 di antaranya dari 9 sumur | alarm palsu didominasi sedikit sumur | asal tiap angka ditulis, bootstrap per sumur |
| Sejam pertama tiap instance tanpa label, dipakai sebagai acuan normalisasi | keliru bila sejam itu tidak normal | ablation normalisasi global |
| Tujuh sensor hampir selalu kosong, P-PDG konstan di 58% instance | model bergantung pada sedikit sensor | indikator missing dan frozen, uji ketahanan |
| Simulasi punya skala waktu berbeda (transient kelas 8: median 4,8 jam vs 63 jam real) | bisa mengajari model skala waktu yang salah | simulasi tidak dipakai di hasil utama, hanya ablation |
| Frekuensi kejadian di 3W dipilih, bukan frekuensi lapangan | tidak bisa menghitung penghematan biaya nyata | kalkulator nilai hanya parametrik dengan asumsi berlabel |
| Semua instance uji berupa potongan rekaman | alarm palsu per hari dihitung dari potongan beberapa jam | dilaporkan sebagai per sumur-hari berlabel normal |

## Yang tidak kami klaim
Model lebih baik dari semua riset sebelumnya. Siap dipasang. Berlaku untuk sumur di Indonesia. Penghematan biaya dalam rupiah. Yang pertama mengukur lead time pada 3W.

## Langkah berikutnya
Perbarui tabel ini setelah `results-v1`: tambahkan keterbatasan yang baru terlihat dari hasil.
