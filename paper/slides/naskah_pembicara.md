# Naskah pembicara (dek v4)

Naskah ini sama dengan catatan pembicara di `paper/slides/v4/slide_v4.pptx`. Batas durasi **13 menit**; perkiraan saat ini 12:35. Laju bicara dihitung 117 kata per menit, ditambah sekitar 5 detik per slide untuk pindah slide dan menunjuk. Tanda waktu `[m:ss]` adalah waktu kumulatif di akhir setiap slide. Presenter masih ditulis P1–P3 sampai nama ditetapkan.

Konvensi:
- "(tunjuk ...)" berarti menunjuk bagian visual.
- "[P2]" atau "[P3]" menandai pergantian presenter; sebut nama presenter berikutnya.
- Angka diucapkan dibulatkan bila tidak mengubah makna.

---

## P1 · Slide 1–7 · Pendahuluan, data, dan alur penelitian (sekitar 3:55)

### S1 · Judul [0:20]

Selamat pagi/siang, Bapak dan teman-teman. Kami Kelompok 8. Kami membawakan klasifikasi tahap tidur otomatis dengan CNN multi-cabang dan Bi-LSTM. Fokusnya bukan arsitektur baru, melainkan evaluasi yang jujur.

### S2 · Masalah dan risiko [1:05]

Rekaman tidur dibagi menjadi *epoch* tiga puluh detik, lalu setiap *epoch* diberi satu dari lima tahap tidur. Penilaian ini menjadi dasar diagnosis gangguan tidur, tetapi dikerjakan manual: padat karya dan mahal.

(tunjuk angka) Hasilnya pun tidak konsisten: kesepakatan antarpakar 82,6 persen, dan untuk N1 hanya 63 persen.

(tunjuk kartu kanan) Risikonya dua: penilaian manual tidak dapat melayani jutaan penderita gangguan tidur, dan subjektivitas penilai ikut terbawa ke model yang dilatih dari label pakar. Karena itu, kesepakatan antarpakar menjadi acuan yang wajar.

### S3 · Solusi yang ada dan perbandingannya [1:40]

Solusi yang umum adalah *deep learning*: CNN membaca satu *epoch*, lalu RNN atau Transformer membaca urutannya. (tunjuk tabel) Ada yang memakai EEG saja, seperti DeepSleepNet dan AttnSleep, ada yang menambah EOG atau EMG, seperti CMT dan MMASleepNet.

(tunjuk angka kanan) Dinilai per subjek pada 78 subjek, *macro-F1*-nya hanya 71,8 sampai 79,5, dan F1 N1 tetap terendah. Dua baris yang disorot adalah hasil kami; kami bahas di bagian Hasil.

### S4 · Lima celah dan risikonya [2:20]

Dari perbandingan itu ada lima celah. (tunjuk kolom 1 sampai 5) Kebanyakan studi memakai EEG saja; N1 tetap terlemah; komponen jarang diuji satu per satu; sebagian studi membagi data per *epoch* sehingga bocor; dan belum ada uji tanpa penyetelan pada rekaman di bawah obat tidur.

(tunjuk kotak gelap) Akibatnya, REM mudah tertukar dengan N1 dan Wake, dan angka yang bocor tampak lebih baik daripada kenyataan. Risiko lainnya tertulis di bawah setiap celah, dan tanda panah menunjukkan pertanyaan penelitian yang menjawabnya.

### S5 · Rumusan masalah, tujuan, dan kontribusi [2:50]

Karena itu kami tidak mengusulkan arsitektur baru. Kami mengevaluasi secara terkontrol satu rancangan yang lazim: CNN multi-cabang untuk EEG, EOG, dan EMG, digabung dengan Bi-LSTM.

(tunjuk kanan) Empat tujuannya: membandingkan dengan *baseline* per subjek, mengukur kontribusi komponen, mengukur kebocoran, dan menguji tanpa penyetelan. (tunjuk daftar kontribusi) Kontribusi kami ada pada cara evaluasinya.

### S6 · Data: Sleep-EDF Expanded [3:30]

Kami memakai Sleep-EDF Expanded. (tunjuk tabel) SC-78, yaitu 153 rekaman dari 78 subjek, untuk evaluasi utama. SC-20, 20 subjek termuda, untuk ablasi. ST, 22 subjek dari perangkat lain dengan satu malam plasebo dan satu malam temazepam, tidak pernah dipakai untuk melatih atau memilih model.

(tunjuk grafik) Rekaman SC didominasi Wake, jadi kami hanya mengambil tiga puluh menit sebelum dan sesudah periode tidur. Porsi Wake turun dari 68,8 menjadi 33,7 persen.

### S7 · Alur penelitian [3:55]

(tunjuk baris atas) Data Sleep Cassette diberi label, dipotong, difilter, dan dinormalisasi, lalu dipakai oleh dua model: *baseline* GBDT dan CNN + Bi-LSTM.

(tunjuk baris bawah) Sleep Telemetry diolah dengan cara yang identik, lalu model akhir yang sudah dikunci diuji sekali saja. Selanjutnya [P2] menjelaskan pengolahan sinyal dan model.

---

## P2 · Slide 8–15 · Metode dan hasil P1–P2 (sekitar 4:15)

### S8 · Pre-processing sinyal [4:25]

Terima kasih. Pre-processing punya empat langkah: label R&K dipetakan ke AASM dengan N3 dan N4 digabung, rekaman dipotong, sinyal difilter dan dinormalisasi per rekaman, lalu mutunya diperiksa. Hasilnya 195.469 *epoch*.

(tunjuk kolom REM, baris EMG) Saat REM, EMG hampir datar sedangkan EEG-nya mirip N1 atau N2. Itu alasan kami memakai EOG dan EMG.

### S9 · Baseline GBDT [4:50]

Baseline kami sengaja dibuat kuat: GBDT dengan 33 fitur buatan tangan per *epoch*, ditambah fitur dua *epoch* tetangga. Skornya 79,2 di SC-20 dan 76,5 di SC-78. (tunjuk grafik) Sinyal yang paling diandalkan adalah EEG Fpz-Cz, lalu Pz-Oz, EOG, dan EMG.

### S10 · Arsitektur CNN + Bi-LSTM [5:20]

(tunjuk tiga cabang) Setiap sinyal punya cabang CNN sendiri. Kernel kecil menangkap pola cepat seperti *spindle*, *kernel* besar menangkap gelombang lambat. Hasilnya 224 angka per *epoch*.

(tunjuk Bi-LSTM) Lalu Bi-LSTM membaca 20 *epoch*, sekitar sepuluh menit, dari dua arah, mirip pakar yang melihat *epoch* tetangga. Totalnya sekitar 1,09 juta parameter.

### S11 · Evaluasi yang jujur [6:00]

Bagian ini penting karena di sinilah angka bisa menipu. Pertama, semua rekaman satu orang berada di satu sisi pembagian, jadi subjek uji tidak pernah dilihat saat latihan, dan penghentian dini memakai subjek validasi yang terpisah. Kedua, setiap konfigurasi dijalankan dengan tiga *seed*, karena selisih antar-seed bisa sebesar selisih antarmodel. Ketiga, perbandingan dilakukan per subjek dengan interval kepercayaan *bootstrap*, uji Wilcoxon, dan koreksi Holm, karena kami menguji banyak perbandingan sekaligus.

### S12 · Hasil utama [6:35]

Sekarang hasil, berurutan dari P1 sampai P4. (tunjuk baris SC-78) Pada 78 subjek, *macro-F1* CNN + Bi-LSTM 78,0, *baseline* 76,5; kappa 0,774 dibandingkan 0,739.

(tunjuk angka tengah) CNN lebih baik pada 48 dari 78 subjek, dan uji Wilcoxon bermakna. (tunjuk angka kanan) Namun interval rerata selisih per subjek, +1,06, masih memuat nol. Jadi model lebih baik untuk kebanyakan subjek, tetapi belum untuk setiap orang.

### S13 · Macro-F1 per subjek [7:05]

(tunjuk grafik kiri) Setiap titik adalah satu subjek; di atas garis berarti CNN lebih baik. Kebanyakan di atas garis, tetapi ada tiga kegagalan besar, misalnya subjek 36 turun 25 poin. Tiga titik inilah yang menarik rerata ke bawah; kemungkinan penyebabnya kami bahas di Diskusi. (tunjuk grafik kanan) Skor kedua model sama-sama menurun pada subjek yang lebih tua.

### S14 · Matriks konfusi [7:35]

Matriks dibaca per baris: dari semua *epoch* yang menurut pakar N2, berapa persen yang ditebak N2. (tunjuk matriks kanan) CNN lebih baik pada N2, dari 77 menjadi 87 persen, dan pada Wake. (tunjuk sel N3 → N2) Sebaliknya, CNN lebih sering membaca N3 sebagai N2; kemungkinan penyebabnya kami bahas di Diskusi. N1 tetap tersulit bagi kedua model, polanya mirip ketidaksepakatan antarpakar.

### S15 · Ablasi pada SC-20 [8:10]

Untuk P2, kami melepas atau mengganti satu komponen setiap kali pada 20 subjek, masing-masing tiga *seed*. (tunjuk baris yang disorot) Hanya satu yang bermakna setelah koreksi Holm: tanpa Bi-LSTM, skor turun 2,34 poin, dan hanya 3 dari 20 subjek yang lebih baik tanpanya. Panjang jendela, *focal loss*, dan bobot kelas tidak membantu. EEG saja turun 1,75 poin, tetapi tidak bermakna. Selanjutnya [P3].

---

## P3 · Slide 16–23 · Hasil P2–P4, Diskusi, dan Kesimpulan (sekitar 4:25)

### S16 · Peran konteks waktu [8:35]

Terima kasih. (tunjuk grafik kiri) Dengan satu *epoch*, skornya 77,6; dengan 10 *epoch* naik ke 80,1, lalu mendatar. (tunjuk grafik kanan) Tanpa konteks, model berganti tahap 19,5 kali per jam, pakar 12,3, dan dengan Bi-LSTM 10,6. Jadi jawaban P2: konteks waktu adalah kuncinya.

### S17 · Kebocoran data [9:15]

Untuk P3, kami meniru kesalahan yang umum di literatur: model dan data sama, hanya cara membaginya yang berbeda. (tunjuk titik biru muda) Bila dibagi acak per *epoch*, skor CNN melonjak dari 80,4 ke 90,6, sepuluh poin palsu. Epoch tetangga dari malam yang sama masuk ke data latih dan data uji, jadi model seolah sudah melihat soal ujian. Pada GBDT kenaikannya tujuh poin. Karena itu, angka dari pembagian per *epoch* tidak bisa dibandingkan langsung dengan evaluasi per subjek.

### S18 · Uji eksternal zero-shot [9:45]

Untuk P4, model akhir dilatih pada 70 subjek SC, lalu diuji langsung di Sleep Telemetry tanpa penyetelan. (tunjuk angka kiri) Macro-F1-nya 79,0; pada kelompok usia yang sama skornya 80,4, sama dengan SC. (tunjuk angka tengah) EOG dan EMG menaikkan skor 3,17 poin, pada 20 dari 22 subjek. (tunjuk angka kanan) Keunggulan CNN atas GBDT di ST tidak bermakna setelah koreksi.

### S19 · Plasebo vs temazepam [10:10]

Secara rata-rata, temazepam tidak menurunkan skor, tetapi jenis kesalahannya bergeser. (tunjuk sel REM → N2) REM yang terbaca N2 naik dari 11 menjadi 21 persen, sehingga sensitivitas REM turun dari 85 menjadi 77 persen. Pergeseran ini terjadi pada 16 dari 22 subjek. Analisis ini eksploratif.

### S20 · Diskusi: kegagalan per subjek [10:55]

Sekarang Diskusi. Pada tiga subjek yang gagal, kesalahannya terpusat pada pasangan kelas tertentu.

(tunjuk kolom kiri) Pada subjek 36 dan 25, N3 hampir semuanya terbaca N2; mungkin normalisasi per rekaman menghapus amplitudo gelombang lambat. Bobot kelas kurang meyakinkan sebagai penyebab, karena CNN menebak N3 hampir sesering porsi sebenarnya. (kolom tengah) Pada subjek 36, REM tidak pernah diprediksi; amplitudo EOG rekaman ini paling kecil dari 153 rekaman. (kolom kanan) Pada subjek 17, Wake sering terbaca REM; terjaga yang tenang mungkin menyerupai REM. Semua ini dugaan dan belum kami uji.

### S21 · Diskusi: kemungkinan penyebab hasil lain [11:30]

(tunjuk kiri atas) Bi-LSTM penting karena pakar sendiri memakai *epoch* tetangga. (kanan atas) Focal loss tidak membantu karena N1 sulit akibat labelnya ambigu, bukan karena jumlahnya sedikit; kappa antarpakar untuk N1 hanya 0,24. (kiri bawah) Kebocoran CNN lebih besar mungkin karena kapasitas atau konteksnya. (kanan bawah) Temazepam menaikkan aktivitas *spindle*, sehingga REM diduga terbaca N2. (tunjuk baris bawah) Skor ST tidak turun mungkin karena basis data dan aturan penilaiannya sama dengan data latih.

### S22 · Kesimpulan [12:15]

Rangkumannya (tunjuk P1–P4 berurutan):
- P1: model lebih baik secara gabungan dan pada 48 dari 78 subjek, tetapi rerata per subjek belum terbukti.
- P2: konteks waktu satu-satunya komponen yang terbukti penting.
- P3: pembagian acak menambah sampai sepuluh poin palsu.
- P4: model bertahan di perangkat lain, tetapi obat tidur menggeser kesalahannya.

(tunjuk bawah) Keterbatasan kami: ablasi hanya pada 20 subjek muda, dan ST masih dari basis data yang sama. Langkah berikutnya: ablasi pada 78 subjek dan menguji penyebab kegagalan per subjek.

### S23 · Terima kasih [12:35]

Terima kasih atas perhatiannya. Kami siap menerima pertanyaan.

---

## Pemeriksaan durasi

Jumlah kata dihitung otomatis dari catatan pembicara, tanpa petunjuk dalam kurung. Skrip pembangun dek menolak naskah yang melewati 13 menit. Latihan dengan stopwatch tetap diperlukan. Bila latihan melewati 13 menit, kalimat yang paling aman dipotong adalah kalimat terakhir S11, S14, dan S17.

| Presenter | Slide | Rencana | Kata |
|---|---|---|---|
| P1 | 1–7 | 0:00–3:55 | 393 |
| P2 | 8–15 | 3:55–8:10 | 417 |
| P3 | 16–23 | 8:10–12:35 | 430 |
| **Total** | 1–23 | 0:00–12:35 | 1240 |

Slide 24–31 adalah cadangan untuk tanya-jawab dan tidak dibawakan; catatannya ada di PPTX.
