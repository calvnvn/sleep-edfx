# loh2020automated

- **Rujukan (gaya IEEE):** H. W. Loh, C. P. Ooi, J. Vicnesh, S. L. Oh, O. Faust, A. Gertych, dan U. R. Acharya, "Automated detection of sleep stages using deep learning techniques: A systematic review of the last decade (2010–2020)," *Appl. Sci.*, vol. 10, no. 24, art. no. 8963, 2020, doi: 10.3390/app10248963.
- **DOI:** 10.3390/app10248963 | **Crossref:** cocok (judul sama; *Applied Sciences*; vol. 10, no. 24, nomor artikel 8963; 15 Desember 2020; tujuh penulis; lisensi CC BY 4.0).
- **Akses yang dibaca:** penerbit, akses terbuka, HTML MDPI: https://www.mdpi.com/2076-3417/10/24/8963. PDF MDPI tidak dapat dibaca (terlindung), sehingga **nomor halaman PDF tidak terverifikasi**; lokasi dicatat per bagian dan gambar.
- **Status:** [B] untuk bagian yang dikutip (Abstrak, Bagian 5.2, 5.3, 6.3).
- **Data dan protokol:** tidak berlaku (tinjauan sistematis). Desain: tinjauan 36 studi yang memakai model DL untuk menganalisis rekaman PSG semalam, terbit Maret 2013–Agustus 2020 (Abstrak). Bagian 5.2 mendaftar delapan basis data utama, lima dari PhysioNet (Sleep-EDF, Sleep-EDF *expanded*, UCD, SHHS, MIT-BIH), ditambah ISRUC dan lainnya. Struktur: 1 Pendahuluan; 2 Latar medis; 3 Alat diagnostik terprogram; 4 Model DL; 5 Klasifikasi tahap tidur dengan DL; 6 Pembahasan (6.1 CNN, 6.2 RNN/LSTM, 6.3 hibrida); 7 Arah ke depan; 8 Kesimpulan.
- **Masukan:** tidak berlaku.
- **Arsitektur:** tidak berlaku.
- **Ketimpangan kelas:** tidak dibahas pada bagian yang dibaca.
- **Hasil (dengan lokasi):**
  - Abstrak: lebih dari separuh studi memakai CNN pada EEG; penulis menilai EEG saja tidak cukup untuk klasifikasi yang robust dan menganjurkan EOG dan EMG.
  - Gambar 8 (Bagian 5.3), keterangan gambar: dari 36 studi, campuran sinyal (EOG, EMG, EEG) dipakai 14 kali, EEG 28 kali, dan hanya lima studi memakai deret ECG atau EOG.
  - Bagian 6.3 (akhir Pembahasan): mayoritas studi menunjukkan kinerja tinggi dengan EEG kanal tunggal, tetapi hanya sebagian kecil (25%) yang mengevaluasi pendekatannya pada campuran sinyal (merujuk Gambar 8).
  - Bagian 6.3, paragraf keterbatasan tinjauan: sulit membandingkan model dan menentukan yang terbaik karena mayoritas studi melatih dan menguji pada data dari satu basis data saja; studi yang memakai EOG, EMG, atau ECG tidak berkinerja setara dengan studi EEG saja.
  - Bagian 6.3: evaluasi lintas basis data disebut dapat mengurangi bias metode.
  - Kata *overfitting* hanya muncul di Bagian 1–4, dalam konteks kutukan dimensi pada ML konvensional dan fungsi *pooling* CNN; tidak dikaitkan dengan pemakaian satu basis data.
- **Klaim yang dapat dipakai makalah:** (1) hanya sekitar seperempat studi DL yang dievaluasi pada campuran sinyal PSG (Bagian 6.3; Gambar 8); (2) mayoritas studi memakai satu basis data untuk latih dan uji sehingga perbandingan antarmodel sulit (Bagian 6.3, keterbatasan). Kutipan langsung (Bagian 6.3): "only a small fraction (25%)".
- **Perbedaan dengan dokumen kelompok:**
  1. "±25% studi memakai sinyal campuran": cocok dengan pernyataan penulis di Bagian 6.3. Namun angka 25% tidak dapat diturunkan langsung dari hitungan Gambar 8 (14 dari 36 studi ≈ 39%); kutip sebagai pernyataan penulis, jangan dihitung ulang.
  2. "Banyak studi rentan *overfitting* karena satu basis data": **tidak sesuai sumber**. Sumber menyatakan mayoritas studi memakai satu basis data sehingga perbandingan sulit, dan evaluasi lintas basis data dapat mengurangi bias; kata *overfitting* tidak dipakai dalam konteks ini. Koreksi rumusan.
  3. "hlm. 3 dan 5": tidak dapat dikonfirmasi. Dalam versi HTML kedua klaim berada di Bagian 6.3 (bagian akhir artikel), sedangkan bagian awal berisi pendahuluan dan latar medis. Rujuk "Bagian 6.3 dan Gambar 8", bukan nomor halaman.
- **BibTeX:**
  ```bibtex
  @article{loh2020automated, author={Loh, Hui Wen and Ooi, Chui Ping and Vicnesh, Jahmunah and Oh, Shu Lih and Faust, Oliver and Gertych, Arkadiusz and Acharya, U. Rajendra}, title={Automated Detection of Sleep Stages Using Deep Learning Techniques: A Systematic Review of the Last Decade (2010--2020)}, journal={Applied Sciences}, year={2020}, volume={10}, number={24}, pages={8963}, doi={10.3390/app10248963}}
  ```
