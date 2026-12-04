# duan2021novel

- **Rujukan (gaya IEEE):** L. Duan, M. Li, C. Wang, Y. Qiao, Z. Wang, S. Sha, dan M. Li, "A novel sleep staging network based on data adaptation and multimodal fusion," *Frontiers in Human Neuroscience*, vol. 15, art. 727139, 2021, doi: 10.3389/fnhum.2021.727139.
- **DOI:** 10.3389/fnhum.2021.727139 | **Crossref:** cocok (judul sama; *Front. Hum. Neurosci.* vol. 15, nomor artikel 727139; terbit daring 8 Oktober 2021; tujuh penulis sesuai urutan di atas; lisensi CC BY 4.0).
- **Akses yang dibaca:** teks lengkap akses terbuka PMC8531206, dibaca melalui layanan teks lengkap Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8531206/fullTextXML), diakses 3 Desember 2026.
- **Status:** [B] dibaca dari sumber asli: Bagian "Heterogeneous Feature Learning Network", "Dataset and Assessment", "Experiment and Analysis" (ketiga subbagian eksperimen), "Discussion and Conclusion"; Tabel 1–4, 6, dan 7.
- **Data dan protokol:**
  - Sleep-EDF Expanded (Bagian "SLEEP-EDF"): teks menyatakan hanya data 20 subjek sehat yang dipakai; 49.853 sampel (Tabel 1: W 15.257; N1 4.339; N2 19.014; N3 4.009; REM 7.234). Aturan *trimming* tidak dijelaskan.
  - Data privat Xuanwu Hospital: 20 subjek, 22.014 sampel (Tabel 1).
  - Protokol (Bagian "Classification Experiments Based on Multimodal Data of Single-Channel"): 15 subjek Sleep-EDF; setiap subjek diuji sendiri dengan 14 subjek lain sebagai data latih (pola LOSO), tetapi hanya hasil uji 10 subjek yang dipilih acak untuk dievaluasi. Penulis menyebutnya *10-fold cross-validation* dengan aturan *leave-one-out*. Tidak ada himpunan validasi yang disebut.
  - Inkonsistensi jumlah subjek: 20 subjek (bagian data) vs 15 subjek (bagian eksperimen) vs "20 SC" (Tabel 7).
- **Masukan:** EEG Fpz-Cz (atau Fpz-Cz + Pz-Oz) dan EOG horizontal; representasi waktu-frekuensi dari *Hilbert–Huang transform* (HHT). Filter *band-pass* 0,5–32 Hz untuk EEG dan 0,5–10 Hz untuk EOG (Bagian "Data Preprocessing").
- **Arsitektur:** MSDFN: subjaringan EEG (ETN) dan EOG (OTN) berbasis 3D-CNN (lima lapis Conv3D) dan LSTM (200 unit), lalu fusi dengan *Deep Belief Network* (tiga lapis tersembunyi) (Tabel 2). Jumlah parameter total tidak dilaporkan.
- **Ketimpangan kelas:** *Focal loss* pada subjaringan ETN dan OTN, dengan bobot α (0,6; 0,9; 0,6; 0,9; 0,8) untuk Sleep-EDF dan γ = 2; jaringan fusi memakai *categorical cross-entropy* (Bagian "Heterogeneous Feature Learning Network" dan "Experiment and Analysis"). Urutan kelas untuk vektor α tidak dinyatakan.
- **Hasil (dengan lokasi):**
  - Sleep-EDF, Fpz-Cz + Pz-Oz + EOG: ACC 87,5; κ 0,83; F1 0,86 (Tabel 4). Bagian "Discussion and Conclusion" menulis F1 86,3%. Jenis F1 (makro atau berbobot) tidak dinyatakan.
  - Sleep-EDF, Fpz-Cz + EOG dengan HHT: ACC 85,9; κ 0,81; F1 0,86 (Tabel 3; Tabel 6 baris 5 kelas).
  - Data privat: ACC 83,8; κ 0,81; F1 0,83 (Tabel 4).
  - N1: akurasi per kelas (*recall*) 28,9% pada konfigurasi Fpz-Cz + EOG (teks yang membahas Gambar 5). F1-N1 tidak dilaporkan.
  - Fusi vs modalitas tunggal: rerata akurasi fusi 4,03 poin lebih tinggi daripada ETN (EEG) saja; OTN (EOG) saja 14,53 poin lebih rendah (teks yang membahas Gambar 4).
  - Angka pembanding di Tabel 7 diambil dari literatur, tidak diuji ulang.
- **Klaim yang dapat dipakai makalah:**
  - Fusi EEG + EOG lebih baik daripada EEG saja, sekitar 4 poin akurasi pada Sleep-EDF (teks dan Gambar 4).
  - *Focal loss* sudah dipakai pada Sleep-EDF (di tingkat subjaringan), tetapi N1 tetap sulit: *recall* N1 hanya 28,9% (teks dan Gambar 5).
  - Angka 87,5 / κ 0,83 boleh dikutip dengan catatan protokol: 15 subjek, evaluasi pada 10 subjek uji yang dipilih acak, memakai dua kanal EEG + EOG.
- **Perbedaan dengan dokumen kelompok:**
  - X3 "*accuracy* 87,5%, κ 0,83, F1 sekitar 86,3%": cocok; perlu dicatat bahwa 87,5 berasal dari konfigurasi dua kanal EEG + EOG, sedangkan Fpz-Cz + EOG menghasilkan 85,9.
  - CAT 14.4 "SC-20; per subjek (kurang jelas)": lebih tepat ditulis "LOSO pada 15 subjek SC, evaluasi pada 10 subjek uji acak; teks juga menyebut 20 subjek".
  - P3 "Zhao et al. (2022) dan Duan et al. (2021) melaporkan akurasi keseluruhan tinggi (> 90%)": keliru untuk Duan dkk.; akurasi tertingginya 87,5.
  - P3 "parameter sangat bengkak": jumlah parameter Duan dkk. tidak dilaporkan, jadi tidak dapat diverifikasi.
  - UTS V6 "*focal loss* pada Sleep-EDF; kaitan dengan N1 tidak eksplisit": sesuai; *focal loss* ditujukan untuk ketimpangan kelas secara umum.
  - X3 "hasil N1 dan REM masih lebih lemah": sesuai Bagian "Discussion and Conclusion".
- **BibTeX:**
  ```bibtex
  @article{duan2021novel, author={Duan, Lijuan and Li, Mengying and Wang, Changming and Qiao, Yuanhua and Wang, Zeyu and Sha, Sha and Li, Mingai}, title={A Novel Sleep Staging Network Based on Data Adaptation and Multimodal Fusion}, journal={Frontiers in Human Neuroscience}, year={2021}, volume={15}, pages={727139}, doi={10.3389/fnhum.2021.727139}}
  ```
