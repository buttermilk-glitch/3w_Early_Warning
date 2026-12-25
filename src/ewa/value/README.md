# value (FASE LANJUTAN, belum dikerjakan)

Kalkulator nilai parametrik. Dikerjakan hanya setelah gerbang L0 terbuka.

Aturan yang tidak boleh dilanggar:
- Frekuensi kejadian di 3W tidak mewakili lapangan. Frekuensi adalah MASUKAN berupa rentang asumsi.
- Semua biaya berlabel asumsi. Tidak ada angka rupiah atau dolar yang disajikan sebagai hasil.

Versi minimum: fungsi `expected_cost(curve, c_false_alarm, c_missed, value_per_hour_lead, events_per_well_year)`
yang membaca kurva trade-off dari `results/` dan mengembalikan biaya harapan relatif per ambang,
ditambah satu grafik dengan pita rentang asumsi dan satu slide.

Versi penuh: Monte Carlo atas rentang asumsi, aplikasi interaktif.
