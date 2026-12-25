# ADR-0006: metode = EWMA, Random Forest, LSTM, GRU

- Status: usulan (menyelesaikan inkonsistensi dengan versi abstrak lama)

## Keputusan
Abstrak dan repo memakai EWMA, Random Forest, LSTM, GRU. Gradient Boosting dan TCN dari versi abstrak lama dihapus.

## Alasan
Random Forest adalah pembanding yang ada di literatur 3W (Marins dkk.). Menambah TCN berarti satu keluarga lagi untuk dilatih dan di-tuning dengan GPU gratis. LightGBM dicoba pada satu fold sebagai pemeriksaan (tugas B2 langkah 7).
