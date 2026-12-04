# jia2021salientsleepnet

- **Rujukan (gaya IEEE):** Z. Jia, Y. Lin, J. Wang, X. Wang, P. Xie, dan Y. Zhang, "SalientSleepNet: Multimodal salient wave detection network for sleep staging," dalam *Proc. 30th Int. Joint Conf. Artif. Intell. (IJCAI-21)*, Agu. 2021, hlm. 2614–2620, doi: 10.24963/ijcai.2021/360.
- **DOI:** 10.24963/ijcai.2021/360 | **Crossref:** cocok (judul sama; *Proceedings of the Thirtieth International Joint Conference on Artificial Intelligence*; hlm. 2614–2620; Agustus 2021; penulis Ziyu Jia, Youfang Lin, Jing Wang, Xuehui Wang, Peiyi Xie, Yingbin Zhang; penerbit IJCAI Organization). Klaim DOI di draf Overleaf benar.
- **Akses yang dibaca:**
  - PDF prosiding akses terbuka di situs penerbit: https://www.ijcai.org/proceedings/2021/0360.pdf.
  - Teks diekstrak; Tabel 1 dibaca dari halaman yang dirender.
  - Nomor halaman = halaman prosiding.
- **Status:** [B] dibaca dari sumber asli (Bag. 5.1, 5.3, 5.4, 5.5; Tabel 1).
- **Data dan protokol:**
  - "Sleep-EDF-39": 20 subjek SC, 42.308 *epoch*. "Sleep-EDF-153": 78 subjek SC, 195.479 *epoch* (Bag. 5.1, hlm. 2618).
  - N3+N4 digabung. Penulis menyebut *epoch* sebelum dan sesudah *in-bed* dibuang mengikuti Imtiaz & Rodriguez-Villegas (2014); jumlah *epoch*-nya sama dengan protokol *trimming* ±30 menit AttnSleep.
  - Validasi silang 20-*fold* untuk menilai kinerja lintas subjek (Bag. 5.3, hlm. 2618). Teks tidak membedakan *k* per himpunan data.
- **Masukan:**
  - EEG Fpz-Cz + EOG ROC-LOC, 100 Hz, sinyal 1D mentah (Bag. 5.1). **Tanpa EMG.**
  - Urutan *L* = 20 *epoch* (Bag. 5.3).
- **Arsitektur:**
  - Jaringan konvolusional penuh dua aliran berbasis U²-Net, satu aliran untuk EEG dan satu untuk EOG.
  - Modul ekstraksi multi-skala dan modul *multimodal attention*.
  - Klasifikasi per segmen.
  - Jumlah parameter 948.795, sekitar 0,9 juta. Tanpa lapisan *bottleneck*: 1.128.865 (Bag. 5.5; Tabel 1).
- **Ketimpangan kelas:** tidak dijelaskan di makalah; fungsi *loss* tidak dirinci di teks.
- **Hasil (dengan lokasi):** Tabel 1 (hlm. 2619), dilaporkan penulis sendiri. "F1-score" pada "*Overall results*" adalah MF1; **κ tidak dilaporkan**.
  - Sleep-EDF-39 (SC-20): MF1 83,0; ACC 87,5; F1 W 92,3, **N1 56,2**, N2 89,9, N3 87,2, REM 89,2.
  - Sleep-EDF-153 (SC-78): MF1 79,5; ACC 84,1; F1 W 93,3, **N1 54,2**, N2 85,8, N3 78,3, REM 85,8.
  - Tabel 1 juga mengutip model lain beserta jumlah parameternya: DeepSleepNet 21M, SleepEEGNet 2,1M, SleepUtime 1,1M, TinySleepNet 1,3M.
    - Baris TinySleepNet (SC-20 80,5 / 85,4 / N1 51,4; SC-78 78,1 / 83,1 / N1 51,0) sama dengan tabel di README penulis TinySleepNet.
    - Ini angka **kutipan ulang**, bukan uji ulang.
- **Klaim yang dapat dipakai makalah:**
  - SalientSleepNet adalah contoh model multimodal (EEG + EOG) yang ringan, 0,9 juta parameter, paling sedikit di antara model *deep learning* di Tabel 1 (hlm. 2619; Bag. 5.5).
  - Penulis berargumen bahwa EEG pada N1 dan REM mirip, sedangkan EOG keduanya berbeda; karena itu EOG lebih berperan untuk membedakan N1 dan REM (Bag. 1, butir 3, hlm. 2615). Visualisasi Gbr. 6 (hlm. 2619) menunjukkan gerak mata lambat (N1) dan cepat (REM) yang terdeteksi pada EOG.
  - Untuk pembanding SC-78 per subjek, angka laporan sendiri (MF1 79,5; F1-N1 54,2; 20-*fold*) **lebih tinggi** daripada angka uji ulang MMASleepNet (76,51; 50,52; 10-*fold*). Keduanya harus diberi label sumbernya.
- **Perbedaan dengan dokumen kelompok:**
  - CAT 3.2 dan 3.3 hanya memakai angka uji ulang MMASleepNet (SC-20 80,58 / 0,810 / 49,86; SC-78 76,51 / 0,759 / 50,5). Angka itu **cocok** dengan Tabel 3 MMASleepNet. Tetapi hasil laporan penulis sendiri (SC-20 83,0 / N1 56,2; SC-78 79,5 / N1 54,2; 20-*fold*; tanpa κ) **tidak disebut**, padahal melampaui MF1 dan F1-N1 model proyek pada SC-78.
  - CAT 3.2 mengosongkan kolom validasi ("–"). Seharusnya 20-*fold* (Bag. 5.3).
  - CAT 3.3 menulis masukan "Multimodal". Rinciannya EEG Fpz-Cz + EOG, **tanpa EMG**.
  - P3 (Gap 3) menyebut SalientSleepNet "memiliki parameter sangat bengkak". **Keliru**: makalah melaporkan 0,9 juta parameter, terkecil di antara model *deep learning* di Tabel 1. X3 (tabel *research gap*) justru benar menulis "jumlah parameter yang relatif sedikit".
  - Metadata rujukan di draf Overleaf (penulis, judul, hlm. 2614–2620, DOI) cocok dengan Crossref.
- **BibTeX:**
  ```bibtex
  @inproceedings{jia2021salientsleepnet, author={Jia, Ziyu and Lin, Youfang and Wang, Jing and Wang, Xuehui and Xie, Peiyi and Zhang, Yingbin}, title={{SalientSleepNet}: Multimodal Salient Wave Detection Network for Sleep Staging}, booktitle={Proceedings of the Thirtieth International Joint Conference on Artificial Intelligence ({IJCAI-21})}, year={2021}, pages={2614--2620}, doi={10.24963/ijcai.2021/360}}
  ```
