# zheng2022mmasleepnet

- **Rujukan (gaya IEEE):** Y. Zheng, Y. Luo, B. Zou, L. Zhang, dan L. Li, "MMASleepNet: A multimodal attention network based on electrophysiological signals for automatic sleep staging," *Front. Neurosci.*, vol. 16, Art. no. 973761, Agu. 2022, doi: 10.3389/fnins.2022.973761.
- **DOI:** 10.3389/fnins.2022.973761 | **Crossref:** cocok (judul sama; *Frontiers in Neuroscience*; vol. 16; nomor artikel 973761; terbit 16 Agustus 2022).
  - Crossref mencatat urutan nama terbalik: *given* "Zheng", *family* "Yubo"; begitu pula Luo/Yingying, Zou/Bing, Zhang/Lin, Li/Lei.
  - Format sitasi Frontiers di PDF ikut terbalik ("Yubo Z, Yingying L, …").
  - Nama keluarga yang benar adalah Zheng, Luo, Zou, Zhang, Li (urutan nama Tionghoa; surel penulis korespondensi leili@…). **BibTeX hasil impor otomatis perlu dibetulkan manual.**
- **Akses yang dibaca:** PDF lokal versi penerbit (akses terbuka), `D:\Downloads\fnins-16-973761.pdf`. Teks diekstrak; Tabel 1 dan 3 serta hlm. 4 dan 8 dibaca dari halaman yang dirender.
- **Status:** [B] dibaca dari sumber asli (Bag. 2.1, 2.2.1, 3.1, 3.2, 4, 5; Tabel 1–3; Gbr. 4).
- **Data dan protokol:**
  - Sleep-EDF-20 (20 subjek, 39 rekaman, 42.308 *epoch*) dan Sleep-EDF-78 (78 subjek, 153 rekaman SC, 195.479 *epoch*); juga ISRUC-Sleep-1 dan -3.
  - Pra-pemrosesan: N3+N4 digabung, MOVEMENT/UNKNOWN dibuang, *Wake* 30 menit sebelum dan sesudah tidur, semua sinyal 100 Hz (hlm. 4).
  - Validasi silang *k*-*fold* per subjek (Tabel 1, hlm. 3; Bag. 3.2, hlm. 6): *k* = 20 untuk SC-20 dan *k* = 10 untuk SC-78.
  - Bag. 3.2 menyebut kelompok yang ditahan sebagai "*validation data*", dan metrik dihitung dari gabungan *k* kelompok uji. Tidak ada himpunan validasi terpisah yang dijelaskan.
  - Semua model pembanding dilatih pada partisi data dan *random seed* yang sama.
- **Masukan:**
  - EEG Fpz-Cz **dan** Pz-Oz, EOG (ROC-LOC), EMG (CHIN1-CHIN2), sinyal 1D mentah (hlm. 4).
  - Fitur gabungan berbentuk 4 aliran: EEG1, EEG2, EOG, EMG (pers. 3, hlm. 5).
- **Arsitektur:**
  - Ekstraksi fitur multi-cabang: tiap modalitas punya dua aliran FCN, kernel kecil dan besar. Kernel pertama EEG 50/500; EOG dan EMG 25/250 (Tabel 2, hlm. 4).
  - Fusi: *modal-wise squeeze-and-excitation* + satu lapisan *Transformer encoder* 4 *head*.
  - Klasifikasi per *epoch*; teks tidak menyebut konteks antar-*epoch*.
  - Jumlah parameter 1,5 juta (Bag. 5, hlm. 8).
- **Ketimpangan kelas:** *cross-entropy* berbobot, pers. 13 (hlm. 6), dengan ω_c ∈ {1,0; 1,80; 1,0; 1,25; 1,20}. Urutan kelas tidak dinyatakan eksplisit; bila mengikuti urutan W, N1, N2, N3, REM, bobot N1 = 1,80.
- **Hasil (dengan lokasi):** Tabel 3 (hlm. 6). κ dan MGm dicetak dalam skala persen (mis. 82,63 = 0,8263).
  - MMASleepNet SC-20: ACC 87,30; MF1 82,65; κ 0,8263; F1 W 92,20, **N1 54,75**, N2 89,70, N3 90,20, REM 86,41.
  - MMASleepNet SC-78: ACC 82,67; MF1 77,60; κ 0,7612; F1 W 92,85, **N1 49,05**, N2 84,94, N3 81,26, REM 79,75.
  - SalientSleepNet (**diuji ulang** oleh Zheng dkk.):
    - SC-20: ACC 86,28; MF1 80,58; κ 0,8102; F1-N1 49,86.
    - SC-78: ACC 82,61; MF1 76,51; κ 0,7592; F1-N1 50,52.
  - AttnSleepNet (**diuji ulang** dengan kode terbitan):
    - SC-20: MF1 71,35; κ 0,7143; F1-N1 32,70.
    - SC-78: MF1 73,80; κ 0,7375; F1-N1 36,98.
    - Angka ini jauh di bawah laporan Eldele dkk. sendiri (78,1 dan 75,1).
  - Tabel 1 (hlm. 3), porsi kelas SC-78: W 33,74%, N1 11,01%, N2 35,37%, N3 6,67%, REM 13,22%; total 195.479. SC-20: 19,58 / 6,63 / 42,07 / 13,48 / 18,24%; total 42.308.
  - Ablasi modalitas (Gbr. 4B, hlm. 8; SC-20, akurasi saja): EEG < EEG+EOG < EEG+EOG+EMG. Nilai persis hanya terbaca dari grafik batang, jadi jangan dikutip sebagai angka.
- **Klaim yang dapat dipakai makalah:**
  - MMASleepNet memakai kombinasi masukan yang sama dengan proyek (dua EEG + EOG + EMG) pada SC-20/SC-78 dengan validasi per subjek. Ini pembanding paling langsung (hlm. 4; Tabel 1 dan 3).
  - Menambah EOG lalu EMG menaikkan akurasi pada ablasi SC-20 (Gbr. 4B; Bag. 4).
  - Uji ulang AttnSleep oleh Zheng dkk. (Tabel 3) memberi MF1 jauh di bawah laporan aslinya. Ini contoh bahwa angka antarstudi sensitif terhadap implementasi dan protokol.
- **Perbedaan dengan dokumen kelompok:**
  - Semua angka yang diklaim **cocok**:
    - SC-78 77,60 / 0,761 / 49,05;
    - SC-20 82,65 / 0,8263 / 54,75;
    - SalientSleepNet uji ulang SC-20 80,58 / 0,810 / 49,86 dan SC-78 76,51 / 0,759 / 50,52;
    - Tabel 1 porsi kelas dan total 195.479;
    - *fold* 20 dan 10; masukan EEG+EOG+EMG; CE berbobot.
  - CAT 3.3 (tabel SC-20) mengisi κ MMASleepNet dengan "–". Seharusnya **0,826** (Tabel 3, dicetak 82,63).
  - CAT menulis "EEG + EOG + EMG". Lebih tepat: **dua kanal EEG (Fpz-Cz dan Pz-Oz)** + EOG + EMG, sama dengan proyek. Ini memperkuat relevansi pembanding.
  - Bobot kelas CAT ("CE berbobot") benar; nilainya {1,0; 1,80; 1,0; 1,25; 1,20}.
- **BibTeX:**
  ```bibtex
  @article{zheng2022mmasleepnet, author={Zheng, Yubo and Luo, Yingying and Zou, Bing and Zhang, Lin and Li, Lei}, title={{MMASleepNet}: A multimodal attention network based on electrophysiological signals for automatic sleep staging}, journal={Frontiers in Neuroscience}, year={2022}, volume={16}, pages={973761}, doi={10.3389/fnins.2022.973761}}
  ```
  Catatan: `pages` berisi nomor artikel. Crossref dan Frontiers menyimpan nama dengan urutan terbalik; versi di atas sudah dibetulkan.
