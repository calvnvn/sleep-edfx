# saeb2017need

- **Rujukan (gaya IEEE):** S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, dan K. P. Kording, "The need to approximate the use-case in clinical machine learning," *GigaScience*, vol. 6, no. 5, art. no. gix019, hlm. 1–9, 2017, doi: 10.1093/gigascience/gix019.
- **DOI:** 10.1093/gigascience/gix019 | **Crossref:** cocok (judul sama; *GigaScience*; vol. 6, no. 5, nomor artikel gix019; terbit daring 15 Maret 2017; lima penulis; lisensi CC BY 4.0). Rentang hlm. 1–9 dari metadata PMC.
- **Akses yang dibaca:** PMC5441397 (PMID 28327985), XML JATS melalui NCBI E-utilities.
- **Status:** [B] dibaca dari sumber asli (Abstrak; bagian *Human activity recognition*; *Systematic review*; Gambar 2 dan 5A melalui teks dan keterangan gambar).
- **Data dan protokol:** tidak berlaku sebagai studi *sleep staging*. Desain tiga bagian:
  1. Dataset publik pengenalan aktivitas manusia (UCI): 30 subjek, 6 aktivitas, sensor akselerometer dan giroskop ponsel, 561 ciri per jendela 2,56 detik, 10.299 rekaman (rerata 343 per subjek); *random forest*; validasi silang per rekaman (*record-wise*) vs per subjek (*subject-wise*) dengan jumlah subjek dan *fold* yang divariasikan.
  2. Simulasi untuk menguji peran variabilitas antarsubjek dan dalam-subjek.
  3. Tinjauan sistematis 62 makalah prediksi klinis berbasis akselerometer, sensor *wearable*, atau ponsel.
- **Masukan:** tidak berlaku.
- **Arsitektur:** *random forest* (MATLAB R2015a) pada bagian dataset nyata.
- **Ketimpangan kelas:** tidak berlaku.
- **Hasil (dengan lokasi):**
  - Bagian *Human activity recognition* → *Analyses*, Gambar 2: dengan CV per subjek, galat mulai 27% (2 subjek, 2 *fold*) dan turun ke 9% saat jumlah subjek mencapai 30; dengan bertambahnya *fold*, galat mendatar sekitar 7% (30 *fold*). Dengan CV per rekaman, galat sudah 2% dengan data dua subjek saja dan tidak berubah bermakna ketika jumlah subjek atau *fold* bertambah.
  - Bagian *Systematic review*: 28 dari 62 makalah (sekitar 45%) memakai CV per rekaman; dari 47 makalah yang akurasinya dapat diekstrak, median galat 13,00% untuk CV per subjek vs 5,60% untuk CV per rekaman, berbeda bermakna (P < 0,01, uji Wilcoxon dua sisi; Gambar 5A).
  - Abstrak: CV per rekaman sering sangat melebih-lebihkan akurasi prediksi.
- **Klaim yang dapat dipakai makalah:** validasi yang membiarkan data subjek yang sama muncul di data latih dan uji melebih-lebihkan kinerja; evaluasi harus meniru skenario penggunaan klinis, yaitu subjek baru (Abstrak; Gambar 2). Ini dasar metodologis untuk pembagian per subjek pada proyek. Kutipan langsung (Abstrak): "record-wise CV often massively overestimates the prediction accuracy".
- **Perbedaan dengan dokumen kelompok:** angka kelompok "galat per rekaman ≈ 2% vs per subjek 7–27%" cocok dengan Gambar 2 dan teks bagian *Analyses*, tetapi perlu konteks: (a) datanya pengenalan aktivitas dari sensor ponsel, bukan EEG/tidur, sehingga dipakai sebagai argumen metodologis, bukan perkiraan besar efek pada *sleep staging*; (b) 27% adalah kondisi ekstrem (2 subjek, 2 *fold*), sedangkan nilai stabil CV per subjek sekitar 7–9%. Tambahan yang berguna: 45% studi dalam tinjauannya memakai CV per rekaman.
- **BibTeX:**
  ```bibtex
  @article{saeb2017need, author={Saeb, Sohrab and Lonini, Luca and Jayaraman, Arun and Mohr, David C. and Kording, Konrad P.}, title={The need to approximate the use-case in clinical machine learning}, journal={GigaScience}, year={2017}, volume={6}, number={5}, pages={gix019}, doi={10.1093/gigascience/gix019}}
  ```
