# pathak2021stqs

- **Rujukan (gaya IEEE):** S. Pathak, C. Lu, S. B. Nagaraj, M. van Putten, dan C. Seifert, "STQS: Interpretable multi-modal spatial-temporal-sequential model for automatic sleep scoring," *Artificial Intelligence in Medicine*, vol. 114, art. 102038, Apr. 2021, doi: 10.1016/j.artmed.2021.102038.
- **DOI:** 10.1016/j.artmed.2021.102038 | **Crossref:** cocok (judul "STQS: Interpretable multi-modal Spatial-Temporal-seQuential model for automatic Sleep scoring"; *Artificial Intelligence in Medicine* vol. 114, nomor artikel 102038; April 2021; lima penulis sesuai urutan di atas; lisensi Elsevier dan CC BY 4.0). PubMed (PMID 33875157) sama.
- **Akses yang dibaca:** abstrak PubMed (PMID 33875157) melalui Europe PMC dan Semantic Scholar, diakses 3 Desember 2026. Teks lengkap berstatus akses terbuka *hybrid* (CC BY) di ScienceDirect, dan salinan repositori Universitas Groningen tersedia di CORE, tetapi keduanya menolak akses otomatis (HTTP 403). Tidak ditemukan versi arXiv.
- **Status:** [A] abstrak dan metadata saja. Teks lengkap terbuka dan dapat dibaca manual untuk menaikkan status ke [B].
- **Data dan protokol:** SHHS dan satu himpunan data internal (*in-house*) (abstrak). Ukuran subset, pembagian data, jumlah *fold*, dan pemisahan per subjek tidak diketahui.
- **Masukan:** Tiga modalitas: EEG, EOG, dan EMG (abstrak).
- **Arsitektur:** CNN untuk fitur spasio-temporal, Bi-LSTM untuk informasi sekuensial, dan sambungan residual yang menggabungkan keduanya (abstrak). Jumlah parameter tidak diketahui.
- **Ketimpangan kelas:** Tidak diketahui dari abstrak.
- **Hasil (dengan lokasi):** SHHS: ACC 85, MF1 79; *in-house*: ACC 77, MF1 73 (abstrak, dibulatkan). κ dan F1-N1 tidak tersedia.
- **Klaim yang dapat dipakai makalah:** Hanya kualitatif (abstrak): (1) arsitektur CNN + Bi-LSTM multimodal EEG + EOG + EMG; (2) ablasi penulis menunjukkan lapis LSTM menambah kinerja dibanding CNN spasio-temporal saja, sedangkan sambungan residual tidak; (3) analisis interpretabilitas menunjukkan keputusan model selaras dengan pedoman AASM; (4) penulis membandingkan model multimodal dan kanal tunggal dan menyarankan riset ke depan berfokus pada model multimodal.
- **Perbedaan dengan dokumen kelompok:**
  - Angka X3 (akurasi ≈ 85%, MF1 79% pada SHHS) cocok dengan abstrak, tetapi berstatus [A]; matriks melarang angka [A] dipakai sebagai pembanding.
  - X3 "dataset utama SHHS dan dataset internal, bukan Sleep-EDF" dan "penambahan LSTM meningkatkan performa": sesuai abstrak.
  - CAT 14.4 mengisi kolom ketimpangan kelas dan protokol dengan "–": tetap tidak diketahui.
  - Judul resmi memakai kapitalisasi khas "Spatial-Temporal-seQuential"; draf Overleaf (b7) sudah sesuai.
  - Status [K] dapat dinaikkan ke [A].
- **BibTeX:**
  ```bibtex
  @article{pathak2021stqs, author={Pathak, Shreyasi and Lu, Changqing and Nagaraj, Sunil Belur and van Putten, Michel and Seifert, Christin}, title={{STQS}: Interpretable multi-modal {Spatial-Temporal-seQuential} model for automatic Sleep scoring}, journal={Artificial Intelligence in Medicine}, year={2021}, volume={114}, pages={102038}, doi={10.1016/j.artmed.2021.102038}}
  ```
