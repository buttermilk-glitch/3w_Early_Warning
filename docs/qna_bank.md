# Bank tanya jawab juri

Ringkasan 5 baris:
1. 36 pertanyaan dengan jawaban jujur. Sepuluh pertama adalah pertanyaan dasar: ketiga anggota wajib bisa.
2. Tiap topik teknis punya penjawab utama dan cadangan.
3. Aturan menjawab: mulai dengan fakta atau angka, sebut keterbatasan, berhenti. Paling lama 40 detik.
4. Bila tidak tahu: katakan tidak tahu, lalu sebut apa yang akan diperiksa.
5. Angka di jawaban berasal dari audit; angka hasil model diisi setelah results-v1.

## Dasar

**1. Apa masalah yang kalian selesaikan, dalam satu kalimat?**  
Operator butuh tahu berapa menit sebelum kejadian penuh alarm berbunyi dan berapa sering alarm itu palsu; akurasi per window tidak menjawab keduanya, jadi kami mengukur keduanya secara langsung.  
_Utama: Semua. Cadangan: Semua._

**2. Apa yang baru dari pekerjaan kalian?**  
Bukan modelnya. Yang kami tawarkan adalah cara ukur: lead time dalam menit, alarm palsu per sumur-hari dengan anggaran tetap, uji hanya data real dengan split per sumur. Dalam literatur yang kami tinjau, paket lengkap ini belum kami temukan dalam satu studi; kami tidak mengklaim yang pertama.  
_Utama: Semua. Cadangan: Semua._

**3. Kenapa Chamber 2?**  
Chamber 2 mencakup peringatan dini kondisi operasi abnormal sebelum menjadi insiden. Hidrat, scaling, dan penutupan DHSV adalah masalah integritas dan keselamatan operasi.  
_Utama: Semua. Cadangan: Semua._

**4. Ini forecasting atau deteksi?**  
Deteksi dini. Kejadian sudah mulai (fase transient), alarm berbunyi sebelum fase steady. Kami tidak meramal kejadian yang belum mulai.  
_Utama: Semua. Cadangan: Semua._

**5. Apa itu lead time menurut kalian?**  
Awal fase steady menurut label ahli dikurangi waktu alarm sah pertama, dalam menit. Alarm sah berarti mulai di dalam fase transient. Alarm sebelum transient dihitung alarm palsu, alarm setelah steady dihitung terlewat.  
_Utama: Semua. Cadangan: Semua._

**6. Apakah model ini siap dipasang di lapangan?**  
Tidak. Ini putar ulang data historis dari 40 sumur satu operator. Sebelum dipasang perlu uji bayangan di lapangan tujuan, dengan data dan label lapangan itu sendiri.  
_Utama: Semua. Cadangan: Semua._

**7. Apakah hasilnya berlaku untuk sumur di Indonesia?**  
Kami tidak punya bukti untuk itu. Yang bisa dipindahkan adalah protokol dan kodenya, bukan angkanya.  
_Utama: Semua. Cadangan: Semua._

**8. Berapa penghematan biayanya?**  
Kami tidak menghitung penghematan nyata, karena frekuensi kejadian di 3W dipilih untuk dataset, bukan frekuensi lapangan. Yang kami sediakan adalah kalkulator parametrik: bila biaya alarm palsu dan nilai tiap jam peringatan diketahui, ambang terbaik bisa dibaca.  
_Utama: Semua. Cadangan: Semua._

**9. Kenapa tidak pakai model yang lebih canggih, misalnya transformer?**  
Booklet menegaskan kompleksitas model bukan tujuan. Dengan 48 kejadian real yang bisa diukur lead time-nya, model besar hanya menghafal sumur. Empat metode dari empat keluarga sudah cukup untuk peta trade-off.  
_Utama: Semua. Cadangan: Semua._

**10. Apa keterbatasan terbesar kalian?**  
Jumlah kejadian. Hanya 48 kejadian real punya awal transient dan awal steady, dan beberapa kelas hanya 3 sampai 6 kejadian. Karena itu tiap angka kami sertai jumlah kejadian, jumlah sumur, dan interval bootstrap.  
_Utama: Semua. Cadangan: Semua._

## Data dan metrik

**11. Kenapa split per sumur, bukan acak?**  
Rekaman dari sumur yang sama sangat mirip. Split acak membuat model menghafal ciri sumur dan angkanya tampak tinggi. Kami menjalankan split acak sekali sebagai ablation untuk menunjukkan besarnya selisih itu.  
_Utama: A. Cadangan: B._

**12. README menyebut 42 sumur, kalian bilang 40. Mana yang benar?**  
Nama file real memuat 40 nama sumur berbeda. Penomoran berjalan sampai WELL-00042, tetapi nomor 00017 dan 00018 tidak muncul di nama file. Kami memakai 40 karena itu yang bisa dipisahkan per sumur.  
_Utama: A. Cadangan: C._

**13. Kenapa hanya 48 kejadian? Datasetnya kan ribuan instance.**  
Dari 1.119 instance real, 594 normal dan 375 adalah kelas 3 dan 4 yang tidak punya fase transient. Dari sisanya, 59 berakhir sebelum mencapai steady dan 43 instance kelas 9 tidak punya label kejadian. Yang punya awal transient dan awal steady tinggal 48.  
_Utama: A. Cadangan: B._

**14. Bagaimana kalian menangani kejadian yang rekamannya berakhir sebelum steady?**  
Kami sebut tersensor kanan. Lead time-nya tidak diketahui, jadi tidak kami karang. Kejadian itu tetap dipakai untuk detection delay dari awal transient.  
_Utama: A. Cadangan: B._

**15. Kelas 3 dan 4 kenapa tidak punya lead time?**  
Di dataset, seluruh rekaman kelas 3 dan 4 sudah berlabel kejadian sejak label pertama; tidak ada periode normal sebelumnya. Kami hanya melaporkan terdeteksi atau tidak, terpisah dari klaim peringatan dini.  
_Utama: A. Cadangan: C._

**16. Bagaimana alarm palsu per sumur-hari dihitung, dan dari berapa hari?**  
Jumlah episode alarm yang mulai saat label normal dibagi jumlah hari berlabel normal yang dinilai. Totalnya 145 sumur-hari: 116 dari folder normal (9 sumur) dan 29 dari periode normal di dalam instance kejadian.  
_Utama: A. Cadangan: B._

**17. Label ahli bisa salah. Bagaimana kalau awal transient sebenarnya lebih awal?**  
Benar, itu ketidakpastian yang tidak bisa kami hilangkan. Kami melaporkan hasil utama tanpa toleransi, lalu uji sensitivitas dengan toleransi 5 menit sebelum awal transient.  
_Utama: A. Cadangan: C._

**18. Apa bedanya dengan angka 12% di Marins dkk.?**  
Marins dkk. melaporkan deteksi rata-rata pada 12% periode transient, ukuran relatif. Kami melaporkan fraksi yang sama supaya bisa dibandingkan, ditambah menit absolut, karena 12% dari 12 menit dan 12% dari 48 jam sangat berbeda bagi operator.  
_Utama: A. Cadangan: B._

**19. Interval kepercayaan kalian lebar sekali. Apa gunanya?**  
Lebar karena sumurnya sedikit, dan itu informasi yang jujur. Kami mengambil ulang sumur, bukan instance. Kelas dengan kurang dari 5 kejadian atau kurang dari 3 sumur kami beri label indikatif dan tidak dipakai untuk menyimpulkan metode mana lebih baik.  
_Utama: A. Cadangan: B._

**20. Bagaimana kalian memastikan tidak ada kebocoran masa depan?**  
Tiga lapis: RNN searah, imputasi hanya forward fill, normalisasi hanya dari masa lalu. Ada uji otomatis: data setelah detik t dirusak, keluaran sampai detik t harus identik.  
_Utama: A. Cadangan: C._

## Baseline dan alarm

**21. Kenapa masih pakai EWMA? Itu metode lama.**  
Justru itu gunanya: menjawab apakah machine learning memang perlu. Bila EWMA sudah memberi peringatan memadai pada anggaran yang sama, itu temuan penting. EWMA tidak mengenali kelas, jadi ia hanya ikut hasil deteksi tingkat pertama.  
_Utama: B. Cadangan: A._

**22. Bagaimana ambang alarm dipilih?**  
Di sumur validasi, bukan di sumur uji. Untuk tiap anggaran (0,5; 1; 2 alarm palsu per sumur-hari) kami pilih ambang dan persistence dengan deteksi tertinggi yang memenuhi anggaran dan batas beban alarm 5%, lalu dibekukan dan dipakai di sumur uji.  
_Utama: B. Cadangan: A._

**23. Bagaimana kalau di sumur uji alarm palsunya melebihi anggaran?**  
Kami laporkan apa adanya. Anggaran dipenuhi di validasi; angka di sumur uji adalah yang benar-benar terjadi, termasuk bila melebihi.  
_Utama: B. Cadangan: A._

**24. Kenapa dua alarm palsu per hari dianggap bisa diterima?**  
Kami tidak mengklaim itu bisa diterima. Karena itu kami melaporkan tiga anggaran dan kurva penuh; operator yang menentukan titik kerjanya.  
_Utama: B. Cadangan: C._

**25. Kolom state itu anotasi ahli. Bukankah memakainya curang?**  
Ya, karena itu saringan berbasis state hanya kami laporkan sebagai batas atas. Hasil utama memakai saringan dari sinyal katup dan choke yang tersedia real-time. Audit kami juga menunjukkan 24% waktu transient berstatus state bukan Open, jadi saringan state bisa menahan alarm yang benar.  
_Utama: B. Cadangan: A._

**26. Alarm yang menyala terus pasti mendeteksi semua kejadian. Bagaimana kalian mencegahnya?**  
Alarm yang sudah menyala sebelum transient tidak dihitung deteksi, dan kami membatasi porsi waktu normal dengan alarm menyala paling banyak 5%. Ada uji unit khusus untuk kasus menyala terus.  
_Utama: B. Cadangan: A._

**27. Kenapa Random Forest, bukan gradient boosting?**  
Random Forest adalah pembanding yang sudah dipakai di literatur 3W (Marins dkk.), jadi hasil kami bisa dibaca berdampingan. Kami mencoba gradient boosting pada satu fold sebagai pemeriksaan; keputusan dan alasannya dicatat.  
_Utama: B. Cadangan: C._

## Arsitektur

**28. Window kalian berapa, dan kenapa cukup untuk hidrat yang berjam-jam?**  
Dua skala: 180 detik pada 1 Hz dan 360 ringkasan per menit, yaitu 6 jam. Window pendek saja tidak bisa melihat penurunan suhu yang berlangsung berjam-jam; itu kami uji lewat ablation satu skala vs dua skala.  
_Utama: C. Cadangan: A._

**29. Apa bedanya LSTM dan GRU di sistem kalian?**  
Satu backbone, satu baris konfigurasi yang beda. GRU punya 102.801 parameter, LSTM 127.761. Soal kecepatan kami tidak berasumsi: pada pengukuran awal di CPU, GRU justru lebih lambat. Angka final ada di tabel efisiensi.  
_Utama: A. Cadangan: C._

**30. Kenapa multi-task?**  
Operator butuh tiga hal: ada kejadian atau tidak, jenisnya apa, dan sudah di fase mana. Satu model dengan empat kepala memberi ketiganya ditambah perkiraan waktu menuju steady. Manfaatnya kami uji lewat ablation, tidak kami asumsikan.  
_Utama: C. Cadangan: A._

**31. Bagaimana model menghadapi sensor yang kosong atau beku?**  
Tiap sensor punya dua kanal tambahan: indikator kosong dan indikator beku. Saat training, 10% sensor dimatikan acak supaya model terbiasa. Kami juga menguji dengan sengaja mengosongkan sensor kunci.  
_Utama: C. Cadangan: A._

**32. Kenapa tidak melatih dengan data simulasi yang jumlahnya banyak?**  
Skala waktunya berbeda: transient hidrat simulasi median 4,8 jam, real 63 jam. Model bisa belajar skala waktu yang salah. Simulasi tidak pernah masuk uji; pengaruhnya pada training kami laporkan sebagai ablation.  
_Utama: C. Cadangan: A._

**33. Kalian mereplikasi Maharsi dkk.? Kenapa angkanya beda?**  
Kami tidak mereproduksi angka mereka. Kami menjalankan model sekelas mereka (LSTM 1 lapis 50 unit, biner, 4 sensor, 120 detik) di bawah protokol kami. Mereka memakai 300 sampel dengan split 60/40 berstrata; kami memakai split per sumur dan metrik kejadian.  
_Utama: C. Cadangan: B._

**34. Probabilitas model kalian bisa dipercaya?**  
Kami pasang temperature scaling di sumur validasi dan menampilkan reliability diagram. Pemilihan ambang pada anggaran tidak bergantung pada kalibrasi; kalibrasi penting untuk angka yang ditampilkan ke operator.  
_Utama: C. Cadangan: B._

**35. Bisakah ini jalan real-time?**  
Secara komputasi ya: satu keluaran tiap 10 detik, sedangkan satu inferensi butuh beberapa milidetik di CPU. Ada mode streaming yang hasilnya sama persis dengan mode batch dan itu diuji. Integrasi ke sistem lapangan di luar cakupan kami.  
_Utama: C. Cadangan: A._

**36. Bagaimana kalau kasus final bukan 3W?**  
Split per grup, window kausal, logika alarm, dan metrik kejadian tidak bergantung pada nama sensor. Yang perlu ditulis ulang hanya pemuat data dan pembuat garis waktu label.  
_Utama: C. Cadangan: A._

## Langkah berikutnya
Tiap anggota menambah lima pertanyaan dari bagiannya (tugas S8).
