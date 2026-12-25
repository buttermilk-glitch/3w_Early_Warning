# Model card (kerangka, diisi C setelah results-v1)

Ringkasan 5 baris:
1. Model: backbone sekuens multi-skala, sel LSTM atau GRU (`src/ewa/models/backbone.py`).
2. Tujuan: memberi skor ada kejadian, kelas kejadian, fase, dan perkiraan menit menuju steady, tiap 10 detik.
3. Data latih: instance real 3W 2.0.0 dari sumur di luar fold uji.
4. Dinilai dengan `PROTOCOL.md`: lead time dan alarm palsu per sumur-hari.
5. Bukan untuk dipakai mengambil keputusan operasi tanpa validasi di lapangan tujuan.

| Butir | Isi |
|---|---|
| Masukan | 180 detik x 60 kanal dan 360 menit x 80 kanal (20 sensor) |
| Keluaran | p_event, p_class (10), fase (3), log menit menuju steady |
| Jumlah parameter | LSTM 127.761, GRU 102.801 (hidden 64) `[dihitung kode: scripts/bench_model.py]` |
| Latensi | diisi dari results/efficiency.csv (tugas G3) |
| Data latih, validasi, uji | diisi: jumlah instance dan sumur per fold |
| Hasil utama | diisi dari results/main_table.csv |
| Kalibrasi | temperature scaling di validasi, suhu per fold |
| Kegagalan yang diketahui | diisi: kelas dan kondisi sensor tempat model gagal |
| Pertimbangan etis | alarm palsu membebani operator; kejadian terlewat berisiko keselamatan; keduanya dilaporkan |

## Langkah berikutnya
C mengisi baris kosong dari file di `results/` lewat skrip, lalu A mereview.
