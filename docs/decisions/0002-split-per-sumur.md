# ADR-0002: grouped 5-fold per sumur, nested ringan

- Status: usulan, dikunci di A2

## Konteks
40 sumur real. Kelas 6 di 2 sumur, kelas 1 dan 5 di 3 sumur.

## Keputusan
Lima fold per sumur. Satu dari tiga fold dalam menjadi validasi. Metrik per kelas dihitung pada gabungan prediksi out-of-fold.

## Alasan
Split tetap tiga bagian membuat kelas langka hilang dari uji. Nested penuh terlalu mahal untuk GPU gratis.

## Akibat
Beberapa fold tidak punya kelas tertentu; lihat `results/split_coverage.md`.
