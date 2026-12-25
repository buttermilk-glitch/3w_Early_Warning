# Glosarium untuk anggota non-perminyakan

| Istilah | Arti singkat | Kenapa penting di proyek ini |
|---|---|---|
| Flow assurance | upaya menjaga fluida tetap mengalir dari reservoir sampai fasilitas | hidrat dan scaling adalah masalah flow assurance |
| Hidrat (hydrate) | padatan mirip es dari air dan gas, terbentuk pada tekanan tinggi dan suhu rendah | bisa menyumbat pipa; kelas 8 (lini produksi) dan 9 (lini servis) |
| Scaling | endapan mineral di dinding pipa atau choke | tumbuh pelan, berhari-hari; kelas 7 |
| Choke (PCK) | katup pengatur laju alir produksi | kelas 6 dan 7 terjadi di PCK; bukaannya ada di sensor ABER-CKP |
| DHSV | katup pengaman di dalam sumur (downhole safety valve) | kelas 2: menutup sendiri tanpa perintah |
| BSW | porsi air dan sedimen dalam cairan produksi (basic sediment and water) | kelas 1: naik mendadak |
| Severe slugging | aliran berselang antara gumpalan cairan dan gas, tekanan berosilasi | kelas 3, tanpa fase transient |
| PDG, TPT | alat ukur tekanan dan suhu di dasar sumur (PDG) dan di kepala sumur bawah laut (TPT) | sensor paling sering tersedia: T-TPT, P-TPT |
| Gas lift | gas yang disuntikkan untuk membantu mengangkat cairan | sensor QGL, ABER-CKGL |
| Shut-in | sumur ditutup sementara | kode state 1; 16,8% waktu transient |
| Instance | satu file rekaman satu kejadian (atau satu periode normal) | 2.228 instance, 1.119 real |
| Transient | fase peralihan dari normal menuju kejadian penuh; label = kelas + 100 | di fase inilah alarm masih berguna |
| Steady | fase kejadian sudah penuh | lead time dihitung terhadap awal fase ini |
| Lead time | awal steady dikurangi waktu alarm, dalam menit | ukuran utama |
| Detection delay | waktu alarm dikurangi awal transient | ukuran pendukung, bisa dihitung pada lebih banyak kejadian |
| Alarm palsu (false alarm) | alarm yang berbunyi saat sumur berlabel normal | dibatasi anggaran per sumur-hari |
| Sumur-hari | satu sumur diamati selama satu hari | satuan penyebut alarm palsu |
| Beban alarm | porsi waktu normal dengan alarm menyala | mencegah alarm "menyala terus" lolos |
| Tersensor kanan | rekaman berakhir sebelum steady terjadi | 59 kejadian; lead time tidak diketahui |
| Split per sumur | semua rekaman satu sumur berada di fold yang sama | mencegah model menghafal sumur |
| Kausal | hanya memakai data sampai saat prediksi | syarat agar hasil berlaku real-time |
| Persistence (k) | alarm baru berbunyi bila skor di atas ambang k kali berturut-turut | menyaring lonjakan sesaat |
| Kalibrasi | menyesuaikan probabilitas agar 0,8 berarti benar sekitar 80% | untuk tampilan ke operator |
| Bootstrap per sumur | menghitung interval dengan mengambil ulang sumur | karena rekaman dari sumur yang sama mirip |
