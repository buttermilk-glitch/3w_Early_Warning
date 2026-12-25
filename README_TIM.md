# README_TIM: lima perintah pertama setelah clone

Untuk anggota yang baru clone. Tidak perlu data 4 GB dulu.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
make setup            # 1. pasang paket (PyTorch ikut terpasang)
make test             # 2. harus: 36 passed
make skeleton         # 3. harus mencetak: SKELETON OK
python scripts/train_seq.py --cell lstm --synthetic   # 4. model belajar pada data tiruan
git checkout -b nama/A0-audit                         # 5. buat branch untuk tugas pertamamu
```

Kalau langkah 2 atau 3 gagal: tempel pesan error ke issue `S0-setup`, jangan diperbaiki diam-diam.

## Lalu apa?

1. Buka `docs/langkah_rinci.md`, cari peranmu (A, B, atau C), kerjakan tugas pertama dari langkah 1.
2. Tugas pertama tiap peran **tidak butuh hasil kerja orang lain**: A0 memakai data mentah, B0 memakai aliran probabilitas tiruan, C0 memakai tensor tiruan.
3. Subset dev (20 instance, sekitar 110 MB) dibagikan A lewat Drive. Taruh di `data/3W/dataset/<kelas>/`.

## Aturan kerja singkat

- `main` dilindungi: tidak ada push langsung. Semua lewat PR dengan satu review (tiga untuk kontrak dan protokol).
- Nama branch: `nama/ID-tugas-singkat`, contoh `rina/B1-ewma`.
- Pesan commit: `B1: tambah EWMA dua kecepatan`. Awali dengan ID tugas.
- Standup asinkron tiap hari kerja di grup, tiga baris: kemarin, hari ini, yang menghambat.
- Sinkron dua kali seminggu: Rabu malam 30 menit, Sabtu hari integrasi 2 jam.
- Hasil subset dev tidak pernah dilaporkan. Angka yang dilaporkan hanya dari split resmi.
- Protokol tidak diubah setelah ada yang melihat hasil fold uji.
- Booklet kasus, template abstrak berisi nama tim, dan hub `00_BACA_DULU.html` tidak masuk repo.

## Siapa mereview siapa

PR dari A direview B. PR dari B direview C. PR dari C direview A.
