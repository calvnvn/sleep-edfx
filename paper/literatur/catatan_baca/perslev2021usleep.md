# perslev2021usleep

- **Rujukan (gaya IEEE):** M. Perslev, S. Darkner, L. Kempfner, M. Nikolic, P. J. Jennum, dan C. Igel, "U-Sleep: Resilient high-frequency sleep staging," *npj Digit. Med.*, vol. 4, no. 1, art. 72, Apr. 2021, doi: 10.1038/s41746-021-00440-5.
- **DOI:** 10.1038/s41746-021-00440-5 | **Crossref:** cocok (judul sama; *npj Digital Medicine*; vol. 4, no. 1, nomor artikel 72; terbit daring 15 April 2021; enam penulis sama).
- **Akses yang dibaca:** PMC8050216 (teks lengkap, akses terbuka): https://pmc.ncbi.nlm.nih.gov/articles/PMC8050216/. Dibaca sekitar 100.000 karakter pertama (Abstrak, Hasil, Tabel 1–3, Diskusi, awal Metode); sisa Metode dan Suplemen tidak dibaca.
- **Status:** [B] dibaca dari sumber asli (Hasil "Datasets and model training"; Tabel 1, 2, 3; Metode "Input channel majority voting"; Diskusi keterbatasan).
- **Data dan protokol:**
  - Tabel 1 memuat 21 dataset; teks juga menyebut "16 studi klinis", dan Pendahuluan menyebut 23 dataset. **Jumlah dataset tidak konsisten di dalam makalah**; kutip "lebih dari 20 dataset" atau rujuk Tabel 1.
  - 13 dataset internal (latih/validasi/uji), termasuk SEDF-SC (153 rekaman, 78 subjek) dan **SEDF-ST (44 rekaman, 22 subjek)**.
  - 8 dataset *hold-out* yang tidak dipakai untuk pelatihan maupun pemilihan hiperparameter: ISRUC-SG1, ISRUC-SG2, ISRUC-SG3, MASS-C1, MASS-C3, SVUH, DOD-H, DOD-O.
  - Tiap dataset internal dibagi per subjek atau per keluarga: latih ≥ 75%, validasi ≤ 10% (maks. 50 subjek), uji ≤ 15% (maks. 100 subjek). Satu pembagian, bukan *k-fold*.
- **Masukan:** satu kanal EEG dan satu kanal EOG dengan derivasi apa pun, di-*resample* ke 128 Hz. Saat uji, prediksi dari semua pasangan EEG–EOG digabung dengan voting mayoritas.
- **Arsitektur:** jaringan konvolusional penuh terinspirasi U-Net, dapat mengeluarkan label pada frekuensi hingga laju sampel sinyal. Jumlah parameter tidak dicatat dari bagian yang dibaca.
- **Ketimpangan kelas:** tidak diperiksa (bagian Metode terkait tidak dibaca).
- **Hasil (dengan lokasi):** Tabel 2, F1 global dengan voting mayoritas ("Mean" = rerata tak berbobot antartahap):
  - SEDF-SC (internal, 23 rekaman uji): F1 rerata 0,79; F1-N1 0,57.
  - SEDF-ST (internal, 8 rekaman uji): F1 rerata 0,76; F1-N1 0,58.
  - Delapan dataset *hold-out*: F1 rerata 0,73 (MASS-C1, SVUH) sampai 0,82 (DOD-H); F1-N1 0,37 (SVUH) sampai 0,60 (DOD-H).
  - Tabel 3, per subjek terhadap skor konsensus: DOD-H 0,79 ± 0,06; DOD-O 0,76 ± 0,10.
- **Klaim yang dapat dipakai makalah:**
  - Pelatihan multikohort skala besar memungkinkan satu model bekerja pada kohort dan protokol PSG yang tidak dilihat saat pelatihan: F1 rerata 0,73–0,82 pada delapan dataset *hold-out* (Tabel 2; Abstrak).
  - Kontras dengan proyek: U-Sleep melatih **dengan** SEDF-ST (internal), sedangkan model proyek tidak pernah melihat data ST. Uji proyek lebih ketat terhadap pergeseran domain, meskipun skala data latihnya jauh lebih kecil.
  - **Tidak setara untuk tabel SC-78**: data latih multikohort, satu pembagian dengan 23 rekaman uji, F1 global. Bila dicantumkan, beri tanda "protokol berbeda".
  - Keterbatasan yang diakui penulis (Diskusi): data dari Eropa dan Amerika Utara, terutama subjek sehat dan pasien OSA; kinerja pada pasien dengan aktivitas otak sangat abnormal belum diuji sistematis; usia berpengaruh negatif kecil tetapi signifikan. Bagian yang dibaca tidak membahas pengaruh obat hipnotik; celah ini relevan untuk uji temazepam proyek.
- **Perbedaan dengan dokumen kelompok:**
  - `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md` menyebut U-Sleep sebagai "model lintas-dataset; konteks generalisasi". Sesuai.
  - Tabel I SleepTransformer (lihat `phan2022sleeptransformer`) mencantumkan U-Sleep MF1 79,0 pada SleepEDF-78 dengan tanda "tidak sebanding langsung". Angka itu sama dengan F1 rerata SEDF-SC 0,79 di Tabel 2 U-Sleep, tetapi protokolnya berbeda dari 10-*fold*.
- **BibTeX:**
  ```bibtex
  @article{perslev2021usleep, author={Perslev, Mathias and Darkner, Sune and Kempfner, Lykke and Nikolic, Miki and Jennum, Poul J{\o}rgen and Igel, Christian}, title={{U-Sleep}: Resilient High-Frequency Sleep Staging}, journal={npj Digital Medicine}, year={2021}, volume={4}, number={1}, pages={72}, doi={10.1038/s41746-021-00440-5}}
  ```
