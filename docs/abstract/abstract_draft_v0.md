# Abstract draft v0 (English). NOT FINAL: move into the official template, check the word limit.

**Working title:** How Early, At What Cost? Event-Level Evaluation of Early Warnings for Undesirable Well Events under a Fixed False-Alarm Budget

**Chamber:** 2, Predictive Asset Integrity, Automated Inspection & Safety Management

Offshore wells are monitored every second, yet most published detectors for undesirable well events are judged by window-level accuracy or F1. Those scores do not tell an operator the two things that decide whether an alarm is usable: how many minutes of warning it gives before the event reaches its steady state, and how often it rings when nothing is wrong. We propose an early-warning workflow whose main contribution is an honest, operational measurement protocol, not a new model.

Using the public Petrobras 3W Dataset 2.0.0, we evaluate alarms at event level on real instances only, with wells held out entirely between training and testing. An audit of the dataset shows why this matters: among 1,119 real instances from 40 wells, only 48 events contain both a labelled transient onset and a labelled steady-state onset, and median transient durations range from about 12 minutes for quick choke restrictions to about 48 hours for hydrates in the production line. We therefore report, per event type, (i) lead time in absolute minutes before steady-state onset, (ii) detection delay from transient onset, and (iii) false alarms per well-day of normal operation, with alarm thresholds selected on validation wells under fixed budgets of 0.5, 1 and 2 false alarms per well-day and well-level bootstrap confidence intervals.

Four detectors from different families are compared under the same protocol: an EWMA control chart, a Random Forest on window statistics, and LSTM and GRU networks that share one causal multi-scale backbone combining a short high-resolution window with hours-long trend summaries. All preprocessing is causal, missing and frozen sensors are passed to the models as explicit indicators, and alarms that follow routine operations are filtered using valve and choke signals available in real time, with the expert-annotated well state used only as an upper bound.

The expected outcome is a trade-off map that shows, for each event type, how much warning each method buys at a given alarm burden, together with a reusable open-source evaluation toolkit for multivariate well time series. We make no claim of field readiness; results are limited to the wells and events contained in the dataset.

**Keywords:** early warning, abnormal event management, lead time, false alarm rate, 3W dataset

---
Catatan untuk tim (hapus sebelum dipindah ke template):
- Sekitar 330 kata. Sesuaikan dengan batas kata template resmi; bila harus dipotong, potong paragraf 3 lebih dulu.
- Semua angka berasal dari `results/audit_summary.md` `[dihitung kode]`. Jalankan ulang audit (A0) sebelum mengirim.
- Tidak ada angka hasil model, karena memang belum ada. Jangan menambahkannya.
- Metode: EWMA, Random Forest, LSTM, GRU. Gradient Boosting dan TCN dari versi abstrak lama DIHAPUS (keputusan ADR-0006 dan ADR-0007).
- Tidak ada kata "first" atau "novel model".
- Nama tim belum diisi: nama file `Hackathon_IPFEST2027_Abstract_[Team Name].pdf`.
