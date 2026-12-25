# Rencana cadangan bila kasus final berbeda dari 3W

Ringkasan 5 baris:
1. Kasus final dirilis sekitar 20 sampai 27 Januari dan bisa berbeda dari 3W.
2. Empat komponen kita tidak bergantung pada 3W: split per grup, window kausal, logika alarm, metrik kejadian.
3. Dalam 48 jam setelah rilis: rapat pemetaan 90 menit memakai tabel di bawah.
4. Komponen khusus 3W (daftar sensor, peran instance, saringan katup) ditunda atau diganti.
5. Gerbang fase lanjutan baru dibuka setelah pemetaan selesai.

| Komponen | Yang diasumsikan | Bila kasus baru berbeda |
|---|---|---|
| `splits.grouped` | ada kolom grup (di 3W: sumur) | ganti kolom grup: mesin, lokasi, kampanye pengukuran |
| `preprocess.causal` | deret waktu teratur, sensor bisa kosong | atur `baseline_s`, daftar sensor |
| `windows.multiscale` | 1 Hz, dua skala | ubah `SHORT_LEN`, `LONG_LEN`, satuan ringkasan |
| `alarm.logic` | deret skor 0 sampai 1 | tidak berubah |
| `metrics.events` | ada garis waktu label dengan awal kejadian | tulis ulang `make_timeline` untuk format label baru |
| `models.backbone` | dua tensor masukan | ubah jumlah kanal; kepala kelas mengikuti jumlah kelas |
| `data.audit`, `contracts.SENSORS_V0` | khusus 3W | tulis ulang |

## Rapat pemetaan (90 menit)
1. (15 menit) Baca kasus bertiga. Tulis satu kalimat: apa yang diminta juri.
2. (20 menit) Isi kolom ketiga tabel untuk kasus itu.
3. (20 menit) Putuskan: tetap 3W, 3W ditambah data kasus, atau pindah penuh.
4. (20 menit) Jadwal ulang M3 dengan tenggat 27 Feb tetap. Tugas `boleh-dipotong` dipotong lebih dulu.
5. (15 menit) Catat di `docs/decisions/0009-kasus-final.md`.

## Langkah berikutnya
Sebelum 20 Jan: pastikan `make test` hijau dan tidak ada nama sensor 3W di luar `contracts.py` dan `data/`.
