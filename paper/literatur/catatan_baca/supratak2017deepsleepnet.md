# supratak2017deepsleepnet

- **Rujukan (gaya IEEE):** A. Supratak, H. Dong, C. Wu, dan Y. Guo, "DeepSleepNet: A model for automatic sleep stage scoring based on raw single-channel EEG," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 25, no. 11, hlm. 1998–2008, Nov. 2017, doi: 10.1109/TNSRE.2017.2721116.
- **DOI:** 10.1109/TNSRE.2017.2721116 | **Crossref:** cocok (judul sama; *IEEE Transactions on Neural Systems and Rehabilitation Engineering*; vol. 25, no. 11; hlm. 1998–2008; November 2017; penulis Akara Supratak, Hao Dong, Chao Wu, Yike Guo).
- **Akses yang dibaca:**
  - arXiv:1703.04046v2 (3 Agustus 2017), versi penulis yang bertanda "telah terbit di IEEE TNSRE".
  - Berkas lokal `D:\Downloads\1703.04046v2.pdf`; teks diekstrak, Tabel I–IV dibaca dari halaman yang dirender.
  - **Nomor halaman di bawah adalah halaman arXiv (1–12)**, bukan halaman jurnal.
- **Status:** [B] dibaca dari sumber asli (versi akhir penulis di arXiv). Bag. II-C, III, IV-A, IV-B, IV-D; Tabel I, III, IV.
- **Data dan protokol:**
  - Sleep-EDF: 20 subjek SC (usia 28,7 ± 2,9), anotasi R&K, N3+N4 digabung, MOVEMENT/UNKNOWN dibuang. *Wake* hanya 30 menit sebelum dan sesudah periode tidur (hlm. 5).
  - Juga MASS SS3 (62 subjek, F4-EOG(Left), AASM).
  - Validasi silang *k*-*fold* per subjek: *k* = 20 untuk Sleep-EDF dan 31 untuk MASS. Subjek uji tidak pernah masuk data latih; prediksi semua *fold* digabung (Bag. IV-B, hlm. 5).
  - Tidak ada *early stopping* maupun himpunan validasi. Hiperparameter dipilih dari percobaan awal pada *fold* pertama MASS (Bag. IV-D dan IV-F, hlm. 5–6).
- **Masukan:**
  - EEG kanal tunggal, sinyal 1D mentah 30 detik, 100 Hz; Fpz-Cz dan Pz-Oz diuji terpisah.
  - Catatan: teks Bag. IV-A (hlm. 5) menulis "Pz-Cz", sedangkan Tabel IV menulis Pz-Oz. Ini salah ketik di sumber; kanal Sleep-EDF yang benar adalah Pz-Oz.
- **Arsitektur:**
  - *Representation learning*: dua CNN paralel (Bag. II-C, hlm. 3; Gbr. 1).
    - CNN-1: lapisan konvolusi pertama dengan ukuran filter Fs/2 dan *stride* Fs/16.
    - CNN-2: ukuran filter Fs × 4 dan *stride* Fs/2.
  - *Sequence residual learning*: dua lapisan Bi-LSTM (dengan *peephole*) + koneksi pintas (*shortcut*) berlapisan *fully-connected* (Bag. II-B, hlm. 3).
  - Jumlah parameter tidak dilaporkan di makalah. SalientSleepNet (Tabel 1) mencantumkan 21 juta, tetapi itu sumber sekunder.
- **Ketimpangan kelas:** pelatihan dua tahap (Algoritme 1, Bag. III, hlm. 3–4).
  - Tahap pra-latih: CNN dilatih pada himpunan latih yang di-*oversample*, yaitu kelas minoritas diduplikasi sampai semua kelas seimbang.
  - Tahap *fine-tuning*: seluruh model dilatih pada urutan asli (tidak seimbang) dengan dua laju belajar, 1e-6 untuk CNN dan 1e-4 untuk bagian sekuensial.
  - *Loss*: *cross-entropy* biasa, tanpa bobot.
- **Hasil (dengan lokasi):**
  - Tabel I (hlm. 5), Sleep-EDF: W 7.927, N1 2.804, N2 17.799, N3 5.703, REM 7.717; total 41.950.
  - Tabel IV (hlm. 7), Sleep-EDF (SC-20), validasi independen:
    - Fpz-Cz: ACC 82,0; MF1 76,9; κ 0,76; F1 W 84,7, N1 46,6, N2 85,9, N3 84,8, REM 82,4.
    - Pz-Oz: ACC 79,8; MF1 73,1; κ 0,72; F1-N1 37.
  - Tabel III (hlm. 6), matriks konfusi Fpz-Cz 20-*fold*: N1 presisi 43,5, *recall* 50,1, F1 46,6.
  - Tabel IV, MASS (F4-EOG(Left), 31-*fold*): ACC 86,2; MF1 81,7; κ 0,80.
- **Klaim yang dapat dipakai makalah:**
  - Model CNN + Bi-LSTM dapat belajar langsung dari EEG mentah dengan dua lebar kernel: kernel kecil untuk pola temporal, kernel besar untuk komponen frekuensi (Bag. II-C, hlm. 3).
  - Fpz-Cz memberi kinerja lebih baik daripada Pz-Oz (Tabel IV; Bag. IV-H, hlm. 6).
  - Penulis menolak membandingkan diri dengan metode yang mencampur *epoch* subjek uji ke data latih, karena skema itu menaikkan kinerja secara semu (Bag. IV-H, hlm. 6). Ini dukungan langsung untuk argumen validasi per subjek.
- **Perbedaan dengan dokumen kelompok:**
  - Semua klaim kelompok **cocok**: SC-20 Fpz-Cz MF1 76,9, κ 0,76, F1-N1 46,6; Pz-Oz MF1 73,1; Tabel I W 7.927, total 41.950; 20-*fold*; *oversampling* saat pra-latih; kernel Fs/2 dan Fs × 4.
  - Koreksi kecil UTS V4 (79,8 adalah akurasi Pz-Oz, MF1-nya 73,1) sudah benar.
  - Total 41.950 berbeda dari AttnSleep (42.308). Selisihnya hanya pada W (7.927 vs 8.285), sedangkan N1–REM identik. Selisih ini akibat aturan *trimming* yang berbeda tipis.
- **BibTeX:**
  ```bibtex
  @article{supratak2017deepsleepnet, author={Supratak, Akara and Dong, Hao and Wu, Chao and Guo, Yike}, title={{DeepSleepNet}: A Model for Automatic Sleep Stage Scoring Based on Raw Single-Channel {EEG}}, journal={IEEE Transactions on Neural Systems and Rehabilitation Engineering}, year={2017}, volume={25}, number={11}, pages={1998--2008}, doi={10.1109/TNSRE.2017.2721116}}
  ```
