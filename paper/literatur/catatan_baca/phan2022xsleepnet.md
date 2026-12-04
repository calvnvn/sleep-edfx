# phan2022xsleepnet

- **Rujukan (gaya IEEE):** H. Phan, O. Y. Chén, M. C. Tran, P. Koch, A. Mertins, dan M. De Vos, "XSleepNet: Multi-view sequential model for automatic sleep staging," *IEEE Trans. Pattern Anal. Mach. Intell.*, vol. 44, no. 9, hlm. 5903–5915, Sep. 2022, doi: 10.1109/TPAMI.2021.3070057.
- **DOI:** 10.1109/TPAMI.2021.3070057 | **Crossref:** cocok sebagian.
  - Judul, keenam penulis, dan jurnal sama.
  - Rekaman Crossref masih versi *early access*: tahun 2021, halaman "1-1", tanpa volume dan nomor.
  - Volume 44, no. 9, hlm. 5903–5915, terbit cetak 1 September 2022 (daring 4 Agustus 2022) diambil dari Europe PMC (PMID 33788679). OpenAlex juga mencatat vol. 44 no. 9.
  - Crossref mengeja "Oliver Y. Chen" tanpa diakritik; arXiv menulis "Chén".
- **Akses yang dibaca:**
  - arXiv:2007.05492v4 (31 Maret 2021), versi penulis bertanda telah terbit di IEEE TPAMI, dibaca lewat render HTML ar5iv: https://ar5iv.labs.arxiv.org/html/2007.05492.
  - Lampiran A–E **tidak termuat** dalam render tersebut. Karena itu rerata ± simpangan baku (Lampiran B) dan F1 per kelas (Lampiran C) tidak dibaca.
  - Nomor tabel dan bagian di bawah mengikuti versi arXiv.
- **Status:** [B] untuk Bag. 4.1 (deskripsi data), Bag. 4.4 (varian *trimming*), Tabel 1 (pembagian data), Tabel 2 (hasil keseluruhan), dan Diskusi (jumlah parameter). **F1-N1 tidak terverifikasi.**
- **Data dan protokol:**
  - SleepEDF-78 disebut "versi 2018 Sleep-EDF Expanded": 78 subjek sehat, usia 25–101 tahun, dua rekaman siang-malam per subjek kecuali subjek 13, 36, dan 52 (satu rekaman). Total 153 rekaman adalah hitungan kami; makalah tidak menyebut "SC" secara eksplisit untuk himpunan ini, tetapi deskripsinya sesuai subset SC.
  - Tabel 1 menulis ukuran 79 subjek, tidak konsisten dengan teks (78).
  - Label R&K; N3 dan N4 digabung; MOVEMENT dan UNKNOWN dibuang.
  - Validasi silang 10-*fold*; 7 subjek validasi per *fold* (Tabel 1). Pembagian per subjek tersirat dari satuan subjek, tidak dinyatakan dengan istilah *subject-wise*.
  - Dua varian data (Bag. 4.4): hanya bagian *in-bed*, dan "±30 mins" (30 menit sebelum dan sesudah bagian *in-bed*, mengikuti DeepSleepNet). **Varian ±30 menit paling dekat dengan protokol proyek.**
  - Metrik dihitung dari keluaran semua *fold* yang digabung (*pooled*), bukan rerata per subjek.
- **Masukan:** EEG Fpz-Cz saja, atau EEG Fpz-Cz + EOG ROC-LOC; tanpa EMG. Dua *view*: sinyal mentah dan citra waktu-frekuensi.
- **Arsitektur:**
  - Model *sequence-to-sequence* dua aliran (mentah dan spektrogram) dengan representasi gabungan.
  - Kecepatan belajar tiap *view* diatur selama pelatihan berdasarkan ukuran generalisasi dan *overfitting* (*gradient blending* adaptif).
  - 5,8 × 10⁶ parameter, sekitar empat kali lebih sedikit daripada DeepSleepNet (22,9 × 10⁶) (Diskusi).
- **Ketimpangan kelas:** tidak ada pembobotan kelas. *Loss*: *cross-entropy* rata-rata atas urutan pada tiap cabang, dijumlahkan dengan bobot cabang yang adaptif (pers. 10–12).
- **Hasil (dengan lokasi):** Tabel 2, SleepEDF-78, ACC / κ / MF1:
  - Varian ±30 menit:
    - XSleepNet2, EEG: 84,0 / 0,778 / 77,9.
    - XSleepNet2, EEG·EOG: 84,0 / 0,778 / 78,7.
    - XSleepNet1, EEG: 83,6 / 0,773 / 77,8.
    - XSleepNet1, EEG·EOG: 84,0 / 0,777 / 78,4.
  - Varian *in-bed* saja: XSleepNet2 EEG 80,3 / 0,727 / 76,4; XSleepNet2 EEG·EOG 80,6 / 0,728 / 76,7.
  - F1-N1: ada di Lampiran C, **tidak terbaca**.
  - Baris model lain di Tabel 2 (SleepEEGNet, U-Time, dll.) adalah angka yang dikutip dari makalah lain; jangan dipakai sebagai angka model tersebut.
- **Klaim yang dapat dipakai makalah:**
  - Baris pembanding untuk tabel SC-78: XSleepNet2 EEG·EOG, ±30 menit, 10-*fold*: MF1 78,7 dan κ 0,778 (Tabel 2). Hasil proyek (MF1 78,0; κ 0,774) berada dalam kisaran sekitar 1 poin. Catat perbedaan protokol: metrik *pooled* vs per subjek, tanpa EMG, model 5,8 juta vs 1,09 juta parameter.
  - Penambahan EOG pada XSleepNet2 menaikkan MF1 hanya 0,8 poin (77,9 → 78,7) dengan κ tetap 0,778 (Tabel 2). Ini sejalan dengan temuan proyek bahwa manfaat modalitas tambahan kecil.
  - Aturan *trimming* menggeser hasil: MF1 varian *in-bed* sekitar 76–77, varian ±30 menit sekitar 78–79 (Tabel 2). Perbandingan lintas makalah wajib menyamakan aturan ini.
- **Perbedaan dengan dokumen kelompok:**
  - `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md`, tabel Sleep-EDF-78, menulis XSleepNet ACC 83,9 / MF1 77,9 / κ 0,78 / F1-N1 49,9.
    - ACC 83,9 tidak ada di Tabel 2 (XSleepNet2 EEG = 84,0; XSleepNet1 EEG = 83,6).
    - F1-N1 49,9 belum terverifikasi karena Lampiran C tidak terbaca. **Jangan dipakai** sampai lampiran dibaca.
  - Tabel Sleep-EDF-20 di dokumen yang sama (86,3 / 80,6 / 0,81) tidak diperiksa dalam catatan ini.
- **BibTeX:**
  ```bibtex
  @article{phan2022xsleepnet, author={Phan, Huy and Ch{\'e}n, Oliver Y. and Tran, Minh C. and Koch, Philipp and Mertins, Alfred and De Vos, Maarten}, title={{XSleepNet}: Multi-View Sequential Model for Automatic Sleep Staging}, journal={IEEE Transactions on Pattern Analysis and Machine Intelligence}, year={2022}, volume={44}, number={9}, pages={5903--5915}, doi={10.1109/TPAMI.2021.3070057}}
  ```
