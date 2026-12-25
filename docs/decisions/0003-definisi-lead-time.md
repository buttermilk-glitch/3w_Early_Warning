# ADR-0003: definisi tunggal lead time

- Status: usulan

## Keputusan
Lead time = awal steady dikurangi awal episode alarm sah pertama. Dilengkapi detection delay dan fraksi transient. Alarm sebelum transient = alarm palsu. Alarm setelah steady = terlewat. Alarm yang terbawa dari sebelum transient tidak dihitung deteksi.

## Alasan
Definisi terhadap awal steady menjawab 'berapa menit tersisa'. Fraksi transient menyambung ke Marins dkk. (12%). Aturan ketat untuk alarm terbawa mencegah alarm 'menyala terus' tampak sempurna.

## Akibat
Lead time hanya ada untuk 48 kejadian. Kejadian tersensor hanya punya detection delay.
