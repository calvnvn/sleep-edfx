# supratak2020tinysleepnet

- **Rujukan (gaya IEEE):** A. Supratak dan Y. Guo, "TinySleepNet: An efficient deep learning model for sleep stage scoring based on raw single-channel EEG," dalam *Proc. 42nd Annu. Int. Conf. IEEE Eng. Med. Biol. Soc. (EMBC)*, Jul. 2020, hlm. 641–644, doi: 10.1109/EMBC44109.2020.9176741.
- **DOI:** 10.1109/EMBC44109.2020.9176741 | **Crossref:** cocok (judul sama; *2020 42nd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*; hlm. 641–644; Juli 2020; penulis Akara Supratak, Yike Guo; tipe *proceedings-article*).
- **Akses yang dibaca:**
  - Teks makalah: **tidak ada versi terbuka yang ditemukan** (tidak ada di arXiv; README penulis hanya menautkan IEEE Xplore). Abstrak dibaca dari halaman repositori HKBU Scholars.
  - Repositori penulis https://github.com/akaraspt/tinysleepnet:
    - gambar tabel kinerja `img/compare_performance.png` (tangkapan layar tabel perbandingan);
    - kode `config/sleepedf.py` dan `train.py`.
- **Status:** campuran.
  - [B] untuk angka hasil, karena dibaca dari gambar tabel di repositori penulis.
  - [B] untuk bobot kelas dan pembagian subjek, karena dibaca dari kode penulis (implementasi, bukan teks makalah).
  - [A] untuk klaim lain tentang isi makalah (hanya abstrak).
  - Bila makalah dapat diakses lewat sesi institusi, baca untuk menaikkan semuanya ke [B].
- **Data dan protokol:**
  - Gambar tabel README:
    - "Sleep-EDF-v1" (setara SC-20): Fpz-Cz, 100 Hz, 20-*fold*, 44.220 *epoch* uji.
    - "Sleep-EDF" (setara SC-78): Fpz-Cz, 10-*fold*, 199.352 *epoch* uji.
    - MASS SS1–SS5 dengan 19–31 *fold*.
  - Jumlah *epoch* uji (44.220 dan 199.352) lebih besar daripada AttnSleep (42.308 dan 195.479). Artinya aturan *trimming* berbeda; detailnya tidak dapat dipastikan tanpa teks makalah.
  - Kode `train.py`:
    - ID subjek dibagi ke *n_folds* kelompok (`np.array_split`); satu kelompok menjadi uji.
    - 10% subjek latih diambil acak sebagai validasi.
    - Pembagian ini per subjek.
- **Masukan:** EEG kanal tunggal (Fpz-Cz untuk Sleep-EDF), sinyal 1D mentah. Konfigurasi kode: 3.000 sampel per *epoch*, panjang urutan latih 20 *epoch* (`config/sleepedf.py`).
- **Arsitektur:**
  - Menurut kode (`model.py`): CNN dengan konvolusi pertama 128 filter (kernel Fs/2, *stride* Fs/16) dan tiga konvolusi 128 filter berkernel 8, diikuti satu lapisan RNN 128 unit (jenis sel tidak saya periksa).
  - Abstrak: model memiliki parameter lebih sedikit daripada model sebelumnya, dengan augmentasi data untuk ketahanan terhadap pergeseran waktu.
  - **Jumlah parameter ≈ 1,3 juta belum terverifikasi dari makalah asli.** Angka 1,3M tercetak di Tabel 1 SalientSleepNet (Jia dkk., 2021, hlm. 2619), yaitu sumber sekunder.
- **Ketimpangan kelas:** menurut kode penulis (`train.py`), bila `weighted_cross_ent` aktif (aktif di `config/sleepedf.py`), *cross-entropy* diberi bobot [1,0; 1,5; 1,0; 1,0; 1,0], yaitu hanya N1 dinaikkan ke 1,5. Apakah ini juga dinyatakan di makalah belum diperiksa.
- **Hasil (dengan lokasi):** semuanya dilaporkan penulis sendiri, dari gambar tabel README `img/compare_performance.png`.
  - Sleep-EDF-v1 (SC-20), Fpz-Cz, 20-*fold*: ACC 85,4; MF1 80,5; κ 0,80; F1 W 90,1, N1 51,4, N2 88,5, N3 88,3, REM 84,3.
  - Sleep-EDF (SC-78), Fpz-Cz, 10-*fold*: ACC 83,1; MF1 78,1; κ 0,77; F1 W 92,8, N1 51,0, N2 85,3, N3 81,1, REM 80,3.
  - Angka yang sama (MF1, ACC, F1 per kelas) dikutip ulang di Tabel 1 SalientSleepNet (IJCAI 2021, hlm. 2619).
- **Klaim yang dapat dipakai makalah:**
  - Model CNN + LSTM ringkas pada EEG kanal tunggal mencapai MF1 78,1 dan F1-N1 51,0 pada SC-78 dengan 10-*fold* (gambar tabel README penulis).
  - Untuk makalah, sitasi tetap ke makalah EMBC. Tandai bahwa angka dibaca dari repositori penulis sampai teks makalah dibaca.
- **Perbedaan dengan dokumen kelompok:**
  - CAT 3.2: "F1-N1 SC-78 sekitar 51,0" **cocok** (51,0).
  - "Sekitar 1,3 juta parameter" berasal dari Tabel 1 SalientSleepNet, bukan dari makalah TinySleepNet. Tetap tandai sebagai sekunder.
  - CAT 3.2 mengisi ketimpangan kelas dengan "–". Kode penulis memakai *cross-entropy* berbobot (N1 = 1,5).
  - CAT 3.2 menulis "k-*fold*". Rinciannya: 20-*fold* untuk SC-20 dan 10-*fold* untuk SC-78.
  - CAT 3.2 menulis "LSTM satu arah". Ini sesuai konfigurasi kode (satu lapisan RNN 128 unit), tetapi belum dicek di teks makalah.
  - Tabel perbandingan SC-78 di CAT 3.3 **tidak memuat TinySleepNet**, padahal hasilnya per subjek (10-*fold*) dan setara model proyek (MF1 78,1; κ 0,77; F1-N1 51,0).
- **BibTeX:**
  ```bibtex
  @inproceedings{supratak2020tinysleepnet, author={Supratak, Akara and Guo, Yike}, title={{TinySleepNet}: An Efficient Deep Learning Model for Sleep Stage Scoring based on Raw Single-Channel {EEG}}, booktitle={2020 42nd Annual International Conference of the IEEE Engineering in Medicine \& Biology Society (EMBC)}, year={2020}, pages={641--644}, doi={10.1109/EMBC44109.2020.9176741}}
  ```
