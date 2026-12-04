# liu2022multiscale

- **Rujukan (gaya IEEE):** C. Liu, Y. Yin, Y. Sun, dan O. K. Ersoy, "Multi-scale ResNet and BiGRU automatic sleep staging based on attention mechanism," *PLOS ONE*, vol. 17, no. 6, art. e0269500, 2022, doi: 10.1371/journal.pone.0269500.
- **DOI:** 10.1371/journal.pone.0269500 | **Crossref:** cocok (judul sama; *PLOS ONE* vol. 17, no. 6, e0269500; terbit daring 16 Juni 2022; empat penulis sesuai urutan di atas; lisensi CC BY 4.0).
- **Akses yang dibaca:** teks lengkap akses terbuka PMC9202858, dibaca melalui layanan teks lengkap Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9202858/fullTextXML), diakses 3 Desember 2026.
- **Status:** [B] dibaca dari sumber asli: abstrak; Bagian 4.1, 4.2, dan 5; Tabel 1–4 dan 6.
- **Data dan protokol:**
  - Sleep-EDF, 20 subjek sehat, 100 Hz (Bagian 4.1). Tabel 1: W 7.927; S1 2.804; S2 17.799; S3 (S3 + S4) 5.703; REM 7.717. Jumlah S1 sampai REM sama persis dengan SC-20 (39 rekaman) di Li dkk. 2022, jadi kemungkinan SC-20 dengan Wake dipotong; aturan *trimming* tidak dijelaskan.
  - Juga UCD (20 rekaman) dan SHHS (C3/A2 dan C4/A1).
  - Kanal EEG untuk Sleep-EDF tidak disebut.
  - Validasi: 10-*fold cross-validation* disebut untuk Gambar 10 dan Tabel 6 (Bagian 4.2). Apakah *fold* dibagi per subjek tidak dinyatakan, dan tidak jelas apakah akurasi 84,24 di Tabel 2 berasal dari validasi silang yang sama.
  - Adam (laju belajar 0,005), *batch* 16, 200 *epoch* pelatihan.
- **Masukan:** EEG kanal tunggal (Tabel 3 menulis satu kanal keluaran), sinyal 1D.
- **Arsitektur:** MAResnet (blok residual multiskala dengan *attention* kanal CAU dan spasial SAU) + BiGRU. Jumlah parameter tidak dilaporkan.
- **Ketimpangan kelas:** *Label smoothing* (Bagian 4.1), yang ditujukan untuk label salah dan *overfitting*. Tidak ada pembobotan kelas.
- **Hasil (dengan lokasi):**
  - Sleep-EDF: akurasi (*total recognition rate*) 84,24; *recall* per kelas: W 88,24; S1 67,2; S2 83,53; S3 92,28; REM 88,95 (Tabel 2).
  - κ dilaporkan dengan tiga nilai: 0,78 (abstrak), 0,79 ± 0,03 (Tabel 6, validasi silang), dan 0,7855 (Bagian 5).
  - Peningkatan terhadap ResNet: abstrak menulis 0,24% (akurasi) dan 0,21 (κ); Bagian 5 menulis 22,04 poin dan 0,2135; Tabel 2 mendukung 22,04 (84,24 − 62,20). Angka abstrak tidak cocok.
  - UCD: 79,34 (Tabel 4); SHHS: 81,6 (Tabel 5).
  - MF1 dan F1 per kelas tidak dilaporkan; hanya *recall*.
  - Angka pembanding di Tabel 3 diambil dari literatur, tidak diuji ulang.
- **Klaim yang dapat dipakai makalah:**
  - Contoh pelaporan yang tidak konsisten (tiga nilai κ; angka peningkatan di abstrak berbeda dengan teks) dan protokol yang tidak jelas (10-*fold* tanpa pernyataan pemisahan subjek). Mendukung argumen bahwa angka literatur tidak selalu dapat dibandingkan.
  - Tidak layak sebagai pembanding MF1 atau F1-N1 karena keduanya tidak dilaporkan.
- **Perbedaan dengan dokumen kelompok:**
  - UTS dan CAT 14.4 (κ tidak konsisten 0,79 / 0,78 / 0,7855; 10-*fold*, pemisahan subjek tidak dinyatakan; MF1 tidak ada; kanal tidak disebut): semuanya cocok.
  - Belum dicatat kelompok: angka peningkatan di abstrak (0,24%) tidak cocok dengan teks (22,04 poin).
  - CAT 14.4 "SC-20": makalah hanya menyebut "Sleep-EDF, 20 subjek sehat"; distribusi kelas di Tabel 1 mendukung SC-20.
  - Status [U] dapat dinaikkan ke [B].
- **BibTeX:**
  ```bibtex
  @article{liu2022multiscale, author={Liu, Changyuan and Yin, Yunfu and Sun, Yuhan and Ersoy, Okan K.}, title={Multi-scale {ResNet} and {BiGRU} automatic sleep staging based on attention mechanism}, journal={PLOS ONE}, year={2022}, volume={17}, number={6}, pages={e0269500}, doi={10.1371/journal.pone.0269500}}
  ```
