# pradeepkumar2024toward

- **Rujukan (gaya IEEE):** J. Pradeepkumar, M. Anandakumar, V. Kugathasan, D. Suntharalingham, S. L. Kappel, A. C. De Silva, dan C. U. S. Edussooriya, "Toward interpretable sleep stage classification using cross-modal transformers," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 32, hlm. 2893–2904, 2024, doi: 10.1109/TNSRE.2024.3438610.
- **DOI:** 10.1109/TNSRE.2024.3438610 | **Crossref:** cocok (judul sama; *IEEE Transactions on Neural Systems and Rehabilitation Engineering*; vol. 32; hlm. 2893–2904; 2024; tujuh penulis sama). Judul versi arXiv memakai "Towards", versi terbit "Toward".
- **Akses yang dibaca:**
  - arXiv:2208.06991v4, HTML: https://arxiv.org/html/2208.06991v4 (memuat catatan "© 2024 IEEE").
  - Dicocokkan dengan render ar5iv (https://ar5iv.labs.arxiv.org/html/2208.06991); angka Tabel I dan III sama.
  - Versi penerbit (TNSRE, akses terbuka) tidak dibuka; nomor tabel mengikuti arXiv v4.
- **Status:** [B] dibaca dari sumber asli (bagian data dan protokol, Lampiran pembagian *fold*, Tabel I, Tabel III, Tabel V).
- **Data dan protokol:**
  - Sleep-EDF-78: subset *sleep cassette* (SC) Sleep-EDF 2018, 153 rekaman dari 78 subjek sehat. Juga SHHS.
  - *Epoch* MOVEMENT dan "?" dibuang; Wake dipangkas menjadi 30 menit sebelum dan sesudah periode tidur.
  - 415.465 *epoch* terekstraksi; 196.350 tersisa sesudah *trimming*.
  - Validasi silang **5-*fold*** per subjek (lima kelompok subjek acak; Lampiran). Skema 5-*fold* yang sama juga dipakai untuk menyetel hiperparameter dan arsitektur; tidak ada himpunan validasi terpisah untuk Sleep-EDF.
- **Masukan:** EEG Fpz-Cz + EOG horizontal, sinyal mentah. Pz-Oz dan EMG dagu tidak dipakai.
- **Arsitektur:**
  - Ekstraksi fitur per modalitas dari sinyal mentah, lalu Transformer lintas-modal (*cross-modal attention*).
  - *Epoch Cross-Modal Transformer* (satu *epoch*, sekitar 0,32 juta parameter).
  - *Sequence Cross-Modal Transformer* dengan 5/10/15/21 *epoch* (sekitar 1,42/2,77/4,05/5,59 juta parameter; Tabel I dan V).
- **Ketimpangan kelas:** *cross-entropy* tertimbang dengan bobot {1, 2, 1, 2, 2}. Pemetaan bobot ke kelas tidak dinyatakan eksplisit; bila mengikuti urutan W, N1, N2, N3, REM (Bag. III-A), N1, N3, dan REM berbobot 2 (inferensi kami).
- **Hasil (dengan lokasi):** Sleep-EDF-78.
  - Tabel I, ACC / κ / MF1:
    - *Epoch* CMT: 80,8 ± 1,1 / 0,736 ± 0,014 / 74,7.
    - *Sequence* CMT-5: 83,7 / 0,776 / 78,4.
    - *Sequence* CMT-10: 84,0 / 0,781 / 79,0.
    - *Sequence* CMT-15: 84,3 ± 1,3 / 0,785 ± 0,017 / **79,4**.
    - *Sequence* CMT-21: 84,1 / 0,781 / 79,2.
  - Tabel III, F1 N1: *Epoch* CMT 45,3; CMT-5 52,4; CMT-10 53,6; **CMT-15 54,3**; CMT-21 54,3. CMT-15 untuk W/N2/N3/REM: 93,5 / 85,5 / 77,0 / 86,7.
  - Dasar simpangan baku (± antar-*fold* atau lainnya) tidak diperiksa.
  - Baris model lain di Tabel I dikutip dari makalah lain; jangan dipakai sebagai angka model tersebut.
- **Klaim yang dapat dipakai makalah:**
  - Pembanding multimodal (EEG + EOG) terbaru pada SC-78 per subjek: CMT-15 MF1 79,4; κ 0,785; F1-N1 54,3 (Tabel I, III). Hasil proyek (78,0; 0,774; 52,7) berada dalam sekitar 1,5 poin. Catat perbedaan protokol: 5-*fold* vs 10-*fold*, CE tertimbang vs tanpa bobot, sekitar 4 juta vs 1,09 juta parameter, dan penyetelan hiperparameter memakai *fold* yang sama.
  - Bukti manfaat konteks waktu pada SC-78: dari satu *epoch* ke urutan 15 *epoch*, MF1 naik 4,7 poin (74,7 → 79,4) dan F1-N1 naik 9,0 poin (45,3 → 54,3); kenaikan mendatar sesudah 10–15 *epoch* (Tabel I, III). Sejalan dengan ablasi proyek: hanya konteks waktu (Bi-LSTM) yang terbukti membantu.
- **Perbedaan dengan dokumen kelompok:**
  - Belum muncul di dokumen kelompok.
  - Jumlah *epoch* sesudah *trimming* (196.350) berbeda dari proyek (195.469) dan AttnSleep (195.479). Selisih sekitar 880 *epoch* kemungkinan berasal dari aturan batas jendela Wake; tidak diverifikasi. Sebutkan bila angka dibandingkan.
- **BibTeX:**
  ```bibtex
  @article{pradeepkumar2024toward, author={Pradeepkumar, Jathurshan and Anandakumar, Mithunjha and Kugathasan, Vinith and Suntharalingham, Dhinesh and Kappel, Simon L. and De Silva, Anjula C. and Edussooriya, Chamira U. S.}, title={Toward Interpretable Sleep Stage Classification Using Cross-Modal Transformers}, journal={IEEE Transactions on Neural Systems and Rehabilitation Engineering}, year={2024}, volume={32}, pages={2893--2904}, doi={10.1109/TNSRE.2024.3438610}}
  ```
