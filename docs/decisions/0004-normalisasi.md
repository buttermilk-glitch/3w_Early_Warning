# ADR-0004: normalisasi kausal

- Status: usulan, diputuskan A di A1

## Pilihan
(a) `instance`: pusat = median sejam pertama instance, skala = IQR normal training.
(b) `global`: pusat dan skala dari training.

## Usulan
(a) untuk hasil utama, (b) sebagai ablation.

## Risiko yang sudah diketahui
Untuk kelas 3 dan 4 sejam pertama sudah dalam kejadian. Acuan yang dibekukan membuat sinyal menjauh pelan dari nol (terlihat di uji asap EWMA).
