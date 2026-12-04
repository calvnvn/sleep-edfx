# li2022deep

- **Rujukan (gaya IEEE):** C. Li, Y. Qi, X. Ding, J. Zhao, T. Sang, dan M. Lee, "A deep learning method approach for sleep stage classification with EEG spectrogram," *International Journal of Environmental Research and Public Health*, vol. 19, no. 10, art. 6322, 2022, doi: 10.3390/ijerph19106322.
- **DOI:** 10.3390/ijerph19106322 | **Crossref:** cocok (judul sama; *Int. J. Environ. Res. Public Health* vol. 19, no. 10, nomor halaman/artikel 6322; terbit daring 23 Mei 2022; enam penulis sesuai urutan di atas; lisensi CC BY 4.0).
- **Akses yang dibaca:** PMC, teks lengkap akses terbuka, https://pmc.ncbi.nlm.nih.gov/articles/PMC9141573/ (diakses 3 Desember 2026). Situs MDPI tidak merespons saat diperiksa.
- **Status:** [B] dibaca dari sumber asli: abstrak, Bagian 2.1, 2.3, 2.4, 2.5, dan 4.1; Tabel 1, 4, 8, dan 9 (baris EEGSNet). Angka EDFX-8 dan SHHS dicocokkan dengan abstrak; baris EEGSNet di Tabel 7 dan 10 tidak dibaca kata per kata.
- **Data dan protokol:**
  - Empat himpunan data (Bagian 2.1, Tabel 1): Sleep-EDFX-8 (8 subjek, 8 rekaman, 15.170 *epoch*); Sleep-EDFX-20 (20 subjek, 39 rekaman, 42.308 *epoch*); Sleep-EDFX-78 (78 subjek sehat, 153 rekaman, 195.479 *epoch*); SHHS (329 rekaman terpilih dari 6.441, 324.854 *epoch*).
  - *Trimming* Wake tidak dijelaskan. Jumlah W di Tabel 1 (misalnya 8.285 pada EDFX-20) menunjukkan ada pemotongan, tetapi aturannya tidak dinyatakan.
  - Validasi (Bagian 2.5): 20 *fold* untuk semua himpunan. EDFX-8: 20 *fold* atas seluruh *epoch* (per *epoch*, bukan per subjek). EDFX-20: *leave-one-subject-out* (LOSO, 20 *fold*). EDFX-78 dan SHHS: subjek dibagi ke 20 kelompok, satu kelompok uji dan 19 kelompok latih (per subjek).
  - Catatan metodologis (Bagian 2.5): himpunan uji dievaluasi setiap 3 sesi pelatihan dan hasil terbaik yang dicatat. Pemilihan titik henti memakai data uji, sehingga angka yang dilaporkan berpotensi optimistis.
- **Masukan:** EEG kanal tunggal: Fpz-Cz (Sleep-EDFX) dan C4-A1 (SHHS). Sinyal di-*resample* ke 64 Hz, dibuat spektrogram dengan fungsi `plt.specgram`, lalu dipotong menjadi citra 76 × 60 × 3 (Bagian 2.3, Algoritme 1). Panjang jendela, *overlap*, dan ukuran FFT tidak dilaporkan.
- **Arsitektur:** EEGSNet. Lima blok konvolusi 2D dengan sambungan residual dan aktivasi GELU, lalu *global average pooling* menjadi vektor 64 dimensi; dua lapis Bi-LSTM (panjang urutan 10, *hidden* 128); *auxiliary classifier* dengan bobot *loss* 0,5 yang hanya dipakai saat pelatihan (Bagian 2.4). Jumlah parameter 0,6 M (Tabel 8, kolom Param).
- **Ketimpangan kelas:** Tidak ada penanganan khusus (tanpa pembobotan kelas, *resampling*, atau *focal loss*); *loss* yang dipakai *cross-entropy*. Penulis mengaitkan kenaikan F1-N1 dengan Bi-LSTM yang mempelajari transisi antar-*epoch* (Bagian 4.1).
- **Hasil (dengan lokasi):** urutan ACC / MF1 / κ / F1-N1.
  - EDFX-8 (per *epoch*): 94,17 / 87,78 / 0,91 / 70,16 (abstrak; Tabel 7).
  - EDFX-20 (LOSO): 86,82 / 81,57 / 0,82 / 52,41 (abstrak; Tabel 8). F1 kelas lain di Tabel 8: W 90,76; N2 88,78; N3 87,0; REM 87,89.
  - EDFX-78 (20 kelompok per subjek): 83,02 / 77,26 / 0,77 / 50,03 (abstrak; Tabel 9). F1 kelas lain di Tabel 9: W 93,19; N2 84,19; N3 74,41; REM 83,48.
  - SHHS (20 kelompok per subjek): 85,12 / 78,54 / 0,79 / 47,26 (abstrak; Tabel 10).
  - Inkonsistensi internal: F1-W EDFX-20 tertulis 91,76 di Tabel 4 (sesuai presisi 89,8 dan *recall* 93,8) tetapi 90,76 di Tabel 8.
  - Angka model pembanding di Tabel 7–10 diambil dari literatur; makalah tidak menyatakan bahwa model itu diuji ulang dengan protokol yang sama.
- **Klaim yang dapat dipakai makalah:**
  - Model spektrogram 2D-CNN + Bi-LSTM yang ringan (0,6 M parameter) mencapai MF1 77,26 dan κ 0,77 pada SC-78 dengan pembagian per subjek (Tabel 9). Dapat dipakai sebagai pembanding SC-78 dengan catatan pemilihan hasil memakai himpunan uji (Bagian 2.5).
  - F1-N1 tetap jauh di bawah MF1 dan menurun saat data membesar: 52,41 (EDFX-20), 50,03 (EDFX-78), 47,26 (SHHS) (abstrak; Tabel 8–10).
  - Angka tertinggi (ACC 94,17) berasal dari EDFX-8 yang divalidasi per *epoch* (Bagian 2.5; Tabel 7). Ini contoh angka yang tidak sebanding dengan hasil per subjek, walaupun himpunan datanya juga berbeda sehingga bukan perbandingan terkontrol.
  - Kutipan langsung (Bagian 2.5): "tested every 3 times using the test set".
- **Perbedaan dengan dokumen kelompok:**
  - P3 (bagian kebocoran data): "Li et al. (2022) mengevaluasi model pada level *epoch*" hanya benar untuk EDFX-8. EDFX-20 memakai LOSO, sedangkan EDFX-78 dan SHHS memakai 20 kelompok per subjek; angka F1-N1 yang dikutip kelompok (52,41 dan 50,03) berasal dari protokol per subjek.
  - X3 "Potensi *data leakage* di EDFX-8 (*epoch-wise*)": benar (Bagian 2.5).
  - X3 "STFT *Spectrogram* (76 × 60 × 3)": ukuran benar; parameter STFT tidak dilaporkan karena spektrogram dibuat dengan `plt.specgram` lalu dipotong.
  - X3 "Bi-LSTM 2 lapis (panjang urutan 10, *hidden* 128)", "bobot *loss* 0,5", "GELU dan sambungan residual", "±0,6 juta parameter": semuanya cocok.
  - CAT 14.4 "Sebagian per *epoch* (EDF-8)": tepat. Status [K] dapat dinaikkan ke [B].
  - Belum dicatat kelompok: pemilihan hasil terbaik dengan himpunan uji (Bagian 2.5) dan inkonsistensi F1-W antara Tabel 4 dan Tabel 8.
  - P3 "*overhead* memori GPU" untuk pendekatan spektrogram adalah tafsiran kelompok, bukan klaim makalah.
- **BibTeX:**
  ```bibtex
  @article{li2022deep, author={Li, Chengfan and Qi, Yueyu and Ding, Xuehai and Zhao, Junjuan and Sang, Tian and Lee, Matthew}, title={A Deep Learning Method Approach for Sleep Stage Classification with {EEG} Spectrogram}, journal={International Journal of Environmental Research and Public Health}, year={2022}, volume={19}, number={10}, pages={6322}, doi={10.3390/ijerph19106322}}
  ```
