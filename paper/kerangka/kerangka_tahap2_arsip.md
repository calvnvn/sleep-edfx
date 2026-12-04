# Kerangka makalah

Diperbarui: 3 Desember 2026 (Tahap 2). Judul: **Klasifikasi Tahap Tidur Otomatis dengan CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded**. Format: IEEEtran `conference`, A4, 10 pt, dua kolom.

Setiap poin isi merujuk ke klaim di `peta_klaim.md` (K-xx). Angka hanya diambil lewat ID `fakta_angka.md`. Target kata bersifat panduan (±15%).

## Ringkasan anggaran

| Bagian | Target kata | Gambar | Tabel |
|---|---|---|---|
| Abstrak (ID) + *Abstract* (EN) | 2 × 220 | – | – |
| I. Pendahuluan | 800 | – | Tabel 1 (skala eksperimen) |
| II. Tinjauan Pustaka | 750 | – | – |
| III. Metode | 2.000 | Gambar 1 (*pipeline*), Gambar 2 (arsitektur), Gambar 3 (distribusi kelas) | Tabel 2 (himpunan data) |
| IV. Hasil | 1.650 | Gambar 4 (konfusi SC-78), Gambar 5 (per subjek SC-78), Gambar 6 (*forest plot*), Gambar 7 (ST) | Tabel 3 (hasil utama), Tabel 4 (ablasi dan kebocoran), Tabel 5 (ST), Tabel 6 (literatur SC-78) |
| V. Diskusi | 1.050 | – | – |
| VI. Kesimpulan | 300 | – | – |
| Pernyataan + Ucapan Terima Kasih | 180 | – | – |
| **Total isi** | **≈ 6.700** | **7** | **6** |

Perkiraan panjang: 9–10 halaman isi + 1,5 halaman pustaka (45 rujukan). Tabel hiperparameter tidak dibuat; hiperparameter ditulis di teks III-E (hemat ruang). Bila melebihi 10 halaman, Gambar 3 digabung ke Gambar 1 sebagai panel.

---

## Abstrak / *Abstract* (2 × 200–250 kata)

Satu paragraf, urutan: masalah → data → metode → hasil utama → temuan kunci → kesimpulan. Kata kunci (4–6): *sleep staging*, *deep learning*, CNN, Bi-LSTM, Sleep-EDF, kebocoran data (*data leakage*).

- Masalah: penilaian manual padat karya; kesepakatan pakar terbatas (K-01, K-02).
- Data: Sleep-EDF Expanded, 78 subjek SC (195.469 *epoch*) dan 22 subjek ST (42.405 *epoch*) sebagai uji eksternal (K-20).
- Metode: CNN multi-cabang (EEG ×2, EOG, EMG) + Bi-LSTM; *baseline* GBDT; validasi silang per subjek; uji berpasangan per subjek (K-27, K-29).
- Hasil: MF1 78,0 ± 0,6, κ 0,774 vs 76,5 / 0,739; lebih baik pada 48 dari 78 subjek (Wilcoxon *p* = 0,005) (K-35, K-36).
- Temuan: hanya konteks waktu yang terbukti (−2,34 tanpa Bi-LSTM); *focal loss* tidak lebih baik; pembagian per *epoch* menambah +10,2 poin semu; ST *zero-shot* MF1 79,0, setara SC pada usia sama; temazepam menggeser kesalahan REM → N2 (K-42, K-45, K-47, K-48, K-52).
- Kesimpulan: setara dengan model terbitan; kontribusi utama adalah evaluasi terkontrol dan uji eksternal (K-54, K-55).
- Ditulis terakhir (urutan penulisan runbook).

## I. Pendahuluan (700–900 kata)

1. **Masalah** (≈ 150 kata). *Sleep staging* per *epoch* 30 detik dari PSG; lima tahap AASM; penilaian manual padat karya dan memakan waktu; kesepakatan antarpakar 82,6%, N1 63,0%; κ antarpakar 0,76. K-01, K-02, K-03.
2. **Kemajuan DL** (≈ 100 kata). Kerangka CNN per *epoch* + RNN atas urutan; contoh DeepSleepNet, SeqSleepNet, AttnSleep. K-04.
3. **Empat celah + celah generalisasi** (≈ 250 kata), masing-masing satu-dua kalimat dengan bukti:
   - modalitas: mayoritas EEG kanal tunggal; multimodal penuh jarang (K-05);
   - ketimpangan dan N1: F1-N1 jauh di bawah MF1; penanganan beragam, termasuk *focal loss* (K-06);
   - arsitektur dan konteks: arsitektur makin kompleks, komponen jarang diisolasi (K-07);
   - validasi dan kebocoran: pembagian per *epoch* menggelembungkan skor; angka antarstudi sulit dibandingkan (K-08);
   - generalisasi: uji di luar data latih jarang, terutama pada rekaman di bawah obat tidur (K-09).
4. **Pertanyaan penelitian P1–P4** (≈ 80 kata; daftar bernomor). K-10.
5. **Kontribusi** (≈ 150 kata; daftar berbutir 4 butir) dan rujukan ke **Tabel 1 (skala eksperimen)** agar kompleksitas terlihat di halaman 1–2. K-11, K-34.
6. **Peta makalah** (≈ 40 kata).

## II. Tinjauan Pustaka (700–900 kata)

1. **Model EEG kanal tunggal** (≈ 150): DeepSleepNet (cabang dua skala), TinySleepNet, SeqSleepNet (*sequence-to-sequence*), SleepTransformer. K-12.
2. ***Attention* dan Transformer** (≈ 120): AttnSleep, SalientSleepNet, CMT; Transformer tidak otomatis unggul tanpa pralatih. K-13.
3. **Multimodal** (≈ 150): MMASleepNet (masukan sama dengan proyek), SalientSleepNet dan XSleepNet (EEG + EOG), Duan dkk. (fusi +4,03), STQS (EEG + EOG + EMG di luar Sleep-EDF), Satapathy dkk. (fitur buatan tangan). K-14.
4. **Ketimpangan kelas** (≈ 100): *oversampling*, CE berbobot, *focal loss*; N1 tetap tersulit (*recall* N1 28,9% pada Duan dkk.). K-15.
5. **Validasi dan kebocoran** (≈ 120): Saeb dkk., Kapoor & Narayanan; contoh dalam literatur *sleep staging* (pemilihan titik henti dengan data uji, tanpa validasi silang, laporan sendiri vs uji ulang). K-16.
6. **Generalisasi dan obat** (≈ 100): U-Sleep, transfer MASS → ST, *data mismatch*; efek temazepam pada *spindle* dan gelombang lambat. K-17, K-18.
7. **Posisi penelitian ini** (≈ 60): bukan arsitektur baru, melainkan isolasi komponen, pengukuran kebocoran pada model yang sama, dan uji eksternal *zero-shot* dengan kontrol. K-19.

Tabel literatur ditempatkan di Hasil (Tabel 6), bukan di sini, agar angka literatur berdampingan dengan angka proyek.

## III. Metode (1.800–2.200 kata)

- **A. Data** (≈ 250). SC-78, SC-20 (bagian SC-78), ST (plasebo/temazepam, *crossover*); sinyal dan laju sampel; lisensi. **Tabel 2.** K-20.
- **B. *Pre-processing*** (≈ 400). Pemetaan R&K → AASM; label −1 tetap sebagai konteks; *trimming* ±30 menit dan kesetaraan jumlah *epoch* dengan literatur; filter 0,3–35 Hz; normalisasi *robust* per rekaman; EMG *robust* + `arcsinh`; QC tanpa membuang rekaman; pengolahan ST identik + tiruan *envelope* EMG + aturan EEG datar. **Gambar 1** (*pipeline*), **Gambar 3** (distribusi kelas). K-21–K-25.
- **C. *Baseline* GBDT** (≈ 200). 33 fitur (Welch, Hjorth), konteks ±2, GBDT scikit-learn, bobot kelas seimbang, *early stopping* pada subjek validasi. K-26.
- **D. Arsitektur** (≈ 300). Cabang dua skala EEG/EOG (kernel 50/400), cabang EMG, fusi 224 dimensi, Bi-LSTM dua lapis, keluaran *many-to-many*, jendela 20 *epoch*; 1.089.477 parameter. **Gambar 2.** K-27.
- **E. Pelatihan** (≈ 200). CE tanpa bobot; AdamW, *cosine*, *clipping*; *early stopping* pada MF1 validasi; 3 *seed*; definisi "putaran latih"; inferensi jendela tumpang tindih. K-28.
- **F. Protokol evaluasi** (≈ 300). *Fold* SC-20 dan SC-78 identik dengan *baseline*; validasi bersarang; konfigurasi dibekukan sebelum SC-78; MF1 gabungan vs MF1 per subjek; κ; IK *bootstrap*, Wilcoxon, Holm. K-29, K-30.
- **G. Ablasi dan kebocoran** (≈ 200). Satu faktor per lengan; 2×2 *loss*; tangga modalitas; panjang jendela; pembagian acak per *epoch*. K-31, K-32.
- **H. Uji eksternal ST** (≈ 150). Model akhir dilatih ulang (70 + 8 subjek SC); *zero-shot*; pembanding EEG saja dan GBDT; pembanding seusia; lima perbandingan dengan Holm. K-33.

## IV. Hasil (1.500–1.800 kata)

- **A. Hasil utama SC-20 dan SC-78** (≈ 350). Tabel 3; MF1 gabungan dan selisih per subjek; tiga kegagalan besar; perbedaan dua uji (Wilcoxon vs IK). **Gambar 5.** K-35–K-38, K-41.
- **B. Kinerja per kelas dan konfusi** (≈ 250). F1 per kelas; sensitivitas vs *precision* N1/N3 dan peran bobot kelas *baseline*; usia. **Gambar 4.** K-39, K-40.
- **C. Ablasi** (≈ 350). Konteks waktu; panjang jendela; transisi per jam; 2×2 *loss*; tangga modalitas. **Tabel 4, Gambar 6.** K-42–K-46.
- **D. Kebocoran** (≈ 150). Tabel 4 (bagian bawah). K-47.
- **E. Uji eksternal ST** (≈ 350). Keseluruhan, seusia, semua sinyal vs EEG saja, CNN vs GBDT, plasebo vs temazepam, pergeseran kesalahan, komposisi tahap. **Tabel 5, Gambar 7.** K-48–K-53.
- **F. Perbandingan dengan literatur** (≈ 200). **Tabel 6.** K-54.

## V. Diskusi (900–1.200 kata)

1. **Jawaban P1–P4** (≈ 250). K-55, K-49, K-47, K-48.
2. **Mengapa konteks waktu dominan** (≈ 150). Aturan penilaian memakai *epoch* tetangga; bukti independen CMT; hipnogram lebih mirip pakar. K-56.
3. **Mengapa *focal loss* tidak membantu** (≈ 150). Ketimpangan sedang setelah *trimming*; N1 ambigu menurut pakar; bobot kelas hanya menggeser ambang. Ditulis sebagai penjelasan yang belum diuji. K-57.
4. **Kebocoran dan cara membaca literatur** (≈ 150). Selisih laporan sendiri vs uji ulang; selisih < 2 poin tidak dapat ditafsirkan; dugaan hafalan pada model besar. K-58, K-59.
5. **REM → N2 di bawah temazepam** (≈ 150). Konsisten dengan *spindle* menguat; implikasi untuk studi obat; mekanisme sebagai dugaan. K-60.
6. **Generalisasi dan κ terhadap plafon pakar** (≈ 100). K-61, K-63, K-64.
7. **Keterbatasan dan ancaman validitas** (≈ 200; prosa, boleh satu daftar). K-62.

## VI. Kesimpulan (250–350 kata)

Jawaban ringkas P1–P4 dalam satu paragraf; satu paragraf pekerjaan lanjutan (kegagalan subjek, ablasi pada 78 subjek, uji *spindle* pada *epoch* REM yang salah, basis data eksternal lain, normalisasi waktu nyata). K-65.

## Pernyataan dan Ucapan Terima Kasih (100–200 kata)

- **Kontribusi penulis** (gaya CRediT): penanda P1–P3 sampai Tahap 7.
- **Ketersediaan data dan kode:** Sleep-EDF Expanded (PhysioNet, ODC-By 1.0). Kode: lihat keputusan terbuka D-3 di bawah.
- **Ucapan terima kasih:** dosen pengampu (Ajie Kusuma Wardhana, S.Kom., M.Eng.).
- **Tanpa** pernyataan alat AI (keputusan pengguna).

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
| Tabel 1 | Skala eksperimen: himpunan data, subjek, rekaman, *epoch*, modalitas; model dilatih (656 DL + 131 GBDT), konfigurasi, *seed*, *fold*, jam GPU, perbandingan berpasangan, keluarga Holm | S-01–S-15 |
| Tabel 2 | Himpunan data: SC-78, SC-20, ST (rekaman, subjek, usia, durasi, *epoch* berlabel, porsi kelas, peran) | `T/01_dataset_overview`, `T/02_cache_manifest`, `T/07_st_manifest`, D-xx, P-xx |
| Tabel 3 | Hasil utama SC-20 dan SC-78: ACC, MF1, κ, F1 per kelas (GBDT vs CNN ± sd) + selisih per subjek [IK], lebih baik, *p* | `T/03_baseline_metrics`, `T/04_cnn_sc20_*`, `T/05_cnn_sc78_*` |
| Tabel 4 | Ablasi (MF1, Δ [IK], lebih baik, *p*, *p* Holm) + kontras 2×2 + kebocoran (per subjek vs acak per *epoch*, CNN dan GBDT) | `T/06_ablation_summary`, `T/06_ablation_paired`, `T/06_ablation_loss_contrasts`, `T/06_ablation_leakage`, `T/03_baseline_leakage` |
| Tabel 5 | ST: MF1/κ semua, plasebo, temazepam (3 model); F1 per kelas; lima perbandingan berpasangan; seusia | `T/08_st_metrics`, `T/08_st_paired_tests`, `T/08_st_age_groups` |
| Tabel 6 | Literatur SC-78 per subjek (13 baris, termasuk *baseline* dan proyek) | `literatur/matriks_literatur.md` bagian A (LIT-07–LIT-10f) |

## Keputusan terbuka untuk ⏸3

- **D-1. Penempatan Tabel 1 (skala).** Usulan: di Pendahuluan setelah daftar kontribusi, ditempatkan di puncak halaman 2, agar kompleksitas terlihat di dua halaman pertama (rubrik 40%).
- **D-2. Gambar 8 (hipnogram).** Usulan: tidak di makalah, hanya di slide cadangan.
- **D-3. Ketersediaan kode.** Repositori GitHub proyek ada, tetapi README menyatakan lisensi kode belum ditentukan. Pilihan: (a) tautan repositori; (b) "tersedia atas permintaan". Perlu keputusan pengguna.
- **D-4. Surel penulis.** Draf teman mencantumkan surel dua anggota. Usulan: tanpa surel sampai pengguna memutuskan.
