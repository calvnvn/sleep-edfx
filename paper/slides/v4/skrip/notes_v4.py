# Speaker notes for slide_v4 (Revisi R1). Keys = new slide index.
# NOTES[i] = full body (replaces old notes); NOTES[("edit", i)] = [(old, new)] applied to the old body.
# HEADERS[i] = (presenter, title); the build script adds the cumulative time stamp [m:ss].

HEADERS = {
    1: ("P1", "Judul"),
    2: ("P1", "Masalah dan risiko"),
    3: ("P1", "Solusi yang ada dan perbandingannya"),
    4: ("P1", "Lima celah dan risikonya"),
    5: ("P1", "Rumusan masalah, tujuan, dan kontribusi"),
    6: ("P1", "Data: Sleep-EDF Expanded (notebook 01)"),
    7: ("P1", "Alur penelitian"),
    8: ("P2", "Pre-processing sinyal (notebook 02)"),
    9: ("P2", "Baseline GBDT (notebook 03)"),
    10: ("P2", "Arsitektur CNN + Bi-LSTM (notebook 04)"),
    11: ("P2", "Evaluasi yang jujur"),
    12: ("P2", "Hasil utama (notebook 04 dan 05)"),
    13: ("P2", "Macro-F1 per subjek (notebook 05)"),
    14: ("P2", "Matriks konfusi (notebook 05)"),
    15: ("P2", "Ablasi pada SC-20 (notebook 06)"),
    16: ("P3", "Peran konteks waktu (notebook 06)"),
    17: ("P3", "Kebocoran data (notebook 06)"),
    18: ("P3", "Uji eksternal zero-shot (notebook 07 dan 08)"),
    19: ("P3", "Plasebo vs temazepam (notebook 08)"),
    20: ("P3", "Diskusi: kegagalan per subjek"),
    21: ("P3", "Diskusi: kemungkinan penyebab hasil lain"),
    22: ("P3", "Kesimpulan"),
    23: ("P3", "Terima kasih"),
}

NOTES = {
    1: """Selamat pagi/siang, Bapak dan teman-teman. Kami Kelompok 8. Kami membawakan klasifikasi tahap tidur otomatis dengan CNN multi-cabang dan Bi-LSTM. Fokusnya bukan arsitektur baru, melainkan evaluasi yang jujur.""",

    2: """Rekaman tidur dibagi menjadi epoch tiga puluh detik, lalu setiap epoch diberi satu dari lima tahap tidur. Penilaian ini menjadi dasar diagnosis gangguan tidur, tetapi dikerjakan manual: padat karya dan mahal.

(tunjuk angka) Hasilnya pun tidak konsisten: kesepakatan antarpakar 82,6 persen, dan untuk N1 hanya 63 persen.

(tunjuk kartu kanan) Risikonya dua: penilaian manual tidak dapat melayani jutaan penderita gangguan tidur, dan subjektivitas penilai ikut terbawa ke model yang dilatih dari label pakar. Karena itu, kesepakatan antarpakar menjadi acuan yang wajar.""",

    3: """Solusi yang umum adalah deep learning: CNN membaca satu epoch, lalu RNN atau Transformer membaca urutannya. (tunjuk tabel) Ada yang memakai EEG saja, seperti DeepSleepNet dan AttnSleep, ada yang menambah EOG atau EMG, seperti CMT dan MMASleepNet.

(tunjuk angka kanan) Dinilai per subjek pada 78 subjek, macro-F1-nya hanya 71,8 sampai 79,5, dan F1 N1 tetap terendah. Dua baris yang disorot adalah hasil kami; kami bahas di bagian Hasil.""",

    4: """Dari perbandingan itu ada lima celah. (tunjuk kolom 1 sampai 5) Kebanyakan studi memakai EEG saja; N1 tetap terlemah; komponen jarang diuji satu per satu; sebagian studi membagi data per epoch sehingga bocor; dan belum ada uji tanpa penyetelan pada rekaman di bawah obat tidur.

(tunjuk kotak gelap) Akibatnya, REM mudah tertukar dengan N1 dan Wake, dan angka yang bocor tampak lebih baik daripada kenyataan. Risiko lainnya tertulis di bawah setiap celah, dan tanda panah menunjukkan pertanyaan penelitian yang menjawabnya.""",

    5: """Karena itu kami tidak mengusulkan arsitektur baru. Kami mengevaluasi secara terkontrol satu rancangan yang lazim: CNN multi-cabang untuk EEG, EOG, dan EMG, digabung dengan Bi-LSTM.

(tunjuk kanan) Empat tujuannya: membandingkan dengan baseline per subjek, mengukur kontribusi komponen, mengukur kebocoran, dan menguji tanpa penyetelan. (tunjuk daftar kontribusi) Kontribusi kami ada pada cara evaluasinya.""",

    6: """Kami memakai Sleep-EDF Expanded. (tunjuk tabel) SC-78, yaitu 153 rekaman dari 78 subjek, untuk evaluasi utama. SC-20, 20 subjek termuda, untuk ablasi. ST, 22 subjek dari perangkat lain dengan satu malam plasebo dan satu malam temazepam, tidak pernah dipakai untuk melatih atau memilih model.

(tunjuk grafik) Rekaman SC didominasi Wake, jadi kami hanya mengambil tiga puluh menit sebelum dan sesudah periode tidur. Porsi Wake turun dari 68,8 menjadi 33,7 persen.""",

    7: """(tunjuk baris atas) Data Sleep Cassette diberi label, dipotong, difilter, dan dinormalisasi, lalu dipakai oleh dua model: baseline GBDT dan CNN + Bi-LSTM.

(tunjuk baris bawah) Sleep Telemetry diolah dengan cara yang identik, lalu model akhir yang sudah dikunci diuji sekali saja. Selanjutnya [P2] menjelaskan pengolahan sinyal dan model.""",

    8: """Terima kasih. Pre-processing punya empat langkah: label R&K dipetakan ke AASM dengan N3 dan N4 digabung, rekaman dipotong, sinyal difilter dan dinormalisasi per rekaman, lalu mutunya diperiksa. Hasilnya 195.469 epoch.

(tunjuk kolom REM, baris EMG) Saat REM, EMG hampir datar sedangkan EEG-nya mirip N1 atau N2. Itu alasan kami memakai EOG dan EMG.""",

    9: """Baseline kami sengaja dibuat kuat: GBDT dengan 33 fitur buatan tangan per epoch, ditambah fitur dua epoch tetangga. Skornya 79,2 di SC-20 dan 76,5 di SC-78. (tunjuk grafik) Sinyal yang paling diandalkan adalah EEG Fpz-Cz, lalu Pz-Oz, EOG, dan EMG.""",

    10: """(tunjuk tiga cabang) Setiap sinyal punya cabang CNN sendiri. Kernel kecil menangkap pola cepat seperti spindle, kernel besar menangkap gelombang lambat. Hasilnya 224 angka per epoch.

(tunjuk Bi-LSTM) Lalu Bi-LSTM membaca 20 epoch, sekitar sepuluh menit, dari dua arah, mirip pakar yang melihat epoch tetangga. Totalnya sekitar 1,09 juta parameter.""",

    11: """Bagian ini penting karena di sinilah angka bisa menipu. Pertama, semua rekaman satu orang berada di satu sisi pembagian, jadi subjek uji tidak pernah dilihat saat latihan, dan penghentian dini memakai subjek validasi yang terpisah. Kedua, setiap konfigurasi dijalankan dengan tiga seed, karena selisih antar-seed bisa sebesar selisih antarmodel. Ketiga, perbandingan dilakukan per subjek dengan interval kepercayaan bootstrap, uji Wilcoxon, dan koreksi Holm, karena kami menguji banyak perbandingan sekaligus.""",

    12: """Sekarang hasil, berurutan dari P1 sampai P4. (tunjuk baris SC-78) Pada 78 subjek, macro-F1 CNN + Bi-LSTM 78,0, baseline 76,5; kappa 0,774 dibandingkan 0,739.

(tunjuk angka tengah) CNN lebih baik pada 48 dari 78 subjek, dan uji Wilcoxon bermakna. (tunjuk angka kanan) Namun interval rerata selisih per subjek, +1,06, masih memuat nol. Jadi model lebih baik untuk kebanyakan subjek, tetapi belum untuk setiap orang.""",

    13: """(tunjuk grafik kiri) Setiap titik adalah satu subjek; di atas garis berarti CNN lebih baik. Kebanyakan di atas garis, tetapi ada tiga kegagalan besar, misalnya subjek 36 turun 25 poin. Tiga titik inilah yang menarik rerata ke bawah; kemungkinan penyebabnya kami bahas di Diskusi. (tunjuk grafik kanan) Skor kedua model sama-sama menurun pada subjek yang lebih tua.""",

    14: """Matriks dibaca per baris: dari semua epoch yang menurut pakar N2, berapa persen yang ditebak N2. (tunjuk matriks kanan) CNN lebih baik pada N2, dari 77 menjadi 87 persen, dan pada Wake. (tunjuk sel N3 → N2) Sebaliknya, CNN lebih sering membaca N3 sebagai N2; kemungkinan penyebabnya kami bahas di Diskusi. N1 tetap tersulit bagi kedua model, polanya mirip ketidaksepakatan antarpakar.""",

    15: """Untuk P2, kami melepas atau mengganti satu komponen setiap kali pada 20 subjek, masing-masing tiga seed. (tunjuk baris yang disorot) Hanya satu yang bermakna setelah koreksi Holm: tanpa Bi-LSTM, skor turun 2,34 poin, dan hanya 3 dari 20 subjek yang lebih baik tanpanya. Panjang jendela, focal loss, dan bobot kelas tidak membantu. EEG saja turun 1,75 poin, tetapi tidak bermakna. Selanjutnya [P3].""",

    16: """Terima kasih. (tunjuk grafik kiri) Dengan satu epoch, skornya 77,6; dengan 10 epoch naik ke 80,1, lalu mendatar. (tunjuk grafik kanan) Tanpa konteks, model berganti tahap 19,5 kali per jam, pakar 12,3, dan dengan Bi-LSTM 10,6. Jadi jawaban P2: konteks waktu adalah kuncinya.""",

    17: """Untuk P3, kami meniru kesalahan yang umum di literatur: model dan data sama, hanya cara membaginya yang berbeda. (tunjuk titik biru muda) Bila dibagi acak per epoch, skor CNN melonjak dari 80,4 ke 90,6, sepuluh poin palsu. Epoch tetangga dari malam yang sama masuk ke data latih dan data uji, jadi model seolah sudah melihat soal ujian. Pada GBDT kenaikannya tujuh poin. Karena itu, angka dari pembagian per epoch tidak bisa dibandingkan langsung dengan evaluasi per subjek.""",

    18: """Untuk P4, model akhir dilatih pada 70 subjek SC, lalu diuji langsung di Sleep Telemetry tanpa penyetelan. (tunjuk angka kiri) Macro-F1-nya 79,0; pada kelompok usia yang sama skornya 80,4, sama dengan SC. (tunjuk angka tengah) EOG dan EMG menaikkan skor 3,17 poin, pada 20 dari 22 subjek. (tunjuk angka kanan) Keunggulan CNN atas GBDT di ST tidak bermakna setelah koreksi.""",

    19: """Secara rata-rata, temazepam tidak menurunkan skor, tetapi jenis kesalahannya bergeser. (tunjuk sel REM → N2) REM yang terbaca N2 naik dari 11 menjadi 21 persen, sehingga sensitivitas REM turun dari 85 menjadi 77 persen. Pergeseran ini terjadi pada 16 dari 22 subjek. Analisis ini eksploratif.""",

    20: """Sekarang Diskusi. Pada tiga subjek yang gagal, kesalahannya terpusat pada pasangan kelas tertentu.

(tunjuk kolom kiri) Pada subjek 36 dan 25, N3 hampir semuanya terbaca N2; mungkin normalisasi per rekaman menghapus amplitudo gelombang lambat. Bobot kelas kurang meyakinkan sebagai penyebab, karena CNN menebak N3 hampir sesering porsi sebenarnya. (kolom tengah) Pada subjek 36, REM tidak pernah diprediksi; amplitudo EOG rekaman ini paling kecil dari 153 rekaman. (kolom kanan) Pada subjek 17, Wake sering terbaca REM; terjaga yang tenang mungkin menyerupai REM. Semua ini dugaan dan belum kami uji.""",

    21: """(tunjuk kiri atas) Bi-LSTM penting karena pakar sendiri memakai epoch tetangga. (kanan atas) Focal loss tidak membantu karena N1 sulit akibat labelnya ambigu, bukan karena jumlahnya sedikit; kappa antarpakar untuk N1 hanya 0,24. (kiri bawah) Kebocoran CNN lebih besar mungkin karena kapasitas atau konteksnya. (kanan bawah) Temazepam menaikkan aktivitas spindle, sehingga REM diduga terbaca N2. (tunjuk baris bawah) Skor ST tidak turun mungkin karena basis data dan aturan penilaiannya sama dengan data latih.""",

    22: """Rangkumannya (tunjuk P1–P4 berurutan):
- P1: model lebih baik secara gabungan dan pada 48 dari 78 subjek, tetapi rerata per subjek belum terbukti.
- P2: konteks waktu satu-satunya komponen yang terbukti penting.
- P3: pembagian acak menambah sampai sepuluh poin palsu.
- P4: model bertahan di perangkat lain, tetapi obat tidur menggeser kesalahannya.

(tunjuk bawah) Keterbatasan kami: ablasi hanya pada 20 subjek muda, dan ST masih dari basis data yang sama. Langkah berikutnya: ablasi pada 78 subjek dan menguji penyebab kegagalan per subjek.""",

    23: """Terima kasih atas perhatiannya. Kami siap menerima pertanyaan.""",

    30: """Cadangan: kelompok usia dan kegagalan per subjek (notebook 05 dan 08).

Pada usia yang sama, skor ST tidak lebih rendah daripada SC. Kemungkinan penyebab tiga kegagalan besar di SC-78 dibahas di slide Diskusi.

Pertanyaan 9 (P3): Apa yang terjadi pada subjek yang gagal, misalnya subjek 36?
Pada subjek 36, skor turun dari 67,1 menjadi 42,1. REM tidak pernah diprediksi dan hampir semua N3 terbaca N2. Kemungkinan penyebabnya normalisasi per rekaman dan masalah kanal EOG, yang amplitudonya paling kecil dari 153 rekaman; keduanya belum kami uji.""",

}
