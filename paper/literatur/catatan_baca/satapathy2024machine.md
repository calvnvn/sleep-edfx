# satapathy2024machine

- **Rujukan (gaya IEEE):** S. K. Satapathy, B. Brahma, B. Panda, P. Barsocchi, dan A. K. Bhoi, "Machine learning-empowered sleep staging classification using multi-modality signals," *BMC Medical Informatics and Decision Making*, vol. 24, no. 1, art. 119, 2024, doi: 10.1186/s12911-024-02522-2.
- **DOI:** 10.1186/s12911-024-02522-2 | **Crossref:** cocok (judul sama; *BMC Med. Inform. Decis. Mak.* vol. 24, no. 1, nomor artikel 119; terbit daring 6 Mei 2024; lima penulis sesuai urutan di atas; lisensi CC BY 4.0).
- **Akses yang dibaca:** teks lengkap akses terbuka PMC11071240, dibaca melalui layanan teks lengkap Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11071240/fullTextXML), diakses 3 Desember 2026. Halaman PMC dan Springer menolak akses otomatis.
- **Status:** [B] dibaca dari sumber asli: abstrak; Bagian "Data description", "Preprocessing", "Feature reduction", "Experimental set-up", "Testing schemes", "Performance evaluation ... multi-modal signal fusions", "Analysis of sleep staging classification performance using single-channel and multi-modal signals fusions", "Discussion", "Conclusion"; Tabel 3, 14, 20, 23, 29, 31, 32, 34, 35.
- **Data dan protokol:**
  - Empat himpunan data (Tabel 3): ISRUC-SG1 (18 subjek, 16.266 *epoch*); "S-EDF" = Sleep-EDF versi lama, 8 subjek (4 SC sehat dan 4 ST dengan kesulitan tidur ringan), 15.139 *epoch*, Wake 53%; PB-CAPSDB (6 subjek sehat, 6.047 *epoch*); "S-EDF-78" (Tabel 3: 25 subjek, M/F 14/09, tetapi 195.479 *epoch*; teks: 78 subjek dan 197 rekaman). Isi tabel dan teks untuk S-EDF-78 tidak konsisten.
  - Tabel 3 mencantumkan kanal C3-A2, ROC-A1, dan EMG dagu untuk keempat himpunan, termasuk Sleep-EDF, padahal teks menyebut Fpz-Cz untuk S-EDF. Kanal yang benar-benar dipakai tidak dapat dipastikan.
  - *Trimming* Wake tidak dijelaskan.
  - Dua skema uji (Bagian "Testing schemes"): *epoch-wise* (*subject-dependent*), 10-*fold* dengan seluruh sampel dicampur; *subject-wise* (*subject-independent*), dijelaskan sebagai 10-*fold cross-validation* yang diulang K kali untuk K subjek dengan setiap subjek bergiliran menjadi data uji. Deskripsi ini ambigu antara 10-*fold* dan LOSO; dengan 8 subjek pada S-EDF, 10 *fold* per subjek tidak mungkin dibentuk. Tabel 34–35 mencantumkan "10-Fold" untuk kedua skema.
  - Klasifikasi 2 sampai 5 kelas; angka di bawah untuk 5 kelas (AASM).
- **Masukan:** EEG, EOG, dan EMG. Sinyal difilter (EEG/EOG 0,3–30 Hz, EMG 10–75 Hz, ditambah *notch*), lalu diekstrak 63 fitur buatan tangan berbasis frekuensi, waktu, statistik, entropi, dan non-linear (abstrak; Bagian "Preprocessing" dan "Features extraction").
- **Arsitektur:** ReliefF memilih 12 fitur teratas, lalu AdaBoost dengan *Random Forest* sebagai *base classifier* (ADB + RF), diimplementasikan di MATLAB 2017b (abstrak; Bagian "Feature reduction" dan "Experimental set-up"). Tidak ada pemodelan urutan antar-*epoch*.
- **Ketimpangan kelas:** Tidak ada penanganan eksplisit. Ketimpangan hanya disebut sebagai kekurangan studi terdahulu.
- **Hasil (dengan lokasi):**
  - S-EDF (8 subjek), *subject-wise*: ACC 91,08; κ 0,87 (Tabel 32; Bagian "Discussion"). F1 per kelas (Tabel 29): W 95,23; N1 76,59; N2 87,84; N3 91,21; REM 80,84. Baris "Overall" F1 86,34 sama dengan rerata F1 per kelas, jadi setara MF1 (dicek dengan menghitung rerata lima nilai).
  - S-EDF, *epoch-wise*: ACC 94,18; κ 0,90 (Tabel 23). F1 per kelas (Tabel 20): N1 46,12; baris "Overall" F1 81,77.
  - S-EDF-78, *subject-wise*: ACC 94,79; κ 0,90 (Tabel 32). Tabel per kelasnya (Tabel 31) berjudul PB-CAPSDB, tetapi angkanya (Overall 94,79) cocok dengan S-EDF-78; tampaknya galat judul. F1-N1 56,57 (Tabel 31).
  - ISRUC-SG1 *subject-wise*: ACC 91,37, κ 0,89; PB-CAPSD *subject-wise*: ACC 91,55, κ 0,89 (Tabel 32).
  - Kejanggalan: F1-N1 S-EDF lebih tinggi pada skema per subjek (76,59) daripada per *epoch* (46,12), berlawanan dengan arah yang lazim. Bagian "Conclusion" menulis akurasi S-EDF 2–4 kelas (97,95; 95,91; 93,07) yang berbeda dari Tabel 32 (97,91; 96,19; 93,91).
  - Nilai "Overall accuracy" di Tabel 29 (96,40) adalah rerata akurasi satu-lawan-semua per kelas, bukan akurasi 5 kelas; jangan dikutip sebagai akurasi.
- **Klaim yang dapat dipakai makalah:**
  - Fusi EEG + EOG + EMG dilaporkan meningkatkan akurasi dibanding sinyal tunggal pada ketiga himpunan dan kedua skema uji (Bagian "Analysis of sleep staging classification performance using single-channel and multi-modal signals fusions", Gambar 6–11). Klaim ini hanya ditunjukkan lewat grafik, jadi pakai secara kualitatif.
  - Penulis sendiri menyatakan bahwa skema *subject-dependent* "may be overly optimistic and incomparable to the subject-wise analysis" (Bagian "Epoch-wise Test"). Pada S-EDF, akurasi turun dari 94,18 (Tabel 23) ke 91,08 (Tabel 32).
  - Contoh pendekatan fitur buatan tangan + ML klasik (63 fitur, ReliefF, ADB + RF).
  - Jangan dipakai sebagai pembanding angka SC-20/SC-78: himpunan datanya Sleep-EDF lama 8 subjek, protokol per subjeknya ambigu, dan banyak inkonsistensi internal.
- **Perbedaan dengan dokumen kelompok:**
  - X3 "Pada S-EDF *subject-wise* ≈ 91,08%": angkanya benar (Tabel 32), tetapi S-EDF di sini adalah Sleep-EDF versi lama 8 subjek (4 SC + 4 ST, 15.139 *epoch*), bukan SC-20/SC-78. Skema per subjeknya dideskripsikan ambigu (10-*fold* dengan 8 subjek).
  - P3 "63 fitur manual via ReliefF + Random Forest": klasifikatornya AdaBoost dengan RF sebagai *base classifier*; ReliefF memilih 12 fitur.
  - X3 "Membuktikan secara langsung manfaat kombinasi EEG-EOG-EMG": hanya didukung grafik (Gambar 6–11) tanpa tabel angka per konfigurasi; terlalu kuat bila ditulis "membuktikan".
  - CAT 14.4 "Sleep-EDF; per *epoch* dan per subjek; ≈ 91,08 (per subjek)": perlu diperjelas menjadi Sleep-EDF 8 subjek; κ 0,87 dan F1 rerata 86,34 belum dicatat kelompok.
  - Status [K] dapat dinaikkan ke [B], tetapi dengan catatan kualitas pelaporan rendah.
- **BibTeX:**
  ```bibtex
  @article{satapathy2024machine, author={Satapathy, Santosh Kumar and Brahma, Biswajit and Panda, Baidyanath and Barsocchi, Paolo and Bhoi, Akash Kumar}, title={Machine learning-empowered sleep staging classification using multi-modality signals}, journal={BMC Medical Informatics and Decision Making}, year={2024}, volume={24}, number={1}, pages={119}, doi={10.1186/s12911-024-02522-2}}
  ```
