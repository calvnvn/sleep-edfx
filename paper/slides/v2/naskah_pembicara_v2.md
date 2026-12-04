# Naskah pembicara (dek v2 navy)

Naskah ini mengikuti dek Canva v2 (`DAHcvfcjwGY`), yang terdiri atas 19 slide utama dan 8 slide cadangan. Target durasi 13 menit, dengan laju sekitar 115–120 kata per menit. Tanda waktu `[m:ss]` adalah waktu kumulatif di akhir setiap slide. Presenter masih ditulis P1–P3 sampai nama ditetapkan di Tahap 7.

Konvensi:
- **Tebal** menandai kata yang ditekankan.
- "(tunjuk)" berarti menunjuk bagian visual tertentu di slide.
- Angka diucapkan dibulatkan bila tidak mengubah makna.
- Setiap slide hasil menyebut notebook sumbernya. Sebutkan nomor notebook itu secara lisan, karena dosen ingin melihat dengan jelas apa yang dikerjakan kelompok.

Pembagian presenter:

| Presenter | Slide | Isi | Rencana waktu |
|---|---|---|---|
| P1 | 1–5 | Pembuka, latar belakang, data, alur, *pre-processing* | 0:00–4:00 |
| P2 | 6–12 | *Baseline*, arsitektur, protokol evaluasi, hasil utama, literatur | 4:00–8:45 |
| P3 | 13–19 | Ablasi, kebocoran data, uji eksternal, kesimpulan | 8:45–13:00 |

---

## P1 · Slide 1–5 (sekitar 4 menit)

### Slide 1 · Judul [0:20]

Selamat pagi/siang, Bapak dan teman-teman. Kami Kelompok 8. Hari ini kami membawakan klasifikasi tahap tidur otomatis dengan CNN multi-cabang dan Bi-LSTM. Fokus kami bukan arsitektur baru, melainkan **evaluasi yang jujur** dan uji pada data dari perangkat lain.

### Slide 2 · Latar belakang dan pertanyaan penelitian [1:30]

(tunjuk kolom kiri) Rekaman satu malam dibagi menjadi potongan tiga puluh detik yang disebut *epoch*. Setiap *epoch* diberi satu dari lima label: Wake, N1, N2, N3, atau REM. Di klinik, pekerjaan ini dilakukan manual, sehingga padat karya dan lambat.

Hasilnya pun tidak sepenuhnya konsisten. Kesepakatan antarpakar secara umum hanya **82,6 persen**, dan untuk N1 hanya 63 persen. Angka ini menjadi plafon yang realistis bagi model otomatis. Di sisi lain, banyak model *deep learning* melaporkan skor tinggi, tetapi sering dievaluasi dengan pembagian data yang bocor dan jarang diuji pada data dari perangkat lain.

(tunjuk kolom kanan) Karena itu kami merumuskan empat pertanyaan:
- **P1**: apakah CNN + Bi-LSTM lebih baik daripada *baseline* fitur buatan tangan bila dinilai per subjek?
- **P2**: komponen mana yang benar-benar berpengaruh?
- **P3**: seberapa besar skor menggelembung bila data dibagi acak per *epoch*?
- **P4**: apakah model tetap akurat pada perangkat lain dan di bawah obat tidur?

Keempatnya akan kami jawab berurutan.

### Slide 3 · Data: Sleep-EDF Expanded (notebook 01) [2:25]

Kami memakai Sleep-EDF Expanded dari PhysioNet. (tunjuk tabel) Ada tiga kelompok data.
- **SC-78**: 153 rekaman dari 78 subjek berusia 25 sampai 101 tahun, untuk evaluasi utama.
- **SC-20**: 20 subjek termuda, untuk pengembangan dan ablasi.
- **ST**: 22 subjek dari perangkat lain, masing-masing satu malam plasebo dan satu malam temazepam. Data ini **tidak pernah dipakai untuk melatih atau memilih model**.

(tunjuk grafik) Grafik ini keluaran notebook 01. Rekaman SC rata-rata berdurasi hampir 23 jam, sehingga didominasi Wake. Karena itu kami hanya mengambil tiga puluh menit sebelum sampai tiga puluh menit sesudah periode tidur. Porsi Wake turun dari 68,8 persen menjadi 33,7 persen.

### Slide 4 · Alur penelitian [3:05]

(tunjuk baris atas) Ini alur kerja kami, sama dengan Gambar 1 di makalah. Data Sleep Cassette diberi label, dipotong, difilter, dan dinormalisasi. Setelah itu data dipakai oleh dua model: *baseline* GBDT dan CNN + Bi-LSTM.

(tunjuk baris bawah) Data Sleep Telemetry diolah dengan cara yang identik. Model akhir yang konfigurasinya **sudah dikunci** lalu diuji sekali saja, tanpa penyetelan apa pun. Delapan notebook kami mengikuti urutan alur ini.

### Slide 5 · *Pre-processing* sinyal (notebook 02) [4:00]

Notebook 02 mengubah rekaman mentah menjadi *epoch* yang siap dipakai. Ada empat langkah:
- label lama standar R&K dipetakan ke AASM, dengan N3 dan N4 digabung;
- rekaman dipotong di sekitar periode tidur;
- EEG dan EOG difilter 0,3 sampai 35 Hz, lalu semua sinyal dinormalisasi per rekaman;
- mutu diperiksa. Hasilnya 195.469 *epoch* berlabel.

(tunjuk kolom REM, baris EMG) Perhatikan sinyal otot di baris paling bawah: saat REM, EMG **hampir datar** karena otot melemas, sedangkan gelombang EEG-nya mirip N1 atau N2. Itu alasan kami memakai EOG dan EMG, bukan EEG saja. Selanjutnya [P2] akan menjelaskan model dan cara kami menilainya.

---

## P2 · Slide 6–12 (sekitar 4,75 menit)

### Slide 6 · *Baseline* GBDT (notebook 03) [4:40]

Terima kasih. Sebagai pembanding, kami sengaja membuat *baseline* yang **kuat, bukan yang lemah**. Notebook 03 menghitung 33 fitur buatan tangan per *epoch*, seperti daya relatif pita frekuensi dan *kurtosis*. Fitur dua *epoch* sebelum dan sesudahnya ikut ditambahkan, sehingga *baseline* juga punya sedikit konteks.

Skornya 79,2 di SC-20 dan 76,5 di SC-78. (tunjuk grafik) Grafik ini menunjukkan sinyal yang paling diandalkan: EEG Fpz-Cz, lalu Pz-Oz, EOG, dan terakhir EMG.

### Slide 7 · Arsitektur CNN + Bi-LSTM (notebook 04) [5:30]

(tunjuk tiga cabang) Model kami punya **satu cabang CNN untuk setiap sinyal**. Cabang EEG dan EOG memakai dua ukuran *kernel*: yang kecil menangkap pola cepat seperti *spindle*, yang besar menangkap gelombang lambat. Keluaran ketiga cabang digabung menjadi 224 angka per *epoch*.

(tunjuk Bi-LSTM) Lalu Bi-LSTM membaca **20 *epoch* berurutan, sekitar sepuluh menit**, dari dua arah. Cara ini mirip pakar yang ikut melihat *epoch* sebelum dan sesudahnya. Totalnya sekitar 1,09 juta parameter, dan hampir 70 persen di antaranya berada di Bi-LSTM.

### Slide 8 · Protokol evaluasi [6:15]

Bagian ini menurut kami yang terpenting, karena di sinilah angka bisa menipu. (tunjuk skema) Setiap kotak adalah satu subjek. Subjek uji, yang berwarna gelap, **tidak pernah terlihat saat pelatihan**, dan penghentian dini memakai subjek validasi yang terpisah.

Setiap konfigurasi diulang dengan tiga *seed*. Perbandingan dilakukan per subjek dengan interval kepercayaan *bootstrap*, uji Wilcoxon, dan koreksi Holm. (tunjuk tabel kanan) Totalnya **787 model** dilatih dan sekitar 238 ribu *epoch* dinilai, dengan sekitar dua puluh jam GPU.

### Slide 9 · Hasil utama (notebook 04 dan 05) [7:05]

Sekarang jawaban P1. (tunjuk baris SC-78) Pada 78 subjek, *macro-F1* CNN + Bi-LSTM **78,0** dibandingkan 76,5 untuk *baseline*, dan kappa 0,774 dibandingkan 0,739.

(tunjuk kartu tengah) Dinilai per subjek, CNN lebih baik pada **48 dari 78 subjek**, dan uji Wilcoxon bermakna. (tunjuk kartu kanan) Namun rerata selisih per subjek, +1,06, masih punya interval yang memuat nol. Jadi kami tidak menyebutnya unggul pasti: model lebih baik untuk kebanyakan subjek, tetapi belum untuk setiap orang.

### Slide 10 · *Macro-F1* per subjek (notebook 05) [7:40]

(tunjuk grafik kiri) Setiap titik adalah satu subjek; titik di atas garis berarti CNN lebih baik. Sebagian besar titik ada di atas garis, tetapi ada **tiga kegagalan besar**. Subjek 36, misalnya, turun 25 poin. Tiga titik inilah yang menarik rerata ke bawah.

(tunjuk grafik kanan) Selisihnya tidak berpola terhadap usia, tetapi skor kedua model sama-sama menurun pada subjek yang lebih tua.

### Slide 11 · Matriks konfusi (notebook 05) [8:10]

Matriks ini dibaca per baris: dari semua *epoch* yang menurut pakar N2, berapa persen yang ditebak N2. (tunjuk matriks kanan, warna biru) CNN lebih baik pada N2, dari 77 menjadi 87 persen, dan pada Wake. (tunjuk sel merah) Sebaliknya, CNN lebih sering membaca N3 sebagai N2, karena *baseline* memakai bobot kelas sedangkan CNN tidak. N1 tetap paling sulit bagi kedua model, polanya mirip ketidaksepakatan antarpakar.

### Slide 12 · Posisi terhadap literatur [8:45]

(tunjuk baris yang disorot) Dibandingkan model terbitan yang juga dinilai per subjek pada SC-78, skor kami **setara, bukan unggul**. F1 untuk N1, 52,7, termasuk kelompok atas. Angka antarbaris tidak sepenuhnya sebanding, karena jumlah *fold*, sinyal masukan, dan cara memilih titik henti berbeda. Lalu, komponen mana yang sebenarnya penting? [P3] akan melanjutkan.

---

## P3 · Slide 13–19 (sekitar 4,25 menit)

### Slide 13 · Ablasi pada SC-20 (notebook 06) [9:35]

Terima kasih. Untuk P2, notebook 06 melepas atau mengganti satu komponen setiap kali pada 20 subjek, masing-masing tiga *seed*. (tunjuk baris yang disorot) Hanya satu yang bermakna setelah koreksi Holm: **tanpa Bi-LSTM, skor turun 2,34 poin**, dan hanya 3 dari 20 subjek yang lebih baik tanpanya.

Hasil negatifnya juga penting. Jendela 10, 20, atau 30 *epoch* hasilnya sama. *Focal loss* dan bobot kelas **tidak membantu**. Memakai EEG saja turun 1,75 poin, tetapi tidak bermakna setelah koreksi.

### Slide 14 · Peran konteks waktu (notebook 06) [10:15]

(tunjuk grafik kiri) Dengan satu *epoch* saja, skor 77,6. Dengan 10 *epoch* naik ke 80,1, dan jendela yang lebih panjang tidak menambah. (tunjuk grafik kanan) Tanpa konteks, hipnogram model berganti tahap **19,5 kali per jam**, sedangkan pakar hanya 12,3. Dengan Bi-LSTM menjadi 10,6. Jadi jawaban P2: **konteks waktu adalah kuncinya**.

### Slide 15 · Kebocoran data (notebook 06) [11:00]

Untuk P3, kami sengaja meniru kesalahan yang umum di literatur. Data, model, dan hiperparameternya sama; yang berbeda hanya cara membagi data. (tunjuk batang oranye) Bila dibagi acak per *epoch*, skor CNN melonjak dari 80,4 ke 90,6, atau **sepuluh poin palsu**. Pada GBDT kenaikannya tujuh poin.

Penyebabnya, *epoch* tetangga dari malam yang sama masuk ke data latih dan data uji sekaligus, sehingga model seolah sudah melihat soal ujian. Jadi angka dari pembagian per *epoch* tidak bisa dibandingkan langsung dengan evaluasi per subjek.

### Slide 16 · Uji eksternal *zero-shot* (notebook 07 dan 08) [11:45]

Untuk P4, model akhir dilatih pada 70 subjek SC lalu diuji langsung di Sleep Telemetry, **tanpa penyetelan**. Notebook 07 mengolah ST secara identik dan notebook 08 menjalankan ujinya.

(tunjuk kartu kiri) *Macro-F1* di ST **79,0**. Pada kelompok usia yang sama, skornya sama dengan SC, yaitu 80,4. (tunjuk kartu tengah) Memakai EOG dan EMG menaikkan skor 3,17 poin, pada 20 dari 22 subjek. (tunjuk kartu kanan) Sebagai catatan jujur, keunggulan CNN atas GBDT di ST tidak bermakna setelah koreksi.

### Slide 17 · Plasebo vs temazepam (notebook 08) [12:25]

Secara rata-rata, temazepam tidak menurunkan skor. Tetapi **jenis kesalahannya bergeser**. (tunjuk sel merah pada matriks kanan) REM yang terbaca N2 naik dari 11 menjadi 21 persen, sehingga sensitivitas REM turun dari 85 menjadi 77 persen. Pergeseran ini terjadi pada 16 dari 22 subjek, dan analisisnya eksploratif. Dugaan kami, temazepam menambah aktivitas *spindle* yang khas N2, tetapi dugaan ini **belum kami uji**.

### Slide 18 · Kesimpulan [12:55]

Sebagai rangkuman (tunjuk P1–P4 berurutan):
- **P1**: model lebih baik secara gabungan dan pada 48 dari 78 subjek, tetapi rerata per subjek belum terbukti.
- **P2**: konteks waktu adalah satu-satunya komponen yang terbukti penting.
- **P3**: pembagian acak menambah sampai sepuluh poin palsu, jadi evaluasi per subjek wajib.
- **P4**: model bertahan di perangkat lain, tetapi obat tidur menggeser kesalahannya.

Keterbatasan kami: ablasi hanya pada 20 subjek muda, tiga kegagalan besar belum diselidiki, dan ST masih dari basis data yang sama.

### Slide 19 · Terima kasih [13:00]

Terima kasih atas perhatiannya. Kami siap menerima pertanyaan.

---

## Slide cadangan untuk tanya jawab

Slide cadangan hanya dibuka bila ditanya. Petunjuk pertanyaan yang cocok:

| Slide | Isi | Buka bila ditanya tentang |
|---|---|---|
| 20 | Hiperparameter dan pengaturan pelatihan | *optimizer*, *learning rate*, *dropout*, ukuran *batch*, alasan memakai *cross-entropy* tanpa bobot |
| 21 | Contoh hipnogram SC4001E (notebook 04) | wujud keluaran model untuk satu malam |
| 22 | Kurva pelatihan SC-78 (notebook 05) | *overfitting*, kapan penghentian dini terjadi |
| 23 | Ablasi sinyal masukan (notebook 06) | perlunya EOG dan EMG, perbandingan per sinyal dengan GBDT |
| 24 | Spektrum daya SC vs ST (notebook 07) | perbedaan perangkat, efek temazepam pada sinyal |
| 25 | REM yang terbaca N2 per subjek (notebook 08) | apakah pergeseran REM ke N2 konsisten antarsubjek |
| 26 | Kelompok usia dan kegagalan per subjek (notebook 05 dan 08) | pengaruh usia, subjek yang gagal |
| 27 | Rujukan utama | sumber angka literatur |

Jawaban lengkap untuk setiap pertanyaan ada di `paper/slides/tanya_jawab.md`. Nomor slide di berkas itu masih mengikuti dek v1.

---

## Pemeriksaan durasi

Jumlah kata dihitung otomatis dengan menghitung isi di bawah setiap judul slide, tidak termasuk petunjuk "(tunjuk …)" dan penanda presenter. Latihan dengan stopwatch tetap diperlukan, karena jeda saat menunjuk grafik dan pergantian presenter ikut memakan waktu. Bila lewat 14 menit, potong paragraf kedua slide 10, kalimat terakhir slide 11, dan paragraf kedua slide 15.

| Presenter | Slide | Rencana | Kata | Perkiraan bicara (115–120 kata/menit) |
|---|---|---|---|---|
| P1 | 1–5 | 0:00–4:00 | 430 | 3,6–3,7 menit |
| P2 | 6–12 | 4:00–8:45 | 432 | 3,6–3,8 menit |
| P3 | 13–19 | 8:45–13:00 | 400 | 3,3–3,5 menit |
| **Total** | 19 | 13:00 | 1.262 | 10,5–11,0 menit, ditambah sekitar 1–1,5 menit jeda menunjuk grafik dan pergantian presenter |
