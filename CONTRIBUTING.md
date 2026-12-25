# Aturan branch, commit, dan PR

## Proteksi `main` (pasang di Settings > Branches)
- Require a pull request before merging, 1 approval.
- Require status checks to pass: `ci / test`.
- Tidak boleh force push. Tidak boleh hapus branch `main`.
- File `src/ewa/contracts.py`, `PROTOCOL.md`, `docs/INTERFACES.md`: tiga persetujuan (lewat CODEOWNERS).

## Branch
`nama/ID-ringkas`, umur paling lama 5 hari. Lebih dari itu: pecah jadi PR lebih kecil.

## Commit
`ID: kalimat perintah singkat`. Contoh: `A1: simpan cache per instance sebagai npz`.

## PR
- Kecil (idealnya di bawah 300 baris). Isi templat PR.
- Angka di `results/` hanya dari skrip.
- Reviewer menjalankan `make test` di branch itu, bukan hanya membaca.

## Milestone dan label
Lihat `issues/milestones.txt` dan `.github/labels.yml`. Dibuat otomatis oleh `scripts/create_issues.sh`.

## Tag
- `protocol-v1`: protokol dan split resmi dikunci (target 13 Jan 2027).
- `results-v1`: hasil dibekukan untuk slide (target 17 Feb 2027).

## Keputusan
Dua dari tiga suara cukup, dicatat sebagai ADR di `docs/decisions/`. Perubahan protokol dan klaim abstrak butuh tiga suara.
