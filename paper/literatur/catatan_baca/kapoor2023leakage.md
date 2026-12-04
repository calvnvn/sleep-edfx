# kapoor2023leakage

- **Rujukan (gaya IEEE):** S. Kapoor dan A. Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns*, vol. 4, no. 9, art. 100804, Sep. 2023, doi: 10.1016/j.patter.2023.100804.
- **DOI:** 10.1016/j.patter.2023.100804 | **Crossref:** cocok (judul sama; *Patterns*; vol. 4, no. 9; nomor artikel 100804; September 2023; dua penulis sama). Europe PMC: PMID 37720327, PMCID PMC10499856, akses terbuka.
- **Akses yang dibaca:** PMC10499856: https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/. Dibaca sekitar 100.000 karakter pertama (Hasil, taksonomi, *model info sheets*, studi kasus); suplemen tidak dibaca.
- **Status:** [B] dibaca dari sumber asli (Hasil > "Toward a solution: A taxonomy of data leakage"; Gambar 1; bagian *model info sheets*; studi kasus prediksi perang saudara).
- **Data dan protokol:**
  - Survei literatur: 22 makalah di 17 bidang yang mengidentifikasi kebocoran, secara kolektif memengaruhi 294 makalah (Gambar 1). Penulis menyebut angka ini batas bawah.
  - Studi kasus: 12 makalah prediksi perang saudara ditinjau; galat ditemukan pada 4.
- **Masukan / Arsitektur / Ketimpangan kelas:** tidak relevan (bukan model).
- **Hasil (dengan lokasi):**
  - Taksonomi delapan jenis kebocoran (Hasil > taksonomi):
    - L1, pemisahan latih-uji tidak bersih: L1.1 tanpa himpunan uji; L1.2 *pre-processing* pada latih dan uji bersama; L1.3 seleksi fitur pada latih dan uji bersama; L1.4 duplikat.
    - L2, fitur yang tidak sah (misalnya *proxy* dari luaran).
    - L3, himpunan uji tidak diambil dari distribusi yang menjadi sasaran ilmiah: L3.1 kebocoran temporal; **L3.2 nonindependensi antara sampel latih dan uji** (orang atau unit yang sama muncul di keduanya); L3.3 bias pengambilan sampel.
  - Untuk L3.2, penulis menyarankan validasi silang per blok (*block cross-validation*).
  - *Model info sheets*: 21 pertanyaan berdasarkan taksonomi, untuk mendeteksi dan mencegah kebocoran (templat di suplemen S4).
  - Studi kasus: setelah kebocoran dikoreksi, model ML kompleks tidak lagi lebih baik secara substantif daripada regresi logistik.
  - Contoh bidang medis yang disebut: prediksi hipertensi, histopatologi, diagnostik autisme, deteksi pneumonia dari radiograf dada. EEG hanya muncul lewat daftar pustaka Gambar 1.
- **Klaim yang dapat dipakai makalah:**
  - Pembagian acak per *epoch* pada data tidur adalah contoh kebocoran jenis L3.2: *epoch* dari subjek (bahkan malam) yang sama ada di himpunan latih dan uji. Kutipan: "Nonindependence between training and test samples constitutes leakage".
  - Validasi per subjek proyek adalah bentuk validasi per blok yang disarankan untuk L3.2.
  - Proyek mengukur dampaknya secara langsung: kebocoran menggelembungkan MF1 +10,2 poin (CNN) dan +7,0 poin (*baseline*). Karena gelembungnya lebih besar pada model yang lebih kompleks, keunggulan CNN atas *baseline* tampak lebih lebar di bawah protokol bocor. Ini sejalan dengan pola studi kasus Kapoor & Narayanan: keunggulan model kompleks menyusut setelah kebocoran dikoreksi.
  - Masalah kebocoran bersifat lintas bidang (sedikitnya 294 makalah di 17 bidang; Gambar 1), bukan khas *sleep staging*.
- **Perbedaan dengan dokumen kelompok:**
  - Belum muncul di dokumen kelompok. CATATAN memakai Saeb dkk. (2017) dan Zhu dkk. (2020) untuk kebocoran; makalah ini menambah kerangka umum (taksonomi) dan bukti lintas bidang.
- **BibTeX:**
  ```bibtex
  @article{kapoor2023leakage, author={Kapoor, Sayash and Narayanan, Arvind}, title={Leakage and the Reproducibility Crisis in Machine-Learning-Based Science}, journal={Patterns}, year={2023}, volume={4}, number={9}, pages={100804}, doi={10.1016/j.patter.2023.100804}}
  ```
