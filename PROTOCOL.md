# PROTOCOL.md: protokol evaluasi peringatan dini pada 3W 2.0.0

**Status: DRAF v0.9.** Menjadi `protocol-v1` (tag Git) setelah disetujui ketiga anggota di milestone A2.
Setelah dikunci, perubahan hanya lewat PR yang disetujui bertiga dan dicatat di `docs/decisions/`.
**Aturan emas: protokol tidak diubah setelah ada yang melihat hasil fold uji.**

Ringkasan 5 baris:
1. Yang dinilai adalah alarm, bukan label per window: seberapa awal alarm berbunyi dan berapa alarm palsu per sumur-hari.
2. Uji hanya pada data real, split per sumur (satu sumur hanya di satu fold), ambang dipilih di sumur validasi.
3. Lead time hanya bisa dihitung pada **48 kejadian real** yang mencapai steady. Detection delay bisa dihitung pada 107 kejadian.
4. Tiga anggaran alarm palsu (0,5; 1; 2 per sumur-hari) ditambah batas beban alarm 5% waktu normal.
5. Setiap angka dilaporkan dengan jumlah kejadian, jumlah sumur, dan interval bootstrap per sumur.

Label sumber: `[dihitung kode]` = keluaran `scripts/run_audit.py` pada commit 3W `ecf94f6` (22 Des 2026), tersimpan di `results/audit_summary.md`.

## 1. Pertanyaan dan klaim

Pertanyaan: pada sumur yang belum pernah dilihat model, berapa menit sebelum fase steady sebuah alarm berbunyi, dengan anggaran alarm palsu yang tetap?

Boleh diklaim: perbandingan empat metode (EWMA, Random Forest, LSTM, GRU) di bawah protokol yang sama. Tidak diklaim: model baru, siap pasang, berlaku untuk sumur lain, atau penghematan biaya nyata.

## 2. Data dan peran tiap instance

Satu instance = satu file Parquet, 1 Hz, tanpa lubang timestamp pada data real `[dihitung kode]`. Semua instance real diawali tepat 3.600 detik tanpa label `[dihitung kode]`.

Peran instance ditentukan dari kolom `class` (kode: `ewa.data.audit.event_role`):

| Peran | Syarat | Dipakai untuk |
|---|---|---|
| `lead_time` | ada transient dan steady | lead time, detection delay, alarm palsu pada bagian normal |
| `censored` | ada transient, rekaman berakhir sebelum steady | detection delay, alarm palsu. Tidak ada lead time |
| `no_onset` | kelas 3 dan 4: seluruh rekaman berlabel kejadian | terdeteksi atau tidak, waktu alarm pertama. Dilaporkan terpisah |
| `normal` | folder kelas 0 | alarm palsu |
| `unlabeled_event` | folder kelas kejadian tetapi semua label normal | **dikeluarkan dari hasil utama**, dipakai di analisis sensitivitas |

Jumlah pada data real `[dihitung kode]`:

| Kelas | Instance | Sumur | lead_time | censored | no_onset | unlabeled_event | Plafon lead time, median (menit) |
|---|---|---|---|---|---|---|---|
| 0 Normal | 594 | 9 | | | | | |
| 1 BSW | 4 | 3 | 4 | 0 | | | 163,6 |
| 2 DHSV | 22 | 7 | 11 | 11 | | | 85,8 |
| 3 Severe slugging | 32 | 2 | | | 32 | | tidak ada |
| 4 Flow instability | 343 | 7 | | | 343 | | tidak ada |
| 5 Productivity loss | 11 | 3 | 7 | 4 | | | 153,0 |
| 6 Restriction PCK | 6 | 2 | 6 | 0 | | | 12,3 |
| 7 Scaling PCK | 36 | 6 | 5 | 31 | | | 720,4 |
| 8 Hydrate produksi | 14 | 9 | 12 | 2 | | | 2.902,5 |
| 9 Hydrate servis | 57 | 15 | 3 | 11 | | 43 | 103,4 |
| **Jumlah** | 1.119 | 40 | **48** | **59** | 375 | 43 | |

Plafon lead time = durasi transient, yaitu lead time bila alarm berbunyi tepat di detik pertama transient.

Sumur-hari berlabel normal untuk hasil utama: 116,0 dari folder kelas 0 (9 sumur) ditambah 29,0 dari periode normal di dalam instance kejadian, jumlah **145,0 sumur-hari** `[dihitung kode]`. Sebanyak 23,7 sumur-hari dari instance `unlabeled_event` tidak dihitung, karena foldernya menyatakan ada kejadian tetapi labelnya tidak menunjukkan kapan.

Simulasi dan hand-drawn tidak pernah masuk validasi atau uji. Hasil utama dilatih dengan data real saja; pemakaian simulasi untuk training diuji lewat ablation (bagian 10).

## 3. Split

3.1 Grouped 5-fold menurut nama sumur (40 sumur). Fold dibuat `ewa.splits.grouped.make_grouped_folds` dengan seed tercatat, menyeimbangkan jumlah kejadian per kelas, kejadian `lead_time`, instance `no_onset`, dan sumur-hari normal.

3.2 Nested ringan: untuk tiap fold uji, sumur sisanya dibagi 3 fold dalam; satu fold dalam menjadi validasi (early stopping, kalibrasi, pemilihan theta dan k), dua lainnya training. Fold uji tidak dipakai untuk memilih apa pun.

3.3 Instance `unlabeled_event` dibuang dari training, validasi, dan uji pada hasil utama.

3.4 Fold tanpa kelas tertentu (pasti terjadi: kelas 6 hanya di 2 sumur, kelas 1 dan 5 di 3 sumur): metrik per kelas **tidak** dihitung per fold lalu dirata-rata. Prediksi out-of-fold dari kelima fold digabung (tiap instance dinilai tepat satu kali, dengan ambang dari validasi fold-nya), lalu metrik dihitung pada gabungan itu.

3.5 Kandidat split ada di `results/split_candidate_v0.csv`. Split resmi dibekukan di A2 dan tidak diganti setelah hasil uji terlihat.

## 4. Masukan model (semua kausal)

4.1 Imputasi hanya forward fill. Nilai sebelum pengamatan pertama diisi 0 dengan indikator missing = 1.

4.2 Daftar sensor dipilih dari fold training saja. Versi awal: 20 sensor (`ewa.contracts.SENSORS_V0`); tujuh sensor dibuang karena kosong di paling sedikit 98,7% instance real `[dihitung kode]`.

4.3 Normalisasi: pusat = median berjalan sensor itu selama 3.600 detik pertama instance (dibekukan sesudahnya), skala = IQR nilai terpusat pada periode normal di fold training. Ini mengandaikan sejam pertama rekaman bisa dipakai sebagai acuan; untuk kelas 3 dan 4 andaian itu salah (seluruh rekaman sudah dalam kejadian), jadi normalisasi `global` diuji sebagai ablation.

4.4 Dua skala waktu: 180 detik terakhir pada 1 Hz (nilai, indikator missing, indikator frozen 600 detik), dan 360 ringkasan per menit terakhir (mean, std, kemiringan, fraksi missing). Menit yang belum ada riwayatnya diberi mask.

4.5 Model mengeluarkan satu prediksi tiap 10 detik, mulai detik ke-180 instance.

## 5. Dari prediksi ke alarm

Format prediksi dan episode ada di `docs/INTERFACES.md`. Logika alarm sama untuk semua metode:

1. Alarm menyala pada keluaran ke-i bila `p_event >= theta` pada k keluaran terakhir berturut-turut.
2. Keluaran menyala yang berjarak paling jauh 600 detik digabung menjadi satu **episode**.
3. Waktu alarm = awal episode. Kelas tebakan episode = kelas kejadian (1 sampai 9) paling mungkin pada saat itu.

## 6. Definisi metrik dan kasus tepi

Notasi: `t_tr` awal transient, `t_st` awal steady, `t_a` awal episode. Kode: `ewa.metrics.events`, uji: `tests/test_metrics.py`.

| Ukuran | Definisi |
|---|---|
| Alarm sah | episode pertama dengan `t_tr <= t_a < t_st` (untuk `censored`: `t_tr <= t_a`) |
| Detection delay | `t_a - t_tr`, menit. Untuk `lead_time` dan `censored` |
| **Lead time** | `t_st - t_a`, menit. Hanya `lead_time` |
| Fraksi transient | `(t_a - t_tr) / (t_st - t_tr)`. Pembanding untuk angka 12% Marins dkk. (2021) |
| Tingkat deteksi | kejadian dengan alarm sah dibagi semua kejadian |
| Alarm palsu | episode yang mulai saat label normal, atau mulai di bagian tanpa label lalu masih menyala saat label normal |
| Alarm palsu per sumur-hari | jumlah alarm palsu dibagi jumlah hari berlabel normal yang dinilai |
| Beban alarm | porsi waktu berlabel normal dengan alarm menyala |

| Kasus tepi | Keputusan |
|---|---|
| Alarm mulai sebelum `t_tr` | alarm palsu, bukan deteksi |
| Alarm palsu masih menyala saat `t_tr` (`carried`) | tetap alarm palsu, kejadian **tidak** dihitung terdeteksi. Jumlahnya dilaporkan |
| Alarm baru mulai setelah `t_st` | kejadian terlewat (`late`) |
| Tidak ada alarm | kejadian terlewat. Lead time kejadian terlewat tidak diisi nol; median dihitung dari yang terdeteksi dan selalu ditampilkan bersama tingkat deteksi |
| Episode seluruhnya di bagian tanpa label | diabaikan |
| Alarm mulai di dalam transient atau steady | bukan alarm palsu |
| Kelas 3 dan 4 | hanya "terdeteksi atau tidak" dan menit sampai alarm pertama sejak label kejadian mulai. Bukan lead time |
| Toleransi label | hasil utama tanpa toleransi. Sensitivitas: alarm sampai 5 menit sebelum `t_tr` dihitung deteksi |

Dua tingkat hasil:
- **Tingkat 1 (utama, semua metode):** deteksi kelas apa pun. EWMA ikut di sini.
- **Tingkat 2 (sekunder, RF, LSTM, GRU):** alarm sah pertama yang kelas tebakannya sama dengan kelas kejadian (`cls_lead_min`).

## 7. Anggaran alarm palsu dan pemilihan ambang

Untuk tiap fold: kurva (theta, k) dihitung di sumur validasi, theta dari 0,05 sampai 0,95 dan k dari {1, 3, 6, 12}. Untuk tiap anggaran B dari {0,5; 1; 2} alarm palsu per sumur-hari, dipilih pasangan dengan tingkat deteksi tertinggi yang memenuhi alarm palsu <= B **dan** beban alarm <= 5%. Pasangan itu dibekukan lalu dipakai di sumur uji. Alarm palsu yang terjadi di sumur uji dilaporkan apa adanya, termasuk bila melebihi anggaran. Kurva penuh ikut dilaporkan.

## 8. Saringan alarm akibat operasi rutin

| Varian | Sumber informasi | Status |
|---|---|---|
| `none` | tidak ada | pembanding |
| `sensor` | perubahan `ESTADO-*` dan pergeseran `ABER-CKP/CKGL`; alarm ditahan 30 menit sesudahnya | **hasil utama** |
| `oracle` | kolom `state` bukan 0 (anotasi ahli) | batas atas, bukan hasil utama |

Catatan dari audit `[dihitung kode]`: pada data real, 99,4% waktu berlabel normal berstatus `state` 0 (Open), sedangkan 24,3% waktu transient berstatus bukan 0. Artinya saringan `oracle` paling banyak menyentuh 0,6% waktu normal dan justru bisa menahan alarm yang benar di fase transient. Pengaruhnya pada alarm palsu dan pada deteksi dilaporkan dua-duanya.

## 9. Pelaporan

- Setiap angka disertai jumlah kejadian dan jumlah sumur.
- Interval kepercayaan 95%: bootstrap yang mengambil ulang sumur (2.000 ulangan), `ewa.metrics.events.bootstrap_by_well`.
- Kelas dengan kurang dari 5 kejadian `lead_time` atau kurang dari 3 sumur (saat ini kelas 1, 6, 9; kelas 7 punya 5 kejadian di 4 sumur) diberi label **indikatif** dan tidak dipakai untuk menyimpulkan metode mana yang lebih baik.
- Lead time dilaporkan per kelas, tidak dirata-rata lintas kelas (skalanya dari 12 menit sampai 48 jam).
- Hasil subset dev tidak pernah dilaporkan.
- Semua tabel di `results/` dibuat skrip, tidak diketik manual.

## 10. Ablation yang didaftarkan sebelum melihat hasil

1. Satu skala (180 detik saja) vs multi-skala.
2. Window pendek 60, 120, 300 detik.
3. Dengan vs tanpa kepala multi-task.
4. Dengan vs tanpa kanal missing dan frozen.
5. Training real saja vs real ditambah simulasi (uji tetap real).
6. LSTM vs GRU dari backbone yang sama, termasuk jumlah parameter dan latensi.
7. Saringan: none, sensor, oracle.
8. Split per sumur vs split acak per instance (untuk menunjukkan besarnya kebocoran).
9. Normalisasi `instance` vs `global`.
10. Hasil utama vs hasil dengan instance `unlabeled_event` dihitung sebagai normal.

## 11. Hal yang dilarang

- Bidirectional RNN, normalisasi dengan statistik seluruh instance, imputasi yang melihat ke depan.
- Memilih hyperparameter, ambang, sensor, atau jumlah epoch dengan melihat fold uji.
- Oversampling sebelum split.
- Melaporkan angka tanpa jumlah kejadian dan jumlah sumur.

## Langkah berikutnya

1. Ketiga anggota membaca dokumen ini di Sesi 0 dan mencatat keberatan sebagai issue berlabel `protokol`.
2. A menjalankan ulang `scripts/run_audit.py` di mesinnya dan memastikan tabel bagian 2 sama.
3. A membekukan split resmi (A2), lalu memberi tag `protocol-v1`.
