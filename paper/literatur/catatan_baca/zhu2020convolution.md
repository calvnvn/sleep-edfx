# zhu2020convolution

- **Rujukan (gaya IEEE):** T. Zhu, W. Luo, dan F. Yu, "Convolution- and attention-based neural network for automated sleep stage classification," *Int. J. Environ. Res. Public Health*, vol. 17, no. 11, Art. no. 4152, Jun. 2020, doi: 10.3390/ijerph17114152.
- **DOI:** 10.3390/ijerph17114152 | **Crossref:** cocok (judul sama; *International Journal of Environmental Research and Public Health*; vol. 17, no. 11; "page" 4152, yaitu nomor artikel; terbit 10 Juni 2020; penulis Tianqi Zhu, Wei Luo, Feng Yu).
- **Akses yang dibaca:** PDF lokal versi penerbit (akses terbuka, CC BY 4.0), `D:\Downloads\ijerph-17-04152-v2.pdf`. Teks diekstrak; Tabel 1, 3, 4, 6 dibaca dari halaman yang dirender.
- **Status:** [B] dibaca dari sumber asli (Bag. 2.1, 2.3.1, 2.3.2, 3.1, 3.4; Tabel 1, 3, 4, 6).
- **Data dan protokol:**
  - Dua eksperimen dengan **himpunan data dan skema pembagian yang berbeda sekaligus** (Bag. 2.1 dan 2.3.2, hlm. 3 dan 7):
    1. "sleep-edf" (versi lama, 8 rekaman: menurut penulis 4 subjek sehat dan 4 subjek dengan gangguan tidur), 15.188 *epoch*. Dibagi **per *epoch*** 70% latih dan 30% uji.
    2. "sleep-edfx", 20 rekaman sehat pertama (subjek 0–19), 42.269 *epoch*. **Leave-one-subject-out**: 19 subjek latih, 1 uji, diulang 20 kali.
  - *Wake* dipertahankan 30 menit sebelum *epoch* tidur pertama dan sesudah *epoch* tidur terakhir; N3+N4 digabung (hlm. 3).
  - Tidak ada himpunan validasi dan tidak ada *early stopping*. Model akhir adalah ansambel bobot dari lima *epoch* pelatihan terakhir (hlm. 7).
- **Masukan:** EEG Fpz-Cz kanal tunggal, sinyal mentah, dinormalisasi *z-score* per individu (hlm. 3).
- **Arsitektur:**
  - CNN pada jendela-jendela sinyal di dalam *epoch*.
  - Lapisan *attention* intra-*epoch* dan antar-*epoch* (menggantikan RNN).
  - Jumlah parameter tidak dilaporkan.
- **Ketimpangan kelas:** *cross-entropy* berbobot (pers. 5, hlm. 6–7). Bobot tidak dihitung dari frekuensi kelas, tetapi ditetapkan manual: kelas mayoritas 1,0, menengah 2,0, minoritas 4,0.
  - sleep-edf: W 1,0; **N1 4,0**; N2 2,0; N3 2,0; REM 2,0.
  - sleep-edfx: W 2,0; **N1 4,0**; N2 2,0; N3 1,0; REM 2,0.
- **Hasil (dengan lokasi):** κ tidak dilaporkan.
  - Tabel 3 (hlm. 8), sleep-edf, per *epoch* 70/30: ACC 93,7; MF1 84,5; F1 W 98,6, N1 52,5, N2 92,1, N3 87,3, REM 91,8.
  - Tabel 4 (hlm. 8), sleep-edfx 20 subjek, LOSO: ACC 82,8; MF1 77,8; F1 W 90,3, **N1 47,1** (presisi 42,1; *recall* 53,4), N2 86,0, N3 82,1, REM 83,2.
  - Tabel 1 (hlm. 3), sleep-edfx: W 8.246, N1 2.804, N2 17.799, N3 5.703, REM 7.717; total 42.269.
  - Tabel 6 (hlm. 10) mengutip model lain, antara lain DeepSleepNet 41.950 *epoch*, MF1 76,9, F1-N1 46,6 (kutipan ulang dari Supratak dkk.).
- **Klaim yang dapat dipakai makalah:**
  - Model yang sama menghasilkan MF1 84,5 (ACC 93,7) dengan pembagian per *epoch* pada 8 rekaman, tetapi MF1 77,8 (ACC 82,8) dengan LOSO pada 20 subjek (Tabel 3 dan 4).
  - **Batasnya:** perbedaan itu mencampur tiga faktor sekaligus, yaitu skema pembagian, himpunan data (8 vs 20 rekaman), dan populasi (ada rekaman gangguan tidur). Jadi selisih 6,7 poin MF1 **tidak boleh** seluruhnya diatribusikan pada kebocoran data.
  - Klaim yang aman: angka dari pembagian per *epoch* tidak sebanding dengan angka per subjek, dan literatur kerap melaporkan keduanya berdampingan.
  - Bobot N1 = 4,0 adalah contoh pembobotan manual untuk kelas minoritas (hlm. 6–7).
- **Perbedaan dengan dokumen kelompok:**
  - Semua angka yang diklaim **cocok**: acak 70/30 MF1 84,5 (ACC 93,7) pada sleep-edf 8 rekaman; LOSO MF1 77,8 (ACC 82,8) pada sleep-edfx 20 subjek; bobot N1 = 4,0; F1-N1 47,1.
  - CAT 3.2 menulis data "**SC-8** dan SC-20". **"SC-8" keliru:** himpunan 8 rekaman itu adalah Sleep-EDF versi lama, yang menurut penulis memuat 4 subjek sehat dan 4 subjek gangguan tidur, bukan 8 rekaman SC. Ganti menjadi "Sleep-EDF lama (8 rekaman, campuran sehat dan gangguan tidur)".
  - "Acak 70/30" sebaiknya ditulis "per *epoch* 70/30".
  - Bobot kelas lengkap tidak sama di dua eksperimen (lihat di atas); hanya N1 = 4,0 yang sama.
  - Klaim UTS bahwa eksperimen ini "tidak terkontrol" benar.
- **BibTeX:**
  ```bibtex
  @article{zhu2020convolution, author={Zhu, Tianqi and Luo, Wei and Yu, Feng}, title={Convolution- and Attention-Based Neural Network for Automated Sleep Stage Classification}, journal={International Journal of Environmental Research and Public Health}, year={2020}, volume={17}, number={11}, pages={4152}, doi={10.3390/ijerph17114152}}
  ```
  Catatan: `pages` berisi nomor artikel.
