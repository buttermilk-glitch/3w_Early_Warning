# Kerangka slide dan naskah

Durasi total 10 menit 40 detik (asumsi 10 sampai 11 menit; sesuaikan dengan aturan 2027).

| # | Judul | Pembicara | Detik | Butir | Catatan pembicara |
|---|---|---|---|---|---|
| 1 | How Early, At What Cost? | A | 30 | Event-level evaluation of early warnings for undesirable well events; Chamber 2: Predictive Asset Integrity, Automated Inspection & Safety Management; [Team name], tanpa identitas universitas | Buka dengan satu kalimat: alarm yang benar tetapi terlambat tidak berguna; alarm yang sering palsu tidak dipercaya. |
| 2 | The operator's two questions | A | 50 | How many minutes of warning before the event is fully developed?; How often does the alarm ring when nothing is wrong?; Window accuracy and F1 answer neither | Tunjukkan garis waktu satu sumur: normal, transient, steady. Tandai tempat alarm masih berguna. |
| 3 | What the literature measured | C | 50 | Marins et al. 2021: 94% accuracy, detection at 12% of the transient (relative); Maharsi et al. 2025: LSTM F1 0.92, 300 samples, stratified 60/40 split; Gap we address: absolute minutes, false alarms per well-day, wells held out | Kalimat aman: in the literature we reviewed. Jangan bilang first. |
| 4 | Data: Petrobras 3W 2.0.0, audited | A | 60 | 2,228 instances; 1,119 real from 40 wells; Only 48 real events have both transient and steady-state onsets; 59 events are right-censored; classes 3 and 4 have no onset in the record; 145 well-days of labelled normal operation | Semua angka dari scripts/run_audit.py. Ini slide kejujuran: jumlah kejadian kecil dan kami mengatakannya di depan. |
| 5 | Protocol | A | 60 | Grouped 5-fold by well; thresholds chosen on validation wells, then frozen; Lead time = steady onset minus first valid alarm, in minutes; False alarms per well-day under budgets 0.5, 1, 2; alarm burden capped at 5%; Well-level bootstrap intervals; n events and n wells on every number | Tampilkan diagram alur protokol. Sebut aturan emas: protokol tidak diubah setelah melihat hasil uji. |
| 6 | Four methods, one protocol | B | 50 | EWMA control chart: do we need ML at all?; Random Forest on window statistics: the classical baseline; LSTM and GRU: one causal multi-scale backbone, one switch | Empat keluarga berbeda supaya hasilnya peta trade-off, bukan lomba satu angka. |
| 7 | Causal multi-scale backbone | C | 60 | Short branch: last 180 s at 1 Hz; long branch: last 6 h as per-minute summaries; Missing and frozen indicators per sensor; sensor dropout in training; Heads: event, class, phase, time to steady state; LSTM 127,761 parameters; GRU 102,801 | Tampilkan diagram arsitektur. Jelaskan kenapa window 3 menit tidak cukup untuk hidrat 48 jam. |
| 8 | From scores to alarms | B | 50 | Persistence over k consecutive outputs; episodes merged within 10 minutes; Routine-operation filter from valve and choke signals; Expert-annotated state used only as an upper bound | Sebut temuan audit: 24% waktu transient berstatus state bukan Open, jadi saringan state bisa menahan alarm benar. |
| 9 | Main result: warning time versus false alarms | B | 80 | ISI DARI results-v1: kurva per metode untuk dua kelas; ISI: tabel median lead time pada tiga anggaran, dengan n kejadian dan interval; ISI: satu kalimat temuan utama | Jangan menampilkan angka yang tidak ada di results/main_table.csv. |
| 10 | Ablations and robustness | C | 60 | ISI: single-scale versus multi-scale; ISI: well-wise versus random split (size of the leak); ISI: key sensor missing or frozen | Pilih tiga ablation yang paling menjawab pertanyaan juri. |
| 11 | Limitations | A | 50 | Few events: several classes are indicative only; One operator, 40 wells: no claim beyond this dataset; Replay of historical data: not a field trial; No real cost savings claimed; value calculator is parametric | Slide ini menaikkan kepercayaan juri. Jangan dilewati. |
| 12 | Reusable toolkit and next steps | B | 40 | Open-source: clone, make setup, make test, make skeleton; Protocol and code reusable on other multivariate well time series; Next: shadow test on field data with the operator's own labels | Tutup dengan cara menjalankan. Sebut lisensi data CC BY 4.0. |

Waktu bicara: A 250 detik, B 220 detik, C 170 detik.

Pitch 30 detik: Most well-event detectors are graded on window accuracy. Operators need two other numbers: minutes of warning and false alarms per day. We measure both on wells the model has never seen, for four methods, and publish the protocol and code.

Pitch 2 menit: pakai naskah `docs/video_script.md`.
