# Tindak lanjut telaah R1–R3 (Tahap 4.4)

Diperbarui: 3 Desember 2026. Sumber temuan: `R1_metodologi.md` (25 temuan), `R2_isi.md` (28 temuan dan 3 catatan), `R3_bahasa.md` (20 temuan). Status: **D** = diperbaiki, **S** = diperbaiki sebagian, **T** = ditolak (dengan alasan), **U** = ditunda.

Ringkasan: dari 73 temuan, 69 diperbaiki dan 4 diperbaiki sebagian (R1-13, R1-24, R3-13, R3-19). Tidak ada temuan yang ditolak seluruhnya; butir yang ditolak di dalam R1-13 dan R3-19 diberi alasan. Enam analisis tambahan yang bersifat opsional ditunda. Tidak ada temuan yang menuntut eksperimen baru.

## 1. Temuan kritis

| ID | Status | Tindakan |
|---|---|---|
| R1-01 | D (analisis opsional U) | "Setara" dan "tidak kehilangan akurasi" diganti dengan "tidak terlihat lebih rendah" atau "hampir sama", disertai jumlah subjek per kelompok, catatan bahwa perbandingan bersifat deskriptif, dan catatan bahwa angka SC berasal dari model validasi silang (abstrak, Hasil 4.5, Diskusi P4 dan 5.6, Kesimpulan). IK *bootstrap* ST − SC per kelompok usia ditunda. |
| R1-02 | D | Klaim "hanya konteks waktu" dibatasi pada ablasi SC-20 dengan 20 subjek muda. Hasil ST (+3,17 untuk EOG/EMG) ditambahkan di abstrak, P2, dan Kesimpulan. |
| R1-03 | D | Metode (paragraf pembuka) kini menyebut pemeriksaan kesetaraan ST yang memakai label, serta tiga keputusan yang lahir darinya (tiruan *envelope* EMG, aturan EEG datar, dan penggantian pembanding EEG + EOG menjadi EEG saja). Ambang EEG datar (SD Fpz-Cz < 0,05 IQR) ditambahkan. Keterangan Gambar 1 dan butir keterbatasan disesuaikan. |
| R2-01 | D | Kalimat "EOG dan EMG ST diolah dengan tiruan perangkat" dibetulkan: hanya EMG yang ditiru (sama dengan R1-18 butir 3 dan R3-15 butir 4). |

## 2. Temuan sedang

| ID | Status | Tindakan |
|---|---|---|
| R1-04, R2-14, R2-15 | D (opsional U) | Abstrak menulis "(uji Wilcoxon, *p* = 0,005)". Metode menjelaskan bahwa Wilcoxon memakai peringkat sehingga dapat berbeda dari IK rerata dan dari hitungan subjek. Kalimat "hanya tiga peringkat negatif" diganti. Estimasi Hodges–Lehmann dan uji tanda ditunda. |
| R1-05, R2-07 | D | Paragraf baru di §Protokol: perbandingan konfirmatori, dua keluarga Holm, kontras 2×2 tanpa koreksi, perbandingan eksploratif, dan definisi "bermakna" (sesudah koreksi bila termasuk keluarga). Tabel skala: "Holm pada 2 keluarga". |
| R1-06 | D | "Membuang Bi-LSTM, yang menyediakan konteks antar-*epoch*" (Hasil, abstrak, Kesimpulan). Diskusi 5.2 menyebut bahwa sekitar 70% parameter ikut hilang dan bahwa pola kesalahan lebih sesuai dengan hilangnya konteks. Keterbatasan dan pekerjaan lanjutan (lengan berkapasitas setara) ditambahkan. |
| R1-07 | D | Metode menjelaskan mekanisme kebocoran (label disamarkan, sinyal tetap menjadi konteks, penghentian dini dari malam yang sama; diperiksa di `src/sleep_dl.py`). Diskusi menyebut dua penjelasan yang belum terpisah (kapasitas dan jangkauan konteks 20 vs ±2 *epoch*). Hasil menyebut bahwa selisih penggelembungan CNN dan GBDT tidak diuji. |
| R1-08 | D | Butir keterbatasan "Jendela analisis dan waktu nyata": jendela ditentukan dari hipnogram pakar. |
| R1-09 | D | Hasil: kegagalan "bukan akibat inisialisasi acak; pengaruh komposisi *fold* belum dapat disingkirkan". Metode: ketiga *seed* memakai *fold* dan subjek validasi yang sama. Butir keterbatasan "Asumsi uji statistik" ditambahkan. |
| R1-10 | D (opsional U) | Metode: CE dipilih otomatis dengan MF1 validasi (praktis seri), dan data uji SC-20 tidak dipakai. Alasan "lebih stabil antar-*seed*" dihapus. Ablasi dinyatakan dijalankan sesudah hasil SC-78. Uji kepekaan pada 58 subjek di luar SC-20 ditunda. |
| R1-11 | D | Hasil 4.5: F1-Wake lebih rendah, tetapi sensitivitas Wake hampir sama (89,8–91,4% vs 92,0%), sehingga penurunan F1 terutama mencerminkan prevalensi. Diskusi 5.6 menambahkan satu kalimat tentang komposisi kelas. |
| R1-12 | D (opsional U) | Abstrak menambahkan "Secara deskriptif". Diskusi menambahkan penjelasan alternatif (kontinuitas REM pada aturan R&K), mengganti "berasal dari data" dengan "tidak khas satu arsitektur", dan menyebut perbedaan populasi dan dosis Plante dkk. Hitungan subjek dengan REM → N2 naik dan uji per subjek ditunda. |
| R1-13 | S | Ditambahkan: nilai *seed* (0, 1, 2), pembagian *fold* yang sama antar-*seed*, Wilcoxon dua sisi, ambang EEG datar ST, dan `GroupKFold`. **Ditolak:** tabel hiperparameter lengkap (menambah hampir setengah halaman, padahal panjang naskah sudah melebihi target) dan tautan repositori publik (keputusan ⏸3: "kode tersedia atas permintaan"). Bila kelompok ingin membuka repositori, cukup mengganti satu kalimat di `07_pernyataan.tex`. |
| R2-02 | D | Kontribusi butir 2: "konfigurasi model yang sama ... di SC-20". |
| R2-03 | D | Pendahuluan: "sembilan lengan ablasi atas empat faktor". Metode: pengecualian *focal loss* berbobot dinyatakan. |
| R2-04 | D | AttnSleep dipisahkan dari contoh pasangan pengode *epoch*–urutan. |
| R2-05 | D | Sitasi celah kelas minoritas dipecah per metode, dan bukti F1-N1 dirujuk ke Tabel 6. |
| R2-06 | D | Tinjauan menyebut Plante (15 mg, *open-label*) dan ringkasan Palagini secara utuh (termasuk penekanan REM, bukti dari studi kecil). Diskusi menyebut bahwa literatur tidak seragam. |
| R2-08 | D | P1 menyebut *p* ST sebelum dan sesudah koreksi. |
| R2-09, R1-20 | D | Rasio ketimpangan kini memakai SC-20 (N2 42,1%, N1 6,6%, sekitar enam kali); SC-78 disebut sebagai pelengkap. |
| R2-10 | D | "Hingga 3 poin" dibatasi pada SC-78; selisih SC-20 AttnSleep (78,1 vs 71,35) ditambahkan. Fakta baru **LIT-09e** di `fakta_angka.md`. |
| R2-11 | D | Catatan kaki c Tabel 6 kini: "Titik penghentian pelatihan atau hiperparameter dipilih dengan *fold* uji", diterapkan pada EEGSNet, kedua baris AttnSleep, dan CMT. `pradeepkumar2024toward` ditambahkan pada kalimat Diskusi. |
| R3-01, R3-02, R3-03 | D | MF1, SC/ST/SC-20/SC-78, CNN, RNN, Bi-LSTM, EEG/EOG/EMG, κ, MASS, GBDT, AUC, dan empat cara transformasi EMG didefinisikan saat pertama muncul. |
| R3-04 | D | Lima celah disajikan sebagai daftar butir, digabung dengan perbaikan R2-05 dan R2-25. |
| R3-05 | D | Padanan *data leakage* dan *early stopping* ditambahkan; "validasi silang per subjek" dan "pralatih" diseragamkan; "titik henti" diganti dengan "titik penghentian pelatihan". |
| R3-06 | D | "Model gagal besar pada beberapa subjek". |
| R3-07 | D | Abstrak Inggris ditulis ulang dari usulan R3, lalu disesuaikan dengan R1-01, R1-02, R1-06, R1-12, dan R2-13. |
| R3-09 | D | Penanda peran penulis diganti dengan inisial (J.F.C., A.V.A., R.H.P.H.) agar tidak bertabrakan dengan P1–P4. Isi peran tetap menunggu Tahap 7. |

## 3. Temuan kecil

| ID | Status | Tindakan |
|---|---|---|
| R1-14 | D | P4 memakai IK (+2,33 [−1,06; 5,68]). Hasil menyebut urutan kondisi 12/10. |
| R1-15 | D | "Arah keunggulan sama pada SC-78 (SC-20 bagiannya) dan pada ST". |
| R1-16, R2-28c | D | "Hal ini konsisten dengan dugaan ...; efek jumlah dan keragaman data latih tidak dapat dipisahkan"; *p* = 0,030 ditandai eksploratif. |
| R1-17, R2-28b | D | "Memperpanjang konteks di atas 5 menit tidak memberi tambahan yang terdeteksi" dengan IK ±0,8. |
| R1-18 | D | Tangga GBDT disebut tidak sepadan; F1-REM dengan EMG "tanpa uji"; EOG tidak ditiru. |
| R1-19 | D | "Lebih sesuai dijelaskan oleh bobot kelas"; N3 "hampir sama (73,7 ± 1,8 vs 74,6)". |
| R1-21 | D | MMASleepNet masuk kelompok "setara". Abstrak menyebut bahwa sebagian pembanding hanya memakai satu kanal EEG. |
| R1-22, R2-23 | D | Kontribusi butir 3 dan 4 dirumuskan ulang. Tabel skala: "subjek validasi terpisah di setiap *fold* untuk penghentian dini"; jumlah *seed*/*fold* diberi pengecualian. |
| R1-23 | D | Digabung ke butir keterbatasan "Asumsi uji statistik". IK BCa tidak dihitung. |
| R1-24 | S | "Korelasi mendekati nol" dan satuan subjek dipakai; label kelompok SC diberi catatan di Hasil dan Tabel 5. IK Fisher untuk *r* tidak ditambahkan agar tidak menambah angka baru tanpa ID fakta. |
| R1-25 | D | Setengah kalimat tentang pemakaian label SC-78 dalam pemilihan transformasi EMG. |
| R2-12 | D | Abstrak: "kesepakatan penilai dengan skor mayoritas". |
| R2-13 | D | Abstrak, P3, dan Kesimpulan menyebut bahwa angka 10,2 berasal dari SC-20. |
| R2-16 | D | "Subjek", bukan "rekaman" (digabung dengan R3-15 butir 1). |
| R2-17 | D | Teks: "kelompok termuda (SC 25–39, ST 18–39)". Tabel 5: catatan di keterangan. Label baris tabel tidak diubah karena berasal dari CSV kelompok usia. |
| R2-18 | D | "Hanya 62 di antaranya semula berlabel, semuanya Wake, dan sisanya memang tidak dinilai". |
| R2-19 | D | Usia ST diatribusikan ke lembar data subjek. |
| R2-20 | D | Definisi sensitivitas, *precision*, dan porsi prediksi, serta agregasi per *seed*, ditambahkan di §Protokol. |
| R2-21 | D | Tabel 3 mendefinisikan "Lebih baik"; Tabel 2: "Rerata durasi (jam)". |
| R2-22 | D | "SeqSleepNet, 3 *epoch*". |
| R2-24 | D | TinySleepNet: "satu lapis RNN"; SleepTransformer: "di bawah model pesaing" menurut penulisnya. |
| R2-25 | D | "Baru ditemukan pada sedikit studi, misalnya ..."; penanda REM dirujuk ke AASM. |
| R2-26 | D | Catatan bahwa himpunan data EEGSNet berbeda. |
| R2-27 | D | Titik acuan Phan dkk. ditambahkan (74,5 dari nol, 76,2 disetel ulang). |
| R2-28a | D | CMT: "walaupun model berurutan itu juga jauh lebih besar". |
| R3-08 | D | Semua butir diterapkan. |
| R3-10 | D | *kernel*, *macro-F1*, "dokumentasi basis data", "penilaian tahap tidur umum", `GroupKFold`. |
| R3-11 | D | "antarinstitusi", "antarrekaman". |
| R3-12 | D | Semua butir diterapkan. |
| R3-13 | S | Sebagian besar diterapkan. Beberapa kalimat sudah diganti lebih dulu oleh perbaikan R1/R2 (mis. kalimat kebocoran di Diskusi dan klaim "5 menit"). |
| R3-14 | D | "Salah diklasifikasikan sebagai" pada kemunculan pertama, lalu "terbaca sebagai" secara seragam. |
| R3-15 | D | Semua butir diterapkan. |
| R3-16 | D | Paragraf dipecah di Tinjauan 2.2, Metode 3.5 dan 3.6, Hasil 4.1, dan Diskusi 5.3; Diskusi 5.5 dipecah di bagian literatur REM. |
| R3-17 | D | Kalimat dipecah; saran ditulis dengan subjek. |
| R3-18 | D | Tanda petik LaTeX (\`\`...''). |
| R3-19 | S | Butir 1 dan 2 diterapkan. **Ditolak sebagian (butir 3):** "vs" dipertahankan di dalam tanda kurung dan tabel karena ringkas dan lazim di naskah ilmiah; di luar kurung dipakai "berbanding". |
| R3-20 | D | Semua butir diterapkan di `buat_tabel.py`; semua keterangan tabel kini diakhiri titik. Kolom kebocoran: "Per subjek" dan "Acak". |

## 4. Catatan di luar temuan

| Catatan | Status | Tindakan |
|---|---|---|
| R2/R1: legenda Gambar 5 tertimpa label S36 | D | Legenda dipindah ke atas sumbu dan dipendekkan ("CNN > GBDT (48)", "GBDT > CNN (30)"). |
| R2: label Gambar 6 "Semua sinyal − EEG saja" | D | Diseragamkan menjadi "CNN + Bi-LSTM − CNN EEG saja". |
| R2: `main.pdf` tidak dapat dibaca alat telaah | T | PDF tidak dienkripsi (pdfinfo dan pdftotext membacanya); kemungkinan keterbatasan alat baca subagen. Tidak ada tindakan. |

## 5. Ditunda (analisis opsional dari prediksi tersimpan)

1. IK *bootstrap* selisih ST − SC per kelompok usia (R1-01).
2. Estimasi Hodges–Lehmann dan uji tanda 48/78 (R1-04).
3. CNN − GBDT pada 58 subjek SC-78 di luar SC-20 (R1-10).
4. ~~Jumlah subjek ST dengan porsi REM → N2 naik dan uji Wilcoxon per subjek (R1-12).~~ **Dikerjakan** atas persetujuan pengguna (lihat §7).
5. Sebaran selisih per *fold* sebagai uji kepekaan independensi (R1-09).
6. IK BCa (R1-23).

Keenamnya dapat dihitung tanpa pelatihan ulang. Butir 4 paling bernilai, karena mengubah temuan REM → N2 dari deskriptif menjadi teruji. Usulan ini diajukan ke pengguna.

## 6. Hasil pemeriksaan ulang setelah perbaikan

- `audit_angka.py`: 1.031 bilangan, 0 tidak cocok.
- `audit_sitasi.py --offline`: 44 kunci dikutip = 44 entri dipakai; satu catatan lama yang disengaja (XSleepNet 2021/2022). Rujukan [A] tidak memberi angka; TinySleepNet [B\*] memberi angka yang berstatus [B] (tabel di repositori penulis).
- `cek_naskah.py`: frasa dan ejaan bersih. Kata: abstrak ID 269 dan EN 301; isi tanpa abstrak 6.565.
- Kompilasi: 13 halaman (sebelumnya 12), 0 *overfull*, 0 rujukan tak terdefinisi. Isi kini berakhir di halaman 12.

## 7. Tindak lanjut sesudah keputusan pengguna (3 Desember 2026)

**Panjang naskah diterima** (13 halaman; isi sampai halaman 12).

**Pemangkasan daftar pustaka: 44 → 37 rujukan.** Tujuh rujukan yang hanya memberi contoh latar, berstatus [A], atau tumpang tindih dengan rujukan lain dikeluarkan lewat `literatur/_dikeluarkan.txt`:
- pathak2021stqs dan efe2023cosleepnet ([A], contoh yang sudah diwakili);
- satapathy2024machine (latar *baseline*);
- zhao2022deep (celah validasi sudah dilayani Li, Saeb, dan Kapoor);
- demsar2006statistical ([A]);
- schuster1997bidirectional (LSTM cukup dirujuk ke Hochreiter);
- landis1977measurement (kalimat "kesepakatan substansial" dihapus).

Semua rujukan pemberi angka di Tabel 6 dipertahankan.

**Analisis REM → N2 per subjek** (`tools/rem_n2_per_subjek.py`; fakta ST-34–ST-37). Porsi REM pakar yang diprediksi N2 dihitung per subjek dan malam; untuk CNN per *seed*, lalu dirata-ratakan. Angka gabungannya identik dengan ST-24, ST-28, dan ST-29.
- CNN: naik pada 16/22 subjek, +8,84 [3,96; 13,94], Holm 0,008.
- GBDT: 17/22, Holm 0,004.
- CNN EEG saja: 15/22, Holm 0,028.
- Porsi REM pakar per subjek tidak berubah: +0,38 [−2,07; 2,82], *p* = 0,750.

Semua subjek memiliki sedikitnya 68 *epoch* REM pakar per malam, sehingga analisis kepekaan dengan ambang 20 *epoch* memberi hasil yang sama. Analisis ini dinyatakan eksploratif (dirumuskan sesudah pola gabungan terlihat) dan dimasukkan ke abstrak, Metode 3.6 dan 3.8, Hasil 4.5, Diskusi (P4, 5.5, Keterbatasan), serta Kesimpulan. Tabel 1: 31 perbandingan berpasangan dan Holm pada 3 keluarga. R1-12 kini berstatus D.

Pemeriksaan ulang: `audit_angka.py` 1.069 bilangan / 0 tidak cocok; audit sitasi 37 kunci = 37 entri; 0 *overfull*; 13 halaman. Abstrak ID 288 kata, EN 322 kata.

## 8. Pemangkasan lanjutan dan pemadatan abstrak (3 Desember 2026)

**Daftar pustaka: 37 → 31 rujukan** (permintaan pengguna: "sekitar 30"). Enam rujukan berikut dikeluarkan lewat `literatur/_dikeluarkan.txt`:
- welch1967use dan hjorth1970eeg: nama metodenya sudah jelas di teks;
- loshchilov2019decoupled (AdamW) dan cohen1960coefficient (κ): metode yang sangat dikenal;
- supratak2020tinysleepnet: baris Tabel 6 dan kalimat Tinjauan dihapus; klaim "setara" tetap ditopang AttnSleep 3 *epoch* dan MMASleepNet;
- kapoor2023leakage: klaim kebocoran tetap ditopang Saeb dkk. dan Li dkk.

Plante 2016 semula ikut diusulkan untuk dikeluarkan, tetapi dipertahankan. Catatan baca menunjukkan Plante 2015 hanya mendukung klaim *spindle*, sedangkan klaim penurunan aktivitas gelombang lambat bersumber dari Plante 2016.

**Abstrak dipadatkan** dari 288 menjadi 199 kata (ID) dan dari 322 menjadi 200 kata (EN). Yang dibuang adalah rincian, bukan batas klaim:
- dibuang: jumlah *epoch* (sudah ada di Tabel 1), ± simpangan baku, *p* Holm ablasi dan ST, dan +8,84;
- dipertahankan: kesepakatan antarpenilai, desain data, protokol statistik, semua angka hasil utama, batas "rerata keunggulan belum terbukti", hasil negatif *focal loss*, kebocoran, ST, dan REM → N2 (eksploratif).

Halaman 1 kini memuat awal Pendahuluan.

Pemeriksaan ulang: audit angka 1.048 bilangan / 0 tidak cocok; 31 kunci dikutip = 31 entri; 0 *overfull*; 13 halaman, isi sampai halaman 12. `main.pdf` sedang terkunci oleh penampil PDF, sehingga hasil kompilasi terbaru ada di `latex/main_cek.pdf`.
