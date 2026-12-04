# Kerangka makalah (Revisi R1)

Diperbarui: 4 Desember 2026 (Revisi R1, struktur mengikuti arahan dosen di papan tulis). Kerangka Tahap 2 yang lama diarsipkan di `kerangka_tahap2_arsip.md`. Judul tetap: **Klasifikasi Tahap Tidur Otomatis dengan CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded**. Format tetap: IEEEtran `conference`, A4, 10 pt, dua kolom.

Setiap poin isi merujuk ke klaim di `peta_klaim.md` (K-xx; klaim baru K-66–K-80). Angka hanya diambil lewat ID `fakta_angka.md`. Target kata bersifat panduan (±15%).

## Arahan dosen dan pemetaannya

Papan tulis memuat struktur *Intro* (Latar Belakang, Rumusan Masalah, Tujuan), *Method* (penjabaran metode), *Result*, dan *Discussion* (kemungkinan penyebab). Alur Latar Belakang: kompilasi masalah → risiko → solusi → kompilasi solusi → perbandingan → metode kita → harapan kontribusi.

| Arahan | Bagian makalah | Perubahan dari draf |
|---|---|---|
| Intro: Latar Belakang | 1.1 Latar Belakang | Diberi subbab; alur tujuh langkah; Tinjauan Pustaka dilebur ke sini (kompilasi solusi dan perbandingan); paragraf risiko baru |
| Intro: Rumusan Masalah | 1.2 Rumusan Masalah | P1–P4 dipindah ke subbab sendiri |
| Intro: Tujuan | 1.3 Tujuan | Baru; empat tujuan yang mencerminkan P1–P4, ditutup peta makalah |
| Method | 2 Metode | Isi tetap; ditambah persamaan F1/MF1, κ, dan *focal loss* sebagai penjabaran |
| Result | 3 Hasil | Tetap |
| Discussion: kemungkinan penyebab | 4 Diskusi | Subbab baru "Kegagalan per Subjek dan Pengaruh Usia" |
| (tidak ada di papan) | 5 Kesimpulan | Dipertahankan: pendek, standar IEEE, menutup P1–P4 |
| (tidak ada di papan) | Ketersediaan Data dan Kode; Ucapan Terima Kasih | Dihapus. Dataset tetap disitasi di 2.1 |

## Ringkasan anggaran

| Bagian | Target kata | Gambar | Tabel |
|---|---|---|---|
| Abstrak (ID) + *Abstract* (EN) | 2 × 220 (tetap) | – | – |
| 1. Pendahuluan (1.1–1.3) | 1.200 (sebelumnya 680 + Tinjauan 570) | – | Tabel 1 (skala eksperimen) |
| 2. Metode | 2.300 | Gambar 1–3 | Tabel 2 |
| 3. Hasil | 1.670 (tetap) | Gambar 4–7 | Tabel 3–6 |
| 4. Diskusi | 1.750 (sebelumnya 1.450) | – | – |
| 5. Kesimpulan | 300 | – | – |
| **Total isi** | **≈ 7.700** (draf: 7.355) | **7** | **6** |

Tambahan bersih sekitar 350 kata, sekitar sepertiga kolom. Jumlah halaman diperkirakan tetap 12 (isi s.d. hlm. 11). Bila melampaui, yang dipadatkan lebih dulu adalah 1.1 (kompilasi solusi), bukan Diskusi.

---

## Abstrak / *Abstract*

Isi tetap. Hanya diperiksa ulang agar tidak menyebut "tinjauan pustaka" sebagai bagian.

## 1. Pendahuluan (≈ 1.200 kata)

### 1.1 Latar Belakang (≈ 950 kata, tujuh langkah alur papan)

1. **Kompilasi masalah** (≈ 130). *Sleep staging* per *epoch* 30 detik dari PSG; lima tahap AASM; penilaian tahap tidur adalah dasar penapisan dan diagnosis gangguan tidur seperti apnea tidur obstruktif dan narkolepsi (K-66, baru); penilaian manual padat karya dan mahal (K-01, K-67); kesepakatan antarpakar 82,6% (N1 63,0%), κ 0,76 (N1 0,24) (K-02).
2. **Risiko** (≈ 110, baru). Bila masalah dibiarkan: (a) penilaian manual tidak dapat diperluas untuk jutaan penderita gangguan tidur, sehingga diagnosis tertunda (K-67); (b) hasil penilaian bergantung pada penilai, dan ketidaksepakatan itu terbawa ke model mana pun yang belajar dari label pakar, sehingga menjadi plafon realistis (K-02, K-68).
3. **Solusi** (≈ 80). *Deep learning*: pengode per *epoch* (CNN) dan pengode urutan (RNN) yang dioptimalkan bersama; DeepSleepNet, SeqSleepNet (K-04).
4. **Kompilasi solusi** (≈ 300, ringkasan Tinjauan Pustaka lama, tanpa subbab, satu paragraf per kelompok):
   - EEG kanal tunggal dan *attention*: DeepSleepNet MF1 76,9 (SC-20); SleepTransformer 74,3 → 78,8 dengan pralatih; AttnSleep 75,1 (1 *epoch*) dan 78,1 (3 *epoch*) (K-12, K-13);
   - multimodal: SalientSleepNet, XSleepNet2 (+0,8 dari EOG), Duan dkk. (+4 poin akurasi), CMT, MMASleepNet (masukan paling mirip) (K-14);
   - ketimpangan kelas: *oversampling*, CE berbobot, *focal loss*; *recall* N1 28,9% pada Duan dkk. (K-15);
   - validasi: Saeb dkk.; EEGSNet 87,78 (per *epoch*, 8 subjek) vs 77,26 (SC-78 per subjek); pemilihan titik henti dengan data uji (K-16);
   - generalisasi dan obat: U-Sleep; transfer MASS → ST 73,0 vs 74,5/76,2; temazepam menaikkan *spindle* dan menurunkan gelombang lambat (K-17, K-18).
5. **Perbandingan** (≈ 220). Kalimat pembuka: bila solusi-solusi itu dibandingkan, tampak lima celah. Lima butir celah yang sudah ada (modalitas, kelas minoritas, arsitektur, validasi, generalisasi), **masing-masing ditambah satu anak kalimat risiko**: modalitas → REM sulit dibedakan tanpa EOG/EMG; kelas minoritas → N1 tetap tersulit; arsitektur → tidak diketahui komponen mana yang perlu dipertahankan; validasi → skor menggelembung membuat model tampak siap dipakai (K-08, K-70); generalisasi → akurasi turun pada data yang bergeser (K-09, K-69).
6. **Metode kita** (≈ 70). Tidak mengusulkan arsitektur baru; CNN multi-cabang (EEG, EOG, EMG) + Bi-LSTM dengan masukan sama seperti MMASleepNet; Sleep-EDF Expanded SC dan ST; SC-20 dan SC-78 (K-19).
7. **Harapan kontribusi** (≈ 150). Empat butir kontribusi yang sudah ada, masing-masing lahir dari metode (panah lengkung di papan). Rujukan ke Tabel 1 (skala eksperimen) tetap di puncak hlm. 2 (K-11, K-34).

### 1.2 Rumusan Masalah (≈ 80 kata)

Kalimat pengantar dan P1–P4, daftar bernomor seperti sekarang (K-10).

### 1.3 Tujuan (≈ 110 kata, baru)

Satu kalimat tujuan umum, lalu empat tujuan yang mencerminkan P1–P4 (K-71):
1. membandingkan CNN + Bi-LSTM dengan *baseline* GBDT per subjek pada SC-20 dan SC-78;
2. mengukur kontribusi konteks waktu, fungsi *loss*, bobot kelas, dan himpunan sinyal melalui ablasi terkontrol;
3. mengukur penggelembungan skor akibat pembagian data per *epoch* pada model dan data yang sama;
4. menguji model tanpa penyetelan pada Sleep Telemetry, termasuk malam di bawah temazepam.

Ditutup peta makalah: Bagian 2 Metode, 3 Hasil, 4 Diskusi, 5 Kesimpulan.

## 2. Metode (≈ 2.300 kata)

Subbab 2.1–2.8 sama dengan III-A s.d. III-H lama (Data; *Pre-processing*; *Baseline* GBDT; Arsitektur; Pelatihan; Protokol Evaluasi; Desain Ablasi dan Eksperimen Kebocoran; Uji Eksternal ST). Tambahan penjabaran (K-80):
- **2.5 Pelatihan:** persamaan CE dan *focal loss* berbobot, FL = −Σ w_c (1 − p_c)^γ y_c log p_c; CE adalah kasus γ = 0, w_c = 1.
- **2.6 Protokol Evaluasi:** persamaan F1_c = 2TP_c / (2TP_c + FP_c + FN_c), MF1 = rerata F1_c atas lima kelas, dan κ = (p_o − p_e) / (1 − p_e) (DEF-01, DEF-05).
- **2.1 Data:** kalimat lisensi dan sitasi dataset dipindah dari bagian Ketersediaan Data (kemp2013sleepedfx, pollard2026physionet).

## 3. Hasil (≈ 1.670 kata)

Tetap (3.1–3.6 = IV-A s.d. IV-F lama). Hanya rujukan silang disesuaikan.

## 4. Diskusi (≈ 1.750 kata)

1. **Jawaban atas Pertanyaan Penelitian** (tetap).
2. **Kegagalan per Subjek dan Pengaruh Usia** (≈ 300, baru):
   - fakta: tiga kegagalan muncul pada ketiga *seed*, dan tidak satu pun subjeknya bertanda EMG bermasalah (K-72);
   - pola 1, N3 hilang (subjek 36 dan 25): CNN mengenali 3,5% dan 1,1% N3, sedangkan GBDT 79,2% dan 87,5%, dan median subjek lain 77,2%; hampir semua N3 dibaca N2 (K-73). Kemungkinan penyebab (dugaan): CE tanpa bobot menggeser ambang menjauhi N3; N3 ditentukan amplitudo absolut gelombang lambat, sedangkan normalisasi per rekaman menghapus amplitudo absolut dan amplitudo itu melemah dengan usia serta berbeda antarjenis kelamin. GBDT dengan data olahan yang sama tetap mengenali N3, sehingga normalisasi saja tidak cukup menjelaskan (K-74);
   - pola 2, REM hilang (subjek 36): REM tidak pernah diprediksi; 43,6% dibaca N2. Kemungkinan: REM dengan sedikit gerak mata atau tonus otot sisa, atau masalah kanal yang tidak tertangkap pemeriksaan mutu yang hanya memeriksa EMG (K-75);
   - pola 3, Wake → REM (subjek 17, 31 tahun): hanya 36,8% Wake dikenali dan 36,9% dibaca REM, pada kedua malam; kegagalan sudah tampak pada model SC-20 (63,8), sehingga tidak disebabkan susunan data latih SC-78. Kemungkinan: Wake tenang dengan gerak mata dan tonus otot rendah menyerupai REM pada EOG dan EMG (K-76);
   - usia: MF1 kedua model turun sekitar 10 poin dari 25–39 ke ≥ 80 tahun, tetapi keunggulan CNN tidak berkorelasi dengan usia; komposisi bergeser (N3 13,5% → 2,8%, N1 6,6% → 12,6%, Wake 19,6% → 48,0%) (K-77). Kemungkinan: kelas tersulit membesar dan N3 menyusut sehingga F1 kelas kecil tidak stabil; gelombang lambat melemah dengan usia (K-78);
   - penutup: kegagalan terpusat pada kebingungan kelas tertentu, bukan penurunan menyeluruh. Langkah berikut: memeriksa sinyal mentah dan melatih ulang dengan bobot kelas (K-79).
3. **Peran Konteks Waktu** (tetap).
4. **Mengapa *Focal Loss* Tidak Membantu** (tetap).
5. **Kebocoran dan Cara Membaca Literatur** (tetap).
6. **Pergeseran REM ke N2 di Bawah Temazepam** (tetap).
7. **Generalisasi dan Plafon Antarpakar** (tetap).
8. **Keterbatasan dan Ancaman Validitas** (butir "Kegagalan per subjek" diubah: kini merujuk ke 4.2 dan menyatakan bahwa dugaan penyebab belum diuji).

## 5. Kesimpulan (≈ 300 kata)

Isi tetap. Pekerjaan lanjutan pertama dipertajam: menguji dugaan dari 4.2, yaitu bobot kelas untuk N3 dan pemeriksaan sinyal mentah subjek 17, 25, dan 36.

## Dihapus

- Ketersediaan Data dan Kode (sitasi dataset dipindah ke 2.1).
- Ucapan Terima Kasih (nama dosen tetap tercantum di kepala makalah).
- Konsekuensi: rencana pernyataan kontribusi penulis (CRediT, Tahap 7) dibatalkan atas keputusan pengguna. Kolaborasi tetap ditunjukkan lewat pembagian presenter.

---

## Daftar gambar final

Semua digambar ulang oleh `paper/tools/buat_gambar.py`: PDF vektor (makalah) dan PNG 300 dpi (slide); serif 8–9 pt; palet ramah buta warna; label Indonesia, koma desimal.

| No. | Isi | Lebar | Sumber data | Catatan |
|---|---|---|---|---|
| Gambar 1 | *Pipeline*: EDF → label → *trimming* → filter/EMG → normalisasi → QC → cache → *baseline*/CNN → evaluasi per subjek; cabang ST | 2 kolom | fakta P-xx, D-xx (tanpa data) | TikZ atau matplotlib; jumlah *epoch* di setiap langkah |
| Gambar 2 | Arsitektur: 3 cabang → fusi 224 → Bi-LSTM 2 lapis → 5 kelas per *epoch*; ukuran tensor dan parameter | 1 kolom | C-01–C-04 | Diagram |
| Gambar 3 | Distribusi kelas SC-78 sebelum dan sesudah *trimming* | 1 kolom | P-02, P-03 (`T/02_cache_manifest`, nb02) | Batang berdampingan |
| Gambar 4 | Matriks konfusi SC-78, dinormalkan per baris: GBDT dan CNN (rerata per *seed*) | 2 kolom (atau 1 kolom, dua panel) | `baseline_predictions.npz`, `cnn_sc78_runs/*.npz` | Angka persen di sel |
| Gambar 5 | MF1 per subjek SC-78: CNN vs GBDT (sebar terhadap diagonal) + selisih terurut; tiga kegagalan ditandai | 1 kolom | `T/05_cnn_sc78_per_subject.csv` | |
| Gambar 6 | *Forest plot* selisih per subjek dengan IK 95%: 9 lengan ablasi (SC-20) + 5 perbandingan ST; penanda bermakna setelah Holm | 1 kolom tinggi | `T/06_ablation_paired.csv`, `T/08_st_paired_tests.csv` | Dua blok berlabel |
| Gambar 7 | ST: matriks konfusi CNN plasebo, temazepam, selisih (atau batang sensitivitas per kelas); sorot REM → N2 | 2 kolom | `paper/_ekstrak/st_pred_per_seed.npz` | Rerata per *seed* |
| (Opsional) Gambar 8 | Hipnogram satu malam: pakar, model tanpa Bi-LSTM, model lengkap | 2 kolom | `ablation_sc20_runs/cnn_only_*`, `cnn_sc20_runs/ce_*` | Hanya bila ruang cukup; lebih cocok untuk slide |

## Daftar tabel final

Semua dibangkitkan `paper/tools/buat_tabel.py` dari CSV → `paper/latex/tabel/*.tex`.

| No. | Isi | Sumber |
|---|---|---|
| Tabel 1 | Skala eksperimen (di 1.1, setelah harapan kontribusi): himpunan data, subjek, rekaman, *epoch*, modalitas; model dilatih (656 DL + 131 GBDT), konfigurasi, *seed*, *fold*, jam GPU, perbandingan berpasangan, keluarga Holm | S-01–S-15 |
| Tabel 2 | Himpunan data: SC-78, SC-20, ST (rekaman, subjek, usia, durasi, *epoch* berlabel, porsi kelas, peran) | `T/01_dataset_overview`, `T/02_cache_manifest`, `T/07_st_manifest`, D-xx, P-xx |
| Tabel 3 | Hasil utama SC-20 dan SC-78: ACC, MF1, κ, F1 per kelas (GBDT vs CNN ± sd) + selisih per subjek [IK], lebih baik, *p* | `T/03_baseline_metrics`, `T/04_cnn_sc20_*`, `T/05_cnn_sc78_*` |
| Tabel 4 | Ablasi (MF1, Δ [IK], lebih baik, *p*, *p* Holm) + kontras 2×2 + kebocoran (per subjek vs acak per *epoch*, CNN dan GBDT) | `T/06_ablation_summary`, `T/06_ablation_paired`, `T/06_ablation_loss_contrasts`, `T/06_ablation_leakage`, `T/03_baseline_leakage` |
| Tabel 5 | ST: MF1/κ semua, plasebo, temazepam (3 model); F1 per kelas; lima perbandingan berpasangan; seusia | `T/08_st_metrics`, `T/08_st_paired_tests`, `T/08_st_age_groups` |
| Tabel 6 | Literatur SC-78 per subjek (13 baris, termasuk *baseline* dan proyek) | `literatur/matriks_literatur.md` bagian A (LIT-07–LIT-10f) |

Keputusan terbuka Tahap 2 (D-1–D-4) sudah diputuskan pada ⏸3; lihat arsip.
