# ADR-0007: peran GRU

- Status: usulan

## Keputusan
GRU dipertahankan sebagai pembanding dari backbone yang sama (`cell_type`). Dipegang A.

## Catatan penting
Pengukuran awal (CPU 2 thread, torch 2.16): GRU 102.801 parameter, LSTM 127.761, tetapi GRU lebih lambat (13,5 ms vs 3,9 ms). Peran GRU ditulis sebagai 'parameter lebih sedikit, apakah hasilnya setara', bukan 'lebih cepat', sampai G3 selesai.
