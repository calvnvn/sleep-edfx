# Isi slide v2 (navy, tata letak bebas)

Dibangkitkan oleh `paper/tools/canva_v2.py`. Desain Canva: DAHcvfcjwGY. Grafik hasil berasal dari keluaran notebook (`results/figures`, latar dibuat putih, judul-kalimat bahasa Inggris dipotong oleh `siapkan_aset_v2.py`); tabel dibangun dari angka `paper/latex/tabel` (Tabel 1–6 makalah) oleh `buat_tabel_slide_v2.py`.

## Slide 1 · Judul

## Slide 2 · Latar Belakang dan Pertanyaan Penelitian

_1 · PENDAHULUAN_

- Tahap tidur (Wake, N1, N2, N3, REM) dinilai manual oleh pakar untuk setiap epoch 30 detik: padat karya dan lambat.
- Kesepakatan antarpakar terbatas: 82,6% secara umum, hanya 63,0% untuk N1 (Rosenberg & Van Hout, 2013).
- Banyak model deep learning melaporkan skor tinggi, tetapi sebagian dievaluasi dengan pembagian data yang bocor dan jarang diuji pada data dari perangkat lain.
- **Sorotan:** Tujuan: membangun model CNN multi-cabang + Bi-LSTM untuk lima tahap tidur dan mengevaluasinya secara terkontrol, per subjek, serta pada data eksternal.
- **P1** Apakah CNN + Bi-LSTM lebih baik daripada baseline fitur buatan tangan bila dinilai per subjek?
- **P2** Komponen mana yang berpengaruh: konteks waktu, fungsi loss, bobot kelas, atau jumlah sinyal?
- **P3** Seberapa besar skor menggelembung bila data dibagi acak per epoch (kebocoran data)?
- **P4** Apakah model tetap akurat pada data dari perangkat lain dan di bawah obat tidur?

**Catatan pembicara:** Penilaian tahap tidur memberi satu label untuk setiap potongan 30 detik rekaman tidur, yang disebut epoch. Di klinik pekerjaan ini manual, lambat, dan tidak sepenuhnya konsisten: pada program reliabilitas AASM dengan lebih dari 2.500 penilai, kesepakatan dengan skor mayoritas 82,6%, dan untuk N1 hanya 63%. Itu plafon realistis untuk model otomatis. Literatur deep learning melaporkan skor tinggi, tetapi protokol evaluasinya sering berbeda atau bocor. Karena itu kami merumuskan empat pertanyaan: P1 apakah model lebih baik per subjek, P2 komponen apa yang berpengaruh, P3 seberapa besar efek kebocoran, dan P4 apakah model tahan pada perangkat lain dan obat tidur.

## Slide 3 · Data: PhysioNet Sleep-EDF Expanded (notebook 01)

_2 · DATA_

- Visual: `aset/t_data.png` (1728 × 238 px di slide)
- Sinyal: EEG Fpz-Cz dan Pz-Oz, EOG horizontal, EMG dagu.
- Label pakar per epoch 30 detik (aturan R&K), dipetakan ke 5 tahap AASM.
- Sleep Cassette (SC): evaluasi utama. Sleep Telemetry (ST): perangkat lain, plasebo dan temazepam.
- ST tidak pernah dipakai untuk melatih atau memilih model.
- Visual: `aset/nb01_class_share_before_after.png` (894 × 475 px di slide)
- **Sorotan:** Rekaman SC ±22 jam, sebagian besar terjaga. Kami hanya menyimpan ±30 menit sebelum dan sesudah periode tidur: porsi Wake turun dari 68,8% menjadi 33,7%.
- Keterangan: Notebook 01_eda: porsi kelas SC-78 sebelum (abu-abu) dan sesudah trimming ±30 menit (biru).

**Catatan pembicara:** Kami memakai Sleep-EDF Expanded dari PhysioNet. Tabel ini sama dengan Tabel 1 di makalah. SC-78 berisi 153 rekaman dari 78 subjek berusia 25 sampai 101 tahun dan dipakai untuk evaluasi utama. SC-20 adalah 20 subjek pertama, dipakai untuk pengembangan dan ablasi. ST berisi 22 subjek dari perangkat lain, masing-masing satu malam plasebo dan satu malam temazepam; data ini hanya dipakai sekali di akhir sebagai uji eksternal. Grafik di kanan adalah keluaran notebook EDA: rekaman SC berdurasi sekitar 22 jam sehingga didominasi Wake; setelah trimming, porsi Wake turun dari 68,8% ke 33,7%.

## Slide 4 · Alur Penelitian

_3 · METODE_

- Visual: `aset/g1_pipeline.png` (1728 × 592 px di slide)
- **Sorotan:** Semua pilihan model dikunci pada data SC. Data ST baru dibuka sekali di akhir, tanpa penyetelan apa pun (zero-shot).
- Keterangan: Diagram alur penelitian (Gambar 1 makalah). Notebook 01–06: SC; notebook 07–08: ST.

**Catatan pembicara:** Ini alur kerja kami, sama dengan Gambar 1 di makalah. Baris atas: data Sleep Cassette diberi label per epoch, di-trimming, difilter, dan dinormalisasi, lalu dipakai untuk baseline GBDT dan CNN + Bi-LSTM, dievaluasi dengan validasi silang per subjek. Baris bawah: data Sleep Telemetry diolah dengan cara yang identik, lalu model akhir yang konfigurasinya sudah beku diuji tanpa penyetelan. Delapan notebook mengikuti urutan ini.

## Slide 5 · Pre-processing Sinyal (notebook 02)

_3 · METODE_

- Label R&K → AASM (N3 + N4 → N3); epoch tak dinilai diberi −1 dan tidak dihitung.
- Trimming ±30 menit di sekitar periode tidur: porsi Wake turun dari 68,8% ke 33,7%.
- Filter 0,3–35 Hz untuk EEG dan EOG.
- Robust scaling per rekaman; EMG ditransformasi arcsinh.
- Pemeriksaan mutu sinyal: tersisa 195.469 epoch berlabel di SC-78.
- **Sorotan:** Saat REM, EMG hampir datar (atonia otot), sedangkan EEG mirip N1/N2. Itu sebabnya model memakai EOG dan EMG, bukan EEG saja.
- Visual: `aset/nb02_normalised_signals_by_stage_SC4001E.png` (924 × 611 px di slide)
- Keterangan: Notebook 02_preprocessing: satu epoch Wake, N3, dan REM (SC4001E) sesudah pre-processing. Baris: EEG Fpz-Cz, EEG Pz-Oz, EOG, EMG.

**Catatan pembicara:** Notebook 02 mengubah rekaman mentah menjadi epoch yang siap dipakai. Label lama R&K dipetakan ke AASM, N3 dan N4 digabung. Rekaman di-trimming 30 menit sebelum dan sesudah periode tidur. Sinyal difilter 0,3 sampai 35 hertz dan dinormalisasi per rekaman, karena skala mentah antar-rekaman bisa berbeda beberapa kali lipat. Hasilnya 195.469 epoch berlabel. Grafik kanan adalah keluaran notebook: perhatikan EMG di baris paling bawah, hampir datar saat REM. Pola inilah yang membuat EOG dan EMG penting untuk membedakan REM.

## Slide 6 · Baseline: Gradient Boosting dengan Fitur Buatan Tangan (notebook 03)

_3 · METODE_

- 33 fitur per epoch: 12 per kanal EEG (daya relatif enam pita, Hjorth, kurtosis), 5 fitur EOG, 4 fitur EMG.
- Fitur ±2 epoch tetangga ditambahkan: 165 kolom (konteks pendek).
- HistGradientBoosting dengan bobot kelas; fold per subjek sama dengan CNN.
- Macro-F1: 79,2 (SC-20) dan 76,5 (SC-78). Baseline ini sengaja dibuat kuat.
- Visual: `aset/nb03_feature_importance.png` (1590 × 546 px di slide)
- Keterangan: Notebook 03_baseline: penurunan macro-F1 bila fitur diacak. Kiri: per sinyal; kanan: 12 fitur terpenting.

**Catatan pembicara:** Sebagai pembanding, kami membangun baseline yang kuat, bukan yang lemah. Ada 33 fitur buatan tangan per epoch, ditambah fitur dua epoch sebelum dan sesudahnya, sehingga baseline juga punya sedikit konteks. Model gradient boosting ini mencapai macro-F1 79,2 di SC-20 dan 76,5 di SC-78. Grafik dari notebook 03 menunjukkan sinyal yang paling diandalkan: EEG Fpz-Cz dan Pz-Oz, lalu EOG, dan terakhir EMG.

## Slide 7 · Arsitektur CNN Multi-Cabang + Bi-LSTM (notebook 04)

_3 · METODE_

- Visual: `aset/g2_arsitektur.png` (849 × 820 px di slide)
- Setiap sinyal punya cabang CNN sendiri. EEG dan EOG memakai dua ukuran kernel (50 dan 400 sampel) untuk pola cepat dan lambat.
- Keluaran tiga cabang digabung: 224 fitur per epoch.
- Bi-LSTM dua arah membaca 20 epoch berurutan (10 menit), lalu memberi label untuk setiap epoch.
- 1.089.477 parameter; 69,6% di Bi-LSTM.
- Pelatihan: AdamW, cross-entropy tanpa bobot, penghentian dini pada macro-F1 subjek validasi.

**Catatan pembicara:** Model kami punya dua bagian. Bagian pertama tiga cabang CNN, satu untuk setiap jenis sinyal. Cabang EEG dan EOG memakai dua ukuran kernel: kernel kecil menangkap pola cepat seperti spindle, kernel besar menangkap gelombang lambat. Hasilnya 224 angka per epoch. Bagian kedua Bi-LSTM, yang membaca 20 epoch berturut-turut atau sekitar 10 menit dari dua arah, mirip pakar yang melihat epoch sebelum dan sesudahnya. Total sekitar 1,09 juta parameter. Model dilatih dengan AdamW dan dihentikan dini berdasarkan subjek validasi, bukan subjek uji.

## Slide 8 · Protokol Evaluasi

_3 · METODE_

- Visual: `aset/s5_fold.png` (1728 × 182 px di slide)
- Keterangan: Skema satu fold SC-78: setiap kotak = satu subjek. Subjek uji tidak pernah terlihat saat pelatihan.
- Validasi silang per subjek: 10 fold (SC-78), 20 fold (SC-20).
- Subjek validasi terpisah untuk penghentian dini; fold uji tidak dipakai untuk memilih apa pun.
- Setiap konfigurasi diulang dengan 3 seed.
- Metrik: macro-F1 (utama), κ Cohen, F1 per kelas.
- Uji per subjek: IK bootstrap 95% (10.000 ulangan), Wilcoxon berpasangan, koreksi Holm.
- Visual: `aset/t_skala.png` (824 × 218 px di slide)
- **Sorotan:** Mengapa per subjek? Epoch berurutan dari orang yang sama sangat mirip. Bila tersebar ke data latih dan uji, model bisa mengenali orangnya, bukan tahap tidurnya (dibuktikan di slide 15).

**Catatan pembicara:** Cara menilai menentukan angka, jadi kami menilai per subjek. Pada setiap fold, subjek uji tidak pernah terlihat saat pelatihan, dan penghentian dini memakai subjek validasi yang terpisah. Setiap konfigurasi diulang tiga seed. Selain angka gabungan, kami membandingkan model per subjek dengan interval kepercayaan bootstrap, uji Wilcoxon, dan koreksi Holm untuk perbandingan ganda. Totalnya 787 model dilatih dan sekitar 238 ribu epoch dinilai.

## Slide 9 · Hasil Utama: CNN + Bi-LSTM vs Baseline (notebook 04 dan 05)

_4 · HASIL_

- Visual: `aset/t_hasil_utama.png` (1728 × 281 px di slide)
- **78,0 vs 76,5**: Macro-F1 SC-78 (CNN vs GBDT); κ 0,774 vs 0,739
- **48 dari 78**: subjek lebih baik dengan CNN (Wilcoxon p = 0,005)
- **+1,06**: rerata selisih per subjek; IK 95% [−0,26; 2,29] memuat nol, jadi belum terbukti

**Catatan pembicara:** Tabel ini sama dengan Tabel 2 di makalah. Di SC-78, CNN + Bi-LSTM mencapai macro-F1 78,0 dibanding 76,5, dan kappa 0,774 dibanding 0,739. Dinilai per subjek, CNN lebih baik pada 48 dari 78 subjek, bermakna dengan uji Wilcoxon. Namun rerata selisih per subjek +1,06 dengan interval yang masih memuat nol, jadi kami tidak mengklaim unggul pasti. Penyebabnya beberapa subjek dengan kegagalan besar, yang akan terlihat di slide berikutnya.

## Slide 10 · SC-78: Macro-F1 per Subjek (notebook 05)

_4 · HASIL_

- Visual: `aset/nb05_cnn_sc78_per_subject.png` (1728 × 674 px di slide)
- Keterangan: Notebook 05_cnn_bilstm_sc78. Kiri: titik di atas garis = CNN lebih baik untuk subjek itu (warna = kelompok usia). Kanan: selisih CNN − GBDT terhadap usia.
- **Sorotan:** Tiga subjek gagal besar (36, 17, 25: −25,0; −15,4; −15,3 poin) menarik rerata ke bawah. Skor kedua model menurun pada subjek lebih tua.

**Catatan pembicara:** Ini keluaran notebook 05. Setiap titik adalah satu subjek. Di grafik kiri, titik di atas garis diagonal berarti CNN lebih baik untuk subjek itu; sebagian besar titik ada di atas garis. Tetapi ada beberapa titik jauh di bawah, misalnya subjek 36 yang turun 25 poin. Kegagalan seperti ini yang membuat rerata per subjek belum bermakna. Grafik kanan menunjukkan selisihnya terhadap usia; tidak ada pola usia yang jelas pada selisih, tetapi skor absolut kedua model menurun pada subjek yang lebih tua.

## Slide 11 · SC-78: Matriks Konfusi (notebook 05)

_4 · HASIL_

- Visual: `aset/nb05_cnn_sc78_confusion.png` (1728 × 529 px di slide)
- Keterangan: Notebook 05_cnn_bilstm_sc78. Kiri: GBDT; tengah: CNN + Bi-LSTM (rerata 3 seed); kanan: selisih. Nilai = % per baris (label pakar).
- CNN lebih baik pada N2 (77% → 87%) dan Wake (89% → 92%).
- CNN lebih sering membaca N3 sebagai N2 (14% → 26%); GBDT memakai bobot kelas, CNN tidak.
- N1 tetap tersulit untuk kedua model: tertukar dengan Wake dan N2, pola yang sama dengan ketidaksepakatan pakar.

**Catatan pembicara:** Matriks konfusi dari notebook 05, dibaca per baris: dari semua epoch yang menurut pakar N2, berapa persen yang ditebak N2. CNN lebih baik pada N2 dan Wake. Sebaliknya CNN lebih sering menebak N3 sebagai N2, karena baseline memakai bobot kelas sedangkan CNN tidak. N1 tetap paling sulit untuk kedua model, dan kesalahannya mirip ketidaksepakatan antarpakar.

## Slide 12 · Posisi terhadap Literatur (SC-78, validasi per subjek)

_4 · HASIL_

- Visual: `aset/t_literatur.png` (1190 × 665 px di slide)
- Macro-F1 78,0: setara dengan model terbitan, tidak jelas unggul.
- F1-N1 52,7: termasuk kelompok atas.
- Angka antarbaris tidak sepenuhnya sebanding: jumlah fold, sinyal masukan, dan cara memilih titik henti berbeda.

**Catatan pembicara:** Tabel ini sama dengan Tabel 6 di makalah, diurutkan menurut macro-F1, hanya studi yang memakai validasi per subjek pada SC-78. Model kami di 78,0, setara dengan model terbitan. Untuk N1, kelas tersulit, F1 kami 52,7 dan termasuk kelompok atas. Kami tidak mengklaim unggul karena protokolnya berbeda: beberapa studi memakai lima fold, sebagian hanya EEG, dan beberapa memilih titik henti dengan fold uji, yang ditandai huruf c.

## Slide 13 · Ablasi pada SC-20 (notebook 06)

_4 · HASIL_

- Visual: `aset/t_ablasi.png` (1200 × 732 px di slide)
- Hanya menghapus Bi-LSTM yang bermakna: −2,34 poin; 3 dari 20 subjek lebih baik tanpanya.
- Jendela 10, 20, atau 30 epoch: hasil sama.
- Focal loss dan bobot kelas tidak membantu.
- EEG saja −1,75; tidak bermakna setelah Holm.

**Catatan pembicara:** Notebook 06 menguji sembilan variasi di SC-20, masing-masing tiga seed, dibandingkan per subjek dengan model referensi. Hanya satu yang bermakna setelah koreksi Holm: tanpa Bi-LSTM skor turun 2,34 poin, dan hanya 3 dari 20 subjek yang lebih baik tanpanya. Panjang jendela 10, 20, atau 30 epoch hasilnya sama. Focal loss dan bobot kelas tidak membantu. Memakai EEG saja turun 1,75 poin, tetapi tidak bermakna setelah koreksi. Jawaban P2: komponen kuncinya adalah konteks waktu.

## Slide 14 · Ablasi: Peran Konteks Waktu (notebook 06)

_4 · HASIL_

- Visual: `aset/nb06_ablation_context.png` (1640 × 550 px di slide)
- Keterangan: Notebook 06_ablasi_sc20. Kiri: macro-F1 uji terhadap jumlah epoch yang dilihat model (garis putus: GBDT). Kanan: pergantian tahap per jam (cnn_only = tanpa Bi-LSTM; ce = referensi 20 epoch).
- **Sorotan:** Tanpa konteks, model berganti tahap 19,5 kali per jam (pakar 12,3). Dengan Bi-LSTM 20 epoch: 10,6. Jawaban P2: konteks waktu adalah kunci.

**Catatan pembicara:** Grafik dari notebook 06 ini menjelaskan mengapa konteks penting. Kiri: dengan satu epoch, tanpa Bi-LSTM, skor 77,6; dengan 10 epoch naik ke 80,1, dan lebih panjang tidak menambah. Kanan: tanpa konteks, hipnogram berganti tahap 19,5 kali per jam, jauh lebih gelisah daripada pakar yang 12,3. Dengan Bi-LSTM menjadi 10,6, lebih tenang dan lebih mirip pakar.

## Slide 15 · Kebocoran Data: per Subjek vs Acak per Epoch (notebook 06)

_4 · HASIL_

- Visual: `aset/s1_kebocoran.png` (900 × 534 px di slide)
- Data (SC-20), model, dan hiperparameter sama; yang berbeda hanya cara membagi data uji.
- Pembagian acak per epoch: epoch tetangga dari malam yang sama masuk ke data latih dan data uji.
- Skor naik palsu: CNN +10,2 poin, GBDT +7,0 poin.
- Visual: `aset/t_kebocoran.png` (784 × 150 px di slide)
- Keterangan: Dari hasil notebook 06 (06_ablation_leakage). CNN: satu seed.
- **Sorotan:** Jawaban P3: pembagian acak per epoch menggelembungkan skor sekitar 7–10 poin. Angka dari protokol seperti itu tidak bisa dibandingkan langsung dengan evaluasi per subjek.

**Catatan pembicara:** Kami sengaja membuat kesalahan yang umum di literatur: membagi data secara acak per epoch, bukan per subjek. Data, model, dan hiperparameter sama persis. Hasilnya, skor CNN naik dari 80,4 ke 90,6, lebih dari 10 poin, padahal modelnya tidak menjadi lebih pintar. Penyebabnya, epoch tetangga dari malam yang sama sangat mirip, sehingga model seolah sudah melihat soal ujian. Jawaban P3: angka dari pembagian per epoch tidak bisa dibandingkan dengan evaluasi per subjek.

## Slide 16 · Uji Eksternal Zero-Shot pada Sleep Telemetry (notebook 07 dan 08)

_4 · HASIL_

- Visual: `aset/t_st_metrik.png` (1728 × 189 px di slide)
- Visual: `aset/t_st_uji.png` (1728 × 322 px di slide)
- **79,0**: macro-F1 di ST; usia 18–39: 80,4, sama dengan SC
- **+3,17**: EOG + EMG vs EEG saja; naik pada 20 dari 22 subjek
- **+1,91**: CNN vs GBDT; tidak bermakna setelah Holm (0,144)

**Catatan pembicara:** Untuk P4, model akhir dilatih ulang pada 70 subjek SC dan diuji langsung di ST, tanpa penyetelan. Notebook 07 mengolah ST secara identik; notebook 08 menjalankan ujinya. Macro-F1 di ST 79,0, dan pada kelompok usia yang sama skornya sama dengan SC, 80,4. Memakai semua sinyal lebih baik 3,17 poin daripada EEG saja, naik pada 20 dari 22 subjek. Selisih CNN dan GBDT di ST +1,91, tetapi tidak bermakna setelah koreksi Holm. Temazepam tidak menurunkan macro-F1.

## Slide 17 · Plasebo vs Temazepam (notebook 08)

_4 · HASIL_

- Visual: `aset/nb08_st_confusion.png` (1728 × 545 px di slide)
- Keterangan: Notebook 08_uji_eksternal_st. Kiri: plasebo; tengah: temazepam; kanan: selisih (poin). Nilai = % per baris (label pakar).
- Macro-F1 tidak turun (+2,33; p Holm 0,529), tetapi pola kesalahannya bergeser.
- REM yang terbaca N2 naik 11% → 21% (sensitivitas REM 85% → 77%); naik pada 16 dari 22 subjek (p Holm 0,008; eksploratif).
- Dugaan, belum diuji: temazepam menambah aktivitas spindle sehingga REM tampak seperti N2.

**Catatan pembicara:** Ini temuan yang tidak terlihat dari skor rata-rata. Macro-F1 di malam temazepam tidak turun. Tetapi matriks konfusi dari notebook 08 menunjukkan pergeseran: REM yang dibaca sebagai N2 naik dari 11 ke 21 persen, sehingga sensitivitas REM turun dari 85 ke 77 persen. Ini terjadi pada 16 dari 22 subjek. Porsi REM menurut pakar tidak berubah, jadi pergeseran ini berasal dari model. Dugaan kami, temazepam menambah aktivitas spindle yang khas N2; ini belum kami uji.

## Slide 18 · Kesimpulan

_5 · KESIMPULAN_

- **P1** Lebih baik secara gabungan (macro-F1 78,0 vs 76,5) dan pada 48 dari 78 subjek; rerata per subjek +1,06 belum terbukti.
- **P2** Konteks waktu (Bi-LSTM) satu-satunya komponen yang terbukti penting (−2,34 poin tanpanya); focal loss dan bobot kelas tidak membantu.
- **P3** Pembagian acak per epoch menaikkan skor secara palsu hingga +10,2 poin; evaluasi per subjek wajib.
- **P4** Model bertahan di perangkat lain tanpa penyetelan (ST 79,0), tetapi di bawah temazepam REM lebih sering terbaca N2.
- Ablasi hanya pada 20 subjek muda.
- Tiga kegagalan besar per subjek belum diselidiki.
- ST masih berasal dari basis data yang sama.
- Ablasi pada 78 subjek.
- Analisis subjek yang gagal.
- Menguji dugaan spindle dan basis data lain.

**Catatan pembicara:** Kami rangkum jawaban keempat pertanyaan. P1: model lebih baik secara gabungan dan pada mayoritas subjek, tetapi rerata per subjek belum terbukti. P2: konteks waktu satu-satunya komponen yang terbukti penting. P3: pembagian acak per epoch menambah lebih dari 10 poin palsu, jadi evaluasi per subjek wajib. P4: model bertahan di perangkat lain, tetapi temazepam menggeser kesalahan dari REM ke N2. Keterbatasan kami: ablasi hanya di 20 subjek muda, kegagalan per subjek belum diselidiki, dan data eksternal masih dari basis data yang sama.

## Slide 19 · Terima kasih


**Catatan pembicara:** Terima kasih. Kami siap menerima pertanyaan. Slide cadangan berisi hiperparameter, contoh hipnogram, kurva pelatihan, ablasi sinyal, spektrum SC vs ST, REM ke N2 per subjek, usia, dan kegagalan per subjek.

## Slide 20 · Hiperparameter dan Pengaturan Pelatihan

_CADANGAN_

- Visual: `aset/t_hiperparameter.png` (1728 × 518 px di slide)

**Catatan pembicara:** Pengaturan pelatihan CNN + Bi-LSTM dan baseline. Cross-entropy tanpa bobot dipilih dari validasi SC-20 sebelum SC-78 dijalankan.

## Slide 21 · Contoh Hipnogram SC4001E (notebook 04)

_CADANGAN_

- Visual: `aset/nb04_cnn_sc20_hypnogram.png` (1537 × 780 px di slide)
- Keterangan: Notebook 04_cnn_bilstm_sc20: hipnogram pakar (atas), GBDT (tengah), dan CNN + Bi-LSTM (bawah) pada jendela sesudah trimming.

**Catatan pembicara:** Contoh satu malam: hipnogram CNN + Bi-LSTM lebih tenang dan lebih mirip pakar daripada GBDT.

## Slide 22 · Kurva Pelatihan SC-78 (notebook 05)

_CADANGAN_

- Visual: `aset/nb05_cnn_sc78_training.png` (1728 × 578 px di slide)
- Keterangan: Notebook 05_cnn_bilstm_sc78. Kiri: macro-F1 validasi per putaran latih (seed 0, satu garis per fold). Kanan: putaran terbaik yang disimpan oleh penghentian dini.

**Catatan pembicara:** Kebanyakan fold mencapai titik terbaik sebelum putaran ke-10; penghentian dini memakai subjek validasi, bukan subjek uji.

## Slide 23 · Ablasi Sinyal Masukan (notebook 06)

_CADANGAN_

- Visual: `aset/nb06_ablation_modality.png` (1628 × 760 px di slide)
- Keterangan: Notebook 06_ablasi_sc20: menambah satu sinyal setiap langkah. Biru: CNN + Bi-LSTM; abu-abu: GBDT tanpa konteks; garis putus: GBDT dengan konteks.

**Catatan pembicara:** Menambah sinyal menaikkan skor bertahap; pada CNN selisih EEG saja terhadap semua sinyal tidak bermakna setelah Holm di SC-20, tetapi bermakna di ST.

## Slide 24 · Spektrum Daya SC vs ST (notebook 07)

_CADANGAN_

- Visual: `aset/nb07_st_vs_sc_spectra.png` (1728 × 637 px di slide)
- Keterangan: Notebook 07_preprocessing_st: spektrum daya median EEG (atas) dan EOG (bawah) per tahap untuk SC, ST plasebo, dan ST temazepam.

**Catatan pembicara:** Spektrum EEG ST mirip SC sesudah pre-processing identik; di bawah temazepam puncak 12–15 Hz (spindle) menguat.

## Slide 25 · REM yang Terbaca N2 per Subjek (notebook 08)

_CADANGAN_

- Visual: `aset/s3_rem_n2.png` (1053 × 760 px di slide)
- Keterangan: Dari prediksi notebook 08: porsi REM pakar yang ditebak N2 oleh CNN + Bi-LSTM, plasebo vs temazepam (garis tebal: median).

**Catatan pembicara:** Naik pada 16 dari 22 subjek; median 5,7% ke 13,5%; p Holm 0,008. Analisis ini eksploratif.

## Slide 26 · Kelompok Usia dan Kegagalan per Subjek (notebook 05 dan 08)

_CADANGAN_

- Visual: `aset/t_st_usia.png` (1728 × 308 px di slide)
- Visual: `aset/t_gagal.png` (1400 × 339 px di slide)

**Catatan pembicara:** Pada usia yang sama, skor ST tidak lebih rendah daripada SC. Tiga subjek SC-78 dengan kegagalan besar belum diselidiki penyebabnya.

## Slide 27 · Rujukan Utama

_CADANGAN_

- Kemp dkk. (2000). Sleep-EDF; IEEE TBME.
- Rosenberg & Van Hout (2013). AASM inter-scorer reliability; JCSM.
- Lee dkk. (2022). Meta-analisis kesepakatan antarpakar.
- Supratak dkk. (2017). DeepSleepNet.
- Eldele dkk. (2021). AttnSleep.
- Phan dkk. (2022). SleepTransformer; XSleepNet.
- Zheng dkk. (2022). MMASleepNet.
- Pradeepkumar dkk. (2024). CMT.
- Jia dkk. (2021). SalientSleepNet.
- Saeb dkk. (2017). Validasi per subjek vs per rekaman.
- Plante dkk. (2015). Temazepam dan spindle tidur.
- Daftar lengkap ada di makalah.

**Catatan pembicara:** Rujukan utama yang dikutip di slide; daftar lengkap di makalah.
