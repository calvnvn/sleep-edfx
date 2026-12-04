# zhao2022deep

- **Rujukan (gaya IEEE):** D. Zhao, R. Jiang, M. Feng, J. Yang, Y. Wang, X. Hou, dan X. Wang, "A deep learning algorithm based on 1D CNN-LSTM for automatic sleep staging," *Technology and Health Care*, vol. 30, no. 2, hlm. 323–336, 2022, doi: 10.3233/THC-212847.
- **DOI:** 10.3233/THC-212847 | **Crossref:** cocok (judul sama; *Technology and Health Care* vol. 30, no. 2, hlm. 323–336; 11 Maret 2022; tujuh penulis sesuai urutan di atas; penerbit kini tercatat SAGE Publications).
- **Akses yang dibaca:** PMC, teks lengkap, https://pmc.ncbi.nlm.nih.gov/articles/PMC9028677/ (diakses 3 Desember 2026).
- **Status:** [B] dibaca dari sumber asli: abstrak; Bagian 2.1 (data), 2.2 (*denoising*), 2.3.3 (arsitektur), persamaan κ, Bagian 3–4; Tabel 1–5.
- **Data dan protokol:**
  - Sleep-EDF; hanya subjek sehat; EEG Fpz-Cz, Pz-Oz, dan EOG, 100 Hz; N3 dan N4 digabung menjadi N3 (Bagian 2.1).
  - Data latih: 17.277 *epoch* dari rekaman 9 orang (Tabel 1: W 9.313; N1 859; N2 4.297; N3 1.174; REM 1.634). Kalimat tentang cara menyusun data latih agar distribusinya lebih seragam ambigu; hasilnya tetap timpang (W 54%).
  - Data uji: 5 kelompok, masing-masing 2.722–2.830 *epoch* dan berupa satu rekaman utuh lebih dari 22 jam (Tabel 1; Bagian 2.1).
  - Tidak ada validasi silang. Makalah tidak menyatakan apakah subjek uji berbeda dari subjek latih dan tidak menjelaskan cara memilih rekaman uji. Tidak ada pernyataan bahwa *epoch* diacak sebelum dibagi.
- **Masukan:** Sinyal 1D mentah setelah *denoising* wavelet db4 dengan 5 level dekomposisi, ambang SURE dan *hard thresholding* (Bagian 2.2). Diuji per kanal (Fpz-Cz, Pz-Oz, EOG) dan per kombinasi (Fpz-Cz + EOG, Pz-Oz + EOG, Fpz-Cz + Pz-Oz, ketiganya).
- **Arsitektur:** 13 lapis: Dense (300) → 4 Conv1D (64, 128, 128, 256 filter) dengan 2 *max-pooling* → *dropout* 0,5 → 3 LSTM (300 unit) → *dropout* 0,4 → Dense *softmax* (Tabel 2). Total 2.450.418 parameter (teks; sama dengan jumlah kolom Tabel 2). Makalah tidak menyebut LSTM dua arah; bentuk keluaran (N, 45, 300) dan 721.200 parameter per lapis LSTM kedua dan ketiga cocok dengan LSTM satu arah 300 unit (dihitung ulang).
- **Ketimpangan kelas:** Tidak ada pembobotan kelas atau *loss* khusus. Penulis menyebut akurasi N1 dan REM rendah karena ketimpangan data, tetapi di Bagian 4 juga mengklaim model dapat mengatasi ketimpangan data tanpa bukti khusus.
- **Hasil (dengan lokasi):**
  - Fpz-Cz + EOG per kelompok uji (Tabel 4): 87,39; 89,31; 89,45; 94,15; 89,58; rerata tertulis 89,91. Rerata aritmetis kelima angka itu 89,98 (dihitung ulang; selisih kecil di sumber).
  - Fpz-Cz saja (Tabel 3): rerata 88,89; terbaik 93,47 (uji 4), dan angka 93,47 inilah yang ditulis di abstrak.
  - Rerata kombinasi lain (Tabel 4): Pz-Oz + EOG 88,60; Fpz-Cz + Pz-Oz 87,83; ketiga kanal 87,62.
  - κ: dilaporkan 0,94 (Bagian 3) dengan rumus (ACC − ACC0)/(1 − ACC0), ACC0 = 1/Nr dan Nr = jumlah data (persamaan κ). Nilai ini praktis sama dengan akurasi dan bukan κ Cohen. κ Cohen dari matriks konfusi uji 4 (Tabel 5) sekitar 0,86 (dihitung ulang).
  - MF1 dan F1 per kelas tidak dilaporkan. Dari Tabel 5 (uji 4, hanya 56 *epoch* N1): F1-N1 sekitar 65,0; F1-REM sekitar 62,8; rerata F1 lima kelas sekitar 80,5 (semua dihitung ulang).
- **Klaim yang dapat dipakai makalah:**
  - Contoh studi dengan subjek sedikit dan tanpa validasi silang: angka 94,15 hanyalah kelompok uji terbaik dari lima; reratanya 89,91 (Tabel 4).
  - Contoh pelaporan κ non-standar (persamaan κ di Bagian 2) yang membuat κ hampir sama dengan akurasi.
  - LSTM satu arah 3 lapis dengan sekitar 2,45 juta parameter (Tabel 2).
- **Perbedaan dengan dokumen kelompok:**
  - X3 "akurasi keseluruhan tinggi sebesar 94,15% pada Fpz-Cz + EOG": keliru; itu kelompok uji 4. Rerata 89,91 (sudah tercatat di matriks bagian G).
  - P3 (bagian kebocoran data) "Zhao et al. mengacak seluruh *epoch* dari semua pasien sebelum dibagi" dan "mengevaluasi pada level *epoch*": tidak didukung teks. Makalah memakai rekaman 9 orang untuk latih dan 5 rekaman utuh untuk uji tanpa menyebut pengacakan *epoch*. Yang dapat dikatakan: independensi subjek uji tidak dinyatakan dan tidak ada validasi silang.
  - P3 "Zhao et al. dan Duan et al. melaporkan akurasi > 90%": untuk Zhao dkk. hanya kelompok uji terbaik (94,15); reratanya 89,91.
  - CAT 14.4 "9 subjek latih, 5 rekaman uji; ±2,45 juta parameter; LSTM satu arah; MF1 tidak dilaporkan": cocok (arah LSTM tersirat dari Tabel 2, tidak dinyatakan di teks).
  - Abstrak sumber menulis kombinasi untuk 94,15 sebagai "Fpz-Cz and electroencephalogram"; Tabel 4 dan Kesimpulan menunjukkan Fpz-Cz + EOG. Salah tulis di sumber; jangan dikutip dari abstrak.
  - κ 0,94 jangan dikutip sebagai κ Cohen.
- **BibTeX:**
  ```bibtex
  @article{zhao2022deep, author={Zhao, Dechun and Jiang, Renpin and Feng, Mingyang and Yang, Jiaxin and Wang, Yi and Hou, Xiaorong and Wang, Xing}, title={A deep learning algorithm based on {1D} {CNN-LSTM} for automatic sleep staging}, journal={Technology and Health Care}, year={2022}, volume={30}, number={2}, pages={323--336}, doi={10.3233/THC-212847}}
  ```
