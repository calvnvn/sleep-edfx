# phan2019seqsleepnet

- **Rujukan (gaya IEEE):** H. Phan, F. Andreotti, N. Cooray, O. Y. Chén, dan M. De Vos, "SeqSleepNet: End-to-end hierarchical recurrent neural network for sequence-to-sequence automatic sleep staging," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 27, no. 3, hlm. 400–410, Mar. 2019, doi: 10.1109/TNSRE.2019.2896659.
- **DOI:** 10.1109/TNSRE.2019.2896659 | **Crossref:** cocok (judul sama; *IEEE Transactions on Neural Systems and Rehabilitation Engineering*; vol. 27, no. 3; hlm. 400–410; Maret 2019; lima penulis sama). Crossref mengeja "Oliver Y. Chen" tanpa diakritik; arXiv menulis "Chén".
- **Akses yang dibaca:**
  - arXiv:1809.10932v3 (2 Februari 2019), versi penulis bertanda "telah terbit di IEEE TNSRE": https://arxiv.org/pdf/1809.10932.
  - Teks diekstrak; Tabel II dibaca dari halaman yang dirender.
  - **Nomor halaman di bawah adalah halaman arXiv.**
- **Status:** [B] dibaca dari sumber asli (Bag. II, III-A, III-E, V-A, V-B, V-D; Tabel I dan II).
- **Data dan protokol:**
  - **Hanya MASS** (Montreal Archive of Sleep Studies), kelima subset SS1–SS5: 200 subjek, usia 18–76 (Bag. II, hlm. 3).
  - Rekaman ber-*epoch* 20 detik diubah menjadi 30 detik dengan menambah 5 detik di kiri-kanan.
  - Validasi silang 20-*fold* per subjek: tiap putaran 180 subjek latih, 10 validasi, 10 uji. Model terbaik dipilih dari akurasi validasi; keluaran 20 *fold* digabung (Bag. V-A, hlm. 6).
  - **Makalah ini tidak melaporkan hasil apa pun pada Sleep-EDF.**
- **Masukan:**
  - Tiga kanal: EEG C4-A1, EOG rata-rata (ROC-LOC), dan EMG dagu (CHIN1-CHIN2), di-*downsample* ke 100 Hz (Bag. II, hlm. 3).
  - Tiap *epoch* diubah menjadi citra log-spektrum daya (STFT jendela 2 detik, tumpang-tindih 50%, FFT 256 titik) berukuran F = 129 × T = 29 × C = 3 (Bag. III-A, hlm. 3).
  - Panjang urutan *L* = 10, 20, atau 30 *epoch* (Bag. V-B, hlm. 6).
- **Arsitektur:**
  - Lapisan *filterbank* per kanal yang dipelajari.
  - Bi-GRU dengan *attention* di tingkat *epoch*.
  - Bi-GRU di tingkat urutan; klasifikasi *sequence-to-sequence* (banyak-ke-banyak).
  - Keputusan akhir per *epoch* digabung secara multiplikatif dari *L* jendela yang tumpang-tindih (Bag. III–IV).
  - Jumlah total parameter tidak dilaporkan; Tabel I hanya memuat hiperparameter.
- **Ketimpangan kelas:** tidak ada penanganan khusus yang dilaporkan. *Loss*: *cross-entropy* rata-rata atas urutan + regularisasi ℓ2 (pers. 14–15, hlm. 5).
- **Hasil (dengan lokasi):** Tabel II (hlm. 7), MASS 200 subjek:
  - SeqSleepNet-30: ACC 87,1; κ 0,815; MF1 83,3; sensitivitas N1 59,7; selektivitas N1 65,1.
  - SeqSleepNet-20: 87,0 / 0,815 / 83,3. SeqSleepNet-10: 87,0 / 0,814 / 83,2.
  - F1 per kelas tidak dilaporkan; yang dilaporkan sensitivitas dan selektivitas per kelas.
- **Klaim yang dapat dipakai makalah:**
  - SeqSleepNet merumuskan *sleep staging* sebagai klasifikasi *sequence-to-sequence*: urutan *epoch* masuk, seluruh label urutan keluar sekaligus (Abstrak; Bag. I).
  - Ini rujukan yang tepat untuk paradigma banyak-ke-banyak yang dipakai proyek.
  - Untuk angka Sleep-EDF, pakai uji ulang Eldele dkk. (2021, Tabel VI), **dengan label "diuji ulang, 3 *epoch*"**.
- **Perbedaan dengan dokumen kelompok:**
  - CAT 3.2 menulis "Spektrogram; 3 *epoch*". **Keliru untuk model asli:**
    - SeqSleepNet asli memakai urutan 10/20/30 *epoch* pada MASS dengan EEG + EOG + EMG.
    - Konfigurasi 3 *epoch* Fpz-Cz adalah pengaturan uji ulang oleh AttnSleep (Eldele dkk., 2021, Bag. III-D, Tabel VI).
  - CAT 3.2 mengosongkan kolom validasi ("–"). Protokol asli: 20-*fold* per subjek pada MASS (180/10/10 subjek).
  - Angka SC-78 76,3 / 0,76 / 46,0 dan SC-20 78,0 / 0,79 / 43,8 benar sebagai uji ulang (lihat `eldele2021attention`), bukan hasil penulis SeqSleepNet.
- **BibTeX:**
  ```bibtex
  @article{phan2019seqsleepnet, author={Phan, Huy and Andreotti, Fernando and Cooray, Navin and Ch{\'e}n, Oliver Y. and De Vos, Maarten}, title={{SeqSleepNet}: End-to-End Hierarchical Recurrent Neural Network for Sequence-to-Sequence Automatic Sleep Staging}, journal={IEEE Transactions on Neural Systems and Rehabilitation Engineering}, year={2019}, volume={27}, number={3}, pages={400--410}, doi={10.1109/TNSRE.2019.2896659}}
  ```
