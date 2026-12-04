# fu2021deep

- **Rujukan (gaya IEEE):** M. Fu, Y. Wang, Z. Chen, J. Li, F. Xu, X. Liu, dan F. Hou, "Deep learning in automatic sleep staging with a single channel electroencephalography," *Front. Physiol.*, vol. 12, Art. no. 628502, Mar. 2021, doi: 10.3389/fphys.2021.628502.
- **DOI:** 10.3389/fphys.2021.628502 | **Crossref:** cocok (judul sama; *Frontiers in Physiology*; vol. 12; nomor artikel 628502; terbit 3 Maret 2021; tujuh penulis sama urutannya).
- **Akses yang dibaca:** PDF lokal versi penerbit (akses terbuka), `D:\Downloads\fphys-12-628502.pdf`. Teks diekstrak; Tabel 1–5 dibaca dari halaman yang dirender.
- **Status:** [B] dibaca dari sumber asli (Bag. *Materials and Methods*, *Datasets Splitting Strategy*, *Experimental Setting*, *Results*; Tabel 2, 3, 5).
- **Data dan protokol:**
  - "PSEE" (PhysioNet Sleep-EDF Expanded): 20 subjek sehat SC (10 laki-laki, 10 perempuan, 25–34 tahun), dua PSG per subjek, anotasi diubah ke 5 kelas.
  - Hanya data dari 30 menit sebelum awal tidur sampai 30 menit sesudah *epoch* tidur terakhir yang dipakai (hlm. 3).
  - Total 41.663 *epoch*: W 19,2%, N1 6,6%, N2 42,2%, N3 13,4%, REM 18,5% (Tabel 2, hlm. 3).
  - Juga DREAMS Subjects (20 subjek).
  - Validasi silang **5-*fold* per subjek**: subjek dibagi 5 kelompok; satu kelompok uji, sisanya latih; hasil digabung (hlm. 4).
  - **Catatan metodologis:** hiperparameter (dimensi masukan, jumlah unit, ukuran filter) ditentukan lewat *grid search* dengan *fold* pertama sebagai himpunan uji (hlm. 4). Tidak ada himpunan validasi terpisah, sehingga hasil berpotensi bias optimistis.
- **Masukan:** EEG kanal tunggal, sinyal mentah 30 detik yang dipotong menjadi vektor berdimensi *m* = 5 tanpa tumpang-tindih (pers. 1, hlm. 3). Fpz-Cz dan Pz-Oz diuji terpisah.
- **Arsitektur:**
  - AT-BiLSTM: tiga lapisan Bi-LSTM bertumpuk (256 unit) di dalam satu *epoch* + lapisan *attention* + FC + *softmax* (Gbr. 1; hlm. 3–5).
  - Tanpa CNN; tanpa konteks antar-*epoch*.
  - Jumlah parameter tidak dilaporkan.
  - Pembanding: CNN, LSTM, BiLSTM, CNN-LSTM, CNN-BiLSTM yang dibangun penulis.
- **Ketimpangan kelas:** tidak ditangani. *Loss*: *cross-entropy* standar (hlm. 4–5).
- **Hasil (dengan lokasi):**
  - Tabel 3 (hlm. 6), PSEE, AT-BiLSTM:
    - Fpz-Cz: ACC 83,78; κ 0,766; MF1 82,14; AUC 96,08.
    - Pz-Oz: ACC 80,79; κ 0,731; MF1 79,27; AUC 93,63.
  - Tabel 5 (hlm. 7), AT-BiLSTM Fpz-Cz, presisi / sensitivitas per kelas: W 86,38 / 89,42; N1 45,06 / 25,76; N2 87,82 / 89,18; N3 88,88 / 89,62; REM 76,84 / 82,18.
  - F1 per kelas tidak dilaporkan.
  - **Hitung ulang saya dari Tabel 5:**
    - F1 per kelas: W 87,9; **N1 32,8**; N2 88,5; N3 89,3; REM 79,4. **Rerata 75,6**, bukan 82,14.
    - Akurasi yang diturunkan dari sensitivitas dan porsi kelas Tabel 2 adalah 83,7, cocok dengan Tabel 3.
    - Jadi MF1 82,14 di Tabel 3 **tidak dapat direkonstruksi** dari metrik per kelas di makalah yang sama.
  - Inkonsistensi lain di sumber:
    - Teks Hasil (hlm. 6) menyebut MAUC 97,45% (Fpz-Cz) dan 96,33% (Pz-Oz), sedangkan Tabel 3 mencetak AUC 96,08 dan 93,63.
    - Baris Pz-Oz AT-BiLSTM di Tabel 5 berisi angka presisi dan sensitivitas yang identik (82,58 / 40,24 / 84,64 / 84,84 / 71,76), kemungkinan salah salin.
- **Klaim yang dapat dipakai makalah:**
  - Studi ini contoh validasi per subjek (5-*fold*) pada SC-20 yang secara eksplisit menolak pembagian per *epoch*, karena *epoch* satu subjek dapat muncul di data latih dan uji (hlm. 4; Gbr. 3).
  - EEG frontal (Fpz-Cz) memberi kinerja lebih baik daripada Pz-Oz pada semua arsitektur yang diuji (Tabel 3; hlm. 6).
  - N1 paling sulit: sensitivitas N1 hanya 25,76% pada Fpz-Cz (Tabel 5).
- **Perbedaan dengan dokumen kelompok:**
  - Angka yang diklaim (Fpz-Cz MF1 82,14, κ 0,766; Pz-Oz 79,27 / 0,731; 5-*fold* per subjek) **cocok dengan Tabel 3**. Namun:
    1. MF1 82,14 tidak konsisten dengan Tabel 5 (rekonstruksi ≈ 75,6). CAT 3.3 menempatkan Fu dkk. di atas model proyek pada SC-20 (82,14 vs 80,1). Perbandingan itu **tidak layak tanpa catatan**. Saran: keluarkan dari tabel pembanding MF1, atau beri catatan kaki tentang inkonsistensi ini.
    2. Hiperparameter disetel pada *fold* uji pertama.
    3. Totalnya 41.663 *epoch*, bukan 42.308, dan validasinya 5-*fold*, bukan 20-*fold*.
  - UTS menulis "F1 N1 tidak dilaporkan secara eksplisit". Itu benar; F1-N1 yang dapat diturunkan dari Tabel 5 sekitar 32,8 (hitung ulang, bukan angka penulis).
  - Bila ingin dikutip, kutip sebagai turunan.
- **BibTeX:**
  ```bibtex
  @article{fu2021deep, author={Fu, Mingyu and Wang, Yitian and Chen, Zixin and Li, Jin and Xu, Fengguo and Liu, Xinyu and Hou, Fengzhen}, title={Deep Learning in Automatic Sleep Staging With a Single Channel Electroencephalography}, journal={Frontiers in Physiology}, year={2021}, volume={12}, pages={628502}, doi={10.3389/fphys.2021.628502}}
  ```
  Catatan: `pages` berisi nomor artikel.
