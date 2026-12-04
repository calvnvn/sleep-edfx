# phan2022sleeptransformer

- **Rujukan (gaya IEEE):** H. Phan, K. Mikkelsen, O. Y. Chén, P. Koch, A. Mertins, dan M. De Vos, "SleepTransformer: Automatic sleep staging with interpretability and uncertainty quantification," *IEEE Trans. Biomed. Eng.*, vol. 69, no. 8, hlm. 2456–2467, Agu. 2022, doi: 10.1109/TBME.2022.3147187.
- **DOI:** 10.1109/TBME.2022.3147187 | **Crossref:** cocok (judul sama; *IEEE Transactions on Biomedical Engineering*; vol. 69, no. 8; hlm. 2456–2467; Agustus 2022; enam penulis sama). Crossref mengeja "Oliver Y. Chen" tanpa diakritik.
- **Akses yang dibaca:**
  - arXiv:2105.11043v3 (26 Januari 2022), bertanda telah terbit di IEEE TBME, dibaca lewat ar5iv: https://ar5iv.labs.arxiv.org/html/2105.11043.
  - Nomor tabel dan bagian mengikuti versi arXiv.
- **Status:** [B] dibaca dari sumber asli (Bag. VI: data, protokol, Bag. VI-C-1; Tabel I; Tabel III).
- **Data dan protokol:**
  - SHHS dan SleepEDF-78 (78 subjek sehat, usia 25–101, versi 2018 Sleep-EDF Expanded). Makalah tidak menyebut "SC" secara eksplisit.
  - Rekaman dipangkas dari 30 menit sebelum sampai 30 menit sesudah bagian *in-bed*.
  - Validasi silang 10-*fold* pada SleepEDF-78; tiap iterasi 7 subjek latih disisihkan sebagai validasi.
  - Cara agregasi metrik (*pooled* atau rerata per *fold*) tidak dinyatakan; Tabel I tanpa simpangan baku.
- **Masukan:** EEG Fpz-Cz saja. Citra waktu-frekuensi: STFT jendela 2 detik, tumpang-tindih 50%, FFT 256 titik (29 bingkai × 128 bin).
- **Arsitektur:**
  - Transformer dua tingkat: *epoch transformer* dan *sequence transformer*, klasifikasi *sequence-to-sequence*.
  - Panjang urutan *L* = 21 *epoch*, dipilih dari {11, 21, 31, 41, 51}; angka tiap *L* tidak dilaporkan.
  - 3,70 × 10⁶ parameter (Tabel III).
  - Interpretabilitas dari skor *attention* (tingkat *epoch* dan urutan); ketidakpastian berbasis entropi.
- **Ketimpangan kelas:** tidak ada pembobotan kelas; *cross-entropy* atas urutan (pers. 17).
- **Hasil (dengan lokasi):** Tabel I, blok SleepEDF-78. Kolom per kelas adalah F1 per kelas ("Class-wise MF1").
  - SleepTransformer (inisialisasi acak): ACC 81,4; κ 0,743; MF1 74,3; F1 W 91,7, **N1 40,4**, N2 84,3, N3 77,9, REM 77,2.
  - SleepTransformer* (diinisialisasi dari model yang dilatih pada SHHS): ACC 84,9; κ 0,789; MF1 78,8; F1 W 93,5, **N1 48,5**, N2 86,5, N3 80,9, REM 84,6.
  - Baris model lain di Tabel I dikutip dari makalah lain ("previously reported", Bag. VI-D); jangan dipakai sebagai angka model tersebut.
- **Klaim yang dapat dipakai makalah:**
  - Baris pembanding SC-78 dengan protokol yang paling mirip dengan proyek, kecuali kanal: EEG tunggal, 10-*fold*, ±30 menit, *cross-entropy* tanpa bobot. MF1 74,3; κ 0,743; F1-N1 40,4 (Tabel I).
  - Penulis sendiri menyatakan bahwa pada basis data yang lebih kecil (SleepEDF-78) kinerja SleepTransformer tampak di bawah pesaingnya (Bag. VI-C-1). Arsitektur Transformer tidak otomatis unggul pada data sebesar ini; ini mendukung pilihan Bi-LSTM yang lebih ringan.
  - Pralatih pada SHHS menaikkan MF1 4,5 poin dan F1-N1 8,1 poin (Tabel I; Bag. VI-C-1). Baris bertanda * memakai data tambahan, sehingga tidak setara dengan model yang hanya dilatih pada SC-78, termasuk model proyek.
  - Ukuran ketidakpastian berbasis entropi dapat dipakai untuk meneruskan *epoch* berkeyakinan rendah ke pakar (Abstrak). Relevan untuk arah lanjut di Diskusi.
- **Perbedaan dengan dokumen kelompok:**
  - `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md`, tabel Sleep-EDF-78: SleepTransformer 81,4 / 74,3 / 0,74 / 40,4. **Cocok** dengan Tabel I (κ lengkap 0,743).
  - Dokumen yang sama menulis bahwa SleepTransformer "dilatih di Sleep-EDF-78 dengan hasil kompetitif". Penulis justru menyatakan kinerjanya inferior pada SleepEDF-78 tanpa pralatih; hasil kompetitif (MF1 78,8) hanya dengan inisialisasi dari SHHS.
- **BibTeX:**
  ```bibtex
  @article{phan2022sleeptransformer, author={Phan, Huy and Mikkelsen, Kaare and Ch{\'e}n, Oliver Y. and Koch, Philipp and Mertins, Alfred and De Vos, Maarten}, title={{SleepTransformer}: Automatic Sleep Staging With Interpretability and Uncertainty Quantification}, journal={IEEE Transactions on Biomedical Engineering}, year={2022}, volume={69}, number={8}, pages={2456--2467}, doi={10.1109/TBME.2022.3147187}}
  ```
