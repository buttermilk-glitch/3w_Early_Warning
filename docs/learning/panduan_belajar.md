# Panduan belajar singkat

Ringkasan 5 baris:
1. Tiga topik: fisika kejadian (hidrat dan scaling), deret waktu dan alarm, LSTM dan GRU.
2. Tiap topik: yang perlu dipahami, satu latihan di repo, dan cara mengecek diri.
3. Total sekitar 12 jam per orang, disebar sebelum 6 Januari dan minggu pertama Januari.
4. Penjelasan fisis di sini ringkas dan harus dibaca ulang oleh narasumber domain (tugas S9).
5. Tujuan: tiap anggota bisa menjawab sepuluh pertanyaan dasar di bank tanya jawab.

## 1. Hidrat dan scaling (2 jam, semua)

Yang perlu dipahami:
- Hidrat adalah padatan dari air dan gas yang terbentuk pada tekanan tinggi dan suhu rendah. Di lini bawah laut ia bisa menyumbat aliran. Tanda yang masuk akal dicari di sensor: suhu turun, beda tekanan naik. Ini harus dikonfirmasi narasumber.
- Scaling adalah endapan mineral yang tumbuh pelan di choke atau pipa. Skala waktunya hari.
- Di data real, fase transient hidrat lini produksi berlangsung 23 sampai 166 jam `[dihitung kode]`. Itu sebabnya window 3 menit tidak cukup.
- Tindakan operator berbeda menurut waktu tersisa: dalam menit hanya bisa mengubah choke; dalam jam bisa menaikkan dosis inhibitor atau menurunkan tekanan.

Latihan: buka satu instance kelas 8 dari subset dev, plot T-TPT dan P-TPT dengan pita warna fase.
Cek diri: jelaskan dalam satu menit kenapa lead time 30 menit berarti banyak untuk kelas 6 tetapi sedikit untuk kelas 8.

## 2. Deret waktu, kausalitas, dan alarm (3 jam, semua)

Yang perlu dipahami:
- Kausal berarti keputusan pada detik t hanya memakai data sampai detik t. Tiga tempat kebocoran yang umum: normalisasi dengan statistik seluruh rekaman, pengisian nilai kosong dari masa depan, RNN dua arah.
- Split per sumur: rekaman dari sumur yang sama mirip, jadi harus berada di fold yang sama.
- Alarm bukan prediksi per window. Alarm adalah episode: skor di atas ambang selama k keluaran berturut-turut, lalu digabung bila berdekatan.
- Dua kesalahan punya harga berbeda: alarm palsu membuat operator berhenti percaya, kejadian terlewat berisiko keselamatan.

Latihan: `notebooks/b0_alarm_playground.ipynb` (buat sendiri dari langkah tugas B0).
Cek diri: untuk aliran dengan `delay_s=300` dan `k=6`, berapa detection delay yang kamu harapkan? Jalankan dan cocokkan.

## 3. LSTM dan GRU (4 jam untuk C dan A, 1 jam untuk B)

Yang perlu dipahami:
- RNN membaca urutan langkah demi langkah dan membawa ingatan (hidden state).
- LSTM punya tiga gerbang (lupa, masuk, keluar) dan dua ingatan (cell state dan hidden state). GRU punya dua gerbang (reset, update) dan satu ingatan.
- Jumlah parameter blok rekuren GRU tiga perempat LSTM untuk ukuran yang sama. Di backbone kita: 102.801 lawan 127.761 `[dihitung kode]`.
- Lebih sedikit parameter tidak otomatis lebih cepat. Ukur.
- Tiga uji kewarasan sebelum percaya pada model: bisa menghafal 2 instance, tidak belajar dari label acak, loss validasi di sumur lain turun.

Latihan: `python scripts/train_seq.py --cell lstm --synthetic`, lalu cetak bentuk tensor tiap blok di notebook.
Cek diri: gambar alur tensor dari `x_short` sampai `p_event` tanpa melihat kode.

## 4. Git dan PR (1 jam, semua, di Sesi 0)

Buat branch, ubah satu baris README, commit, push, buka PR, minta review, merge. Sekali saja sampai lancar.

## 5. PyTorch dasar (6 jam untuk C sebelum 6 Jan; 4 jam untuk A sebelum 28 Jan)

Urutan: tensor dan autograd, `nn.Module`, `Dataset` dan `DataLoader`, loop latih, simpan dan muat bobot. Pakai tutorial resmi PyTorch "Learn the Basics", lalu baca `src/ewa/models/train.py`.

## Langkah berikutnya
Tiap orang mencentang topik yang selesai di status mingguan pertama.
