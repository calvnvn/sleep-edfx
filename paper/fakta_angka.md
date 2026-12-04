# Fakta angka: satu-satunya sumber angka makalah dan slide

Diperbarui: 3 Desember 2026 (Tahap 0). Setiap angka yang masuk ke makalah atau slide wajib memiliki ID di berkas ini. Bila angka di dokumen lain berbeda, yang berlaku adalah angka di sini, karena setiap baris ditelusuri ke CSV, keluaran notebook, atau skrip turunan.

## Konvensi

- **Format.** Koma desimal, titik ribuan, persen tanpa spasi, rentang dengan *en dash*. Nilai mentah dari CSV ditulis di kolom "Nilai mentah" bila pembulatannya perlu diperiksa.
- **Nilai *p*.** Tiga desimal; "< 0,001" bila lebih kecil. Jenis uji: Wilcoxon *signed-rank* berpasangan per subjek (dua sisi, `scipy.stats.wilcoxon`); koreksi Holm hanya bila disebut.
- **Singkatan sumber.**
  - `T/xx_nama` = `results/tables/xx_nama.csv`.
  - `nbXX sN` = keluaran sel N notebook XX (teks di `paper/_ekstrak/nbXX.md`).
  - `TR` = `paper/_ekstrak/turunan.txt`, keluaran `paper/tools/hitung_turunan.py` (hanya membaca `data/processed/`).
- `TR (st_pred_per_seed)` = bagian TR yang memakai `paper/_ekstrak/st_pred_per_seed.npz` dari `paper/tools/prediksi_st_per_seed.py`.
  - `FIG/xx` = angka yang tertera pada `results/figures/xx.png` (dibaca visual, hanya bila tidak ada sumber teks).
  - `SC-subj` / `ST-subj` = `data/raw/sleep-edfx/SC-subjects.xls` / `ST-subjects.xls`.

## 0. Definisi metrik (dari kode, bukan asumsi)

| ID | Definisi | Sumber |
|---|---|---|
| DEF-01 | **MF1 gabungan**: F1 per kelas dihitung atas seluruh *epoch* uji yang digabung dari semua *fold* (label −1 dikecualikan), lalu dirata-ratakan tanpa bobot atas lima kelas. Untuk CNN dihitung per *seed*, lalu dilaporkan rerata ± simpangan baku atas 3 *seed*. *Baseline* GBDT satu *run* (deterministik). | `src/sleep_dl.py` `summarise`; nb04 s25, nb05 s16 |
| DEF-02 | **MF1 per subjek**: F1 makro hanya atas tahap yang benar-benar dimiliki subjek itu (`labels=np.unique(y_subjek)`). Untuk CNN dihitung per *seed* lalu dirata-ratakan atas 3 *seed* sebelum dibandingkan. | `sleep_dl.per_subject_mf1`; nb05 s19 (`mf1_seed.mean(axis=1)`) |
| DEF-03 | **Selisih berpasangan**: *a* − *b* per subjek (poin MF1). Dilaporkan rerata, IK *bootstrap* persentil 95% (10.000 pengambilan ulang subjek, `seed` 0), jumlah subjek dengan *a* > *b*, dan *p* Wilcoxon. | `sleep_dl.paired` |
| DEF-04 | **Koreksi Holm**: *step-down* Holm–Bonferroni atas satu keluarga perbandingan: 9 lengan ablasi; 5 perbandingan ST. Kontras 2×2 *loss* dilaporkan **tanpa** koreksi. | `sleep_dl.holm`; nb06 s19, nb08 s23 |
| DEF-05 | **κ**: Cohen's κ atas *epoch* gabungan (sama seperti DEF-01). | `summarise` |
| DEF-06 | **Sensitivitas** = diagonal matriks konfusi yang dinormalkan per baris. Dipakai **rerata matriks per *seed*** (seperti gambar notebook). Untuk ST, prediksi per *seed* direkonstruksi oleh `paper/tools/prediksi_st_per_seed.py` (inferensi dari bobot tersimpan, tanpa pelatihan; rerata = `st_predictions.npz` persis, MF1 per *seed* = T/08_st_runs). | nb05 s22, nb08 cms |
| DEF-07 | **Pergantian tahap per jam**: jumlah perubahan label antar-*epoch* berlabel yang berurutan dalam satu rekaman, dibagi durasi (*epoch* berlabel × 30 detik). | nb06 `transitions_per_hour` |
| DEF-08 | **Inferensi CNN**: jendela 20 *epoch* digeser 10 (setengah jendela); peluang tiap *epoch* dirata-ratakan atas jendela yang menutupinya. | `sleep_dl.predict_probs` |
| DEF-09 | ***Focal loss* berbobot**: rerata atas *epoch* berlabel dari −w_y (1 − p_y)^γ log p_y; w_c ∝ 1/√(frekuensi kelas di data latih), dinormalkan ke rerata 1; CE = γ 0 tanpa bobot (dipakai `nn.CrossEntropyLoss`, identik secara numerik). Dipakai untuk Persamaan 1 (Revisi R1). | `src` FocalLoss, class_weights |

## 1. Data

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| D-01 | Rekaman Sleep-EDF Expanded (SC + ST) | 197 | SC 153, ST 44 | T/01_dataset_overview |
| D-02 | Subjek total | 100 | SC 78, ST 22 | T/01 |
| D-03 | Total durasi rekaman | 3.849,0 jam | ≈ 461.870 *epoch*; berkas mentah 8,1 GB | T/01; README §8; CATATAN 4.1 |
| D-04 | SC-78: rekaman / subjek | 153 / 78 | | T/01 |
| D-05 | SC-78: rentang usia | 25–101 tahun | median per subjek 57 tahun (tabel resmi) | T/01; SC-subj |
| D-06 | SC-78: jenis kelamin | 41 perempuan, 37 laki-laki | kolom `sex (F=1)` | SC-subj |
| D-07 | SC-78: rerata durasi per rekaman | 22,7 jam | total 3.470,2 jam | T/01 |
| D-08 | SC-20: rekaman / subjek / usia | 39 / 20 / 25–34 tahun | subjek 00–19 | T/01 |
| D-09 | SC-20: rerata durasi | 22,9 jam | | T/01 |
| D-10 | ST: rekaman / subjek | 44 / 22 | tiap subjek 1 malam plasebo + 1 malam temazepam | nb07 s5 |
| D-11 | ST: rentang usia | 18–79 tahun | tabel resmi; *header* EDF memberi 18–78 (lebih muda 1 tahun pada 7 subjek) | nb07 s5; ST-subj; T/01 (18–78) |
| D-12 | ST: median usia | 35 tahun | SC-78: 57 tahun | nb08 s17 |
| D-13 | ST: jenis kelamin | 15 perempuan, 7 laki-laki | | nb07 s5; T/07_st_manifest |
| D-14 | ST: rerata durasi | 8,6 jam | | T/01 |
| D-15 | ST: urutan kondisi | malam 1: plasebo 12, temazepam 10; malam 2: plasebo 10, temazepam 12 | *crossover* | nb07 s5 |
| D-16 | Frekuensi sampel EEG/EOG | 100 Hz (3.000 sampel per *epoch*) | Fpz-Cz, Pz-Oz, EOG horizontal | nb02 s8 |
| D-17 | EMG SC | *envelope* 1 Hz (30 nilai per *epoch*) | *header*: "HP:16Hz Rectification LP:0.7Hz" | nb02 s8 |
| D-18 | EMG ST | mentah 100 Hz | dijadikan tiruan *envelope* (P-20) | KEPUTUSAN K9 |
| D-19 | Komposisi tahap SC-78 per kelompok usia (W / N1 / N2 / N3 / REM, % *epoch* sesudah *trimming*) | 25–39: 19,6 / 6,6 / 42,1 / 13,5 / 18,2; 40–59: 33,2 / 10,3 / 37,7 / 5,5 / 13,4; 60–79: 31,2 / 13,7 / 35,9 / 6,2 / 13,0; ≥ 80: 48,0 / 12,6 / 27,3 / 2,8 / 9,3 | dihitung per rekaman | nb01 s24 |

## 2. *Pre-processing* dan distribusi kelas

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| P-01 | SC-78: *epoch* sebelum *trimming* (semua label) | 416.424 | 1.463 tak berlabel; 414.961 berlabel | nb02 s23 |
| P-02 | SC-78 sebelum *trimming*, per tahap | W 285.433; N1 21.522; N2 69.132; N3 13.039; REM 25.835 | | nb02 s23, s32 |
| P-03 | SC-78 sesudah *trimming*, per tahap | W 65.941; N1 21.522; N2 69.132; N3 13.039; REM 25.835 | N1–REM tidak berubah | nb02 s32; T/02_cache_manifest (jumlah kolom) |
| P-04 | SC-78: *epoch* di dalam jendela / berlabel / −1 | 195.767 / 195.469 / 298 | | nb02 s32 |
| P-05 | Porsi kelas sebelum → sesudah *trimming* | W 68,8% → 33,7%; N1 5,2% → 11,0%; N2 16,7% → 35,4%; N3 3,1% → 6,7%; REM 6,2% → 13,2% | sesudah, 2 desimal: 33,73 / 11,01 / 35,37 / 6,67 / 13,22 | nb02 s32; TR |
| P-06 | *Epoch* −1 di dalam jendela, SC-78 | 298 (0,15%); 287 di tengah malam, 11 di tepi; 49 dari 153 rekaman; terpanjang 97 berurutan | 148 dari satu rekaman | KEPUTUSAN K1 |
| P-07 | SC-20: *epoch* jendela / berlabel | 42.368 / 42.307 | W 8.284; N1 2.804; N2 17.799; N3 5.703; REM 7.717; −1: 61 | nb04 s5 |
| P-08 | Contoh SC4001E | 22,1 jam → 7,0 jam (841 dari 2.650 *epoch*); Wake 1.997 → 188 | | nb02 s26 |
| P-09 | Filter EEG/EOG | Butterworth orde 4, 0,3–35 Hz, fase nol (`sosfiltfilt`); −6,0 dB pada 0,3 dan 35 Hz | penguatan pada 1–10 Hz 0,0 dB; 30 Hz −0,5 dB | nb02 s35 |
| P-10 | Normalisasi | *robust scaling* per rekaman per kanal (median, IQR), dipotong ±20 | | CATATAN 5.2; nb02 |
| P-11 | Rasio IQR mentah terbesar/terkecil antar-rekaman | Fpz-Cz 4,5 kali; Pz-Oz 7,9 kali; EOG 6,8 kali; EMG 73,5 kali | CATATAN 5.3 menyebut "sekitar 8 kali untuk EEG": itu Pz-Oz, Fpz-Cz hanya 4,5 | T/02_cache_manifest (iqr_fpz, iqr_pz, iqr_eog, iqr_emg) |
| P-12 | EMG SC bernilai negatif | 4,2% sampel; 119 dari 153 rekaman | median per rekaman −0,99 s.d. 17,79; IQR 0,07 s.d. 5,15 | nb02 s41 |
| P-13 | Pembanding transformasi EMG (nilai hilang %; kemiringan; AUC Wake vs REM) | mentah 0,000 / 3,281 / 0,842; log 4,274 / −2,921 / 0,817; *robust* 0,357 / −2,421 / 0,838; ***robust* + arcsinh 0,357 / −0,874 / 0,850** | | nb02 s44 |
| P-14 | Pemeriksaan mutu SC | 153 rekaman, semua nilai hingga; ditandai: pemotongan 9, EEG datar 0, EMG 17, salah satu 20 | 11 dari 17 rekaman EMG bertanda milik subjek ≥ 80 tahun | nb02 s62; nb05 s5 |
| P-15 | Cache SC | 153 berkas, 3,55 GB, galat `float16` maks. 0,0078 | | nb02 s71 |
| P-16 | ST: *epoch* jendela / berlabel (sebelum aturan EEG datar) / −1 | 44.157 / 42.467 / 1.690 | sama dengan K1 | nb07 s8 |
| P-17 | ST: *epoch* EEG datar | 1.260, di antaranya 62 berlabel (Wake) | aturan: SD Fpz-Cz < 0,05 IQR | nb07 s11 |
| P-18 | **ST: *epoch* berlabel yang diuji** | **42.405** (plasebo 21.157; temazepam 21.248) | | nb07 s11; nb08 s5; T/07 |
| P-19 | Kesetaraan pengolahan ST | SC4001E diproses ulang: label dan EMG identik; selisih EEG/EOG maks. 0,0078 | | nb07 s2 |
| P-20 | Tiruan *envelope* EMG ST | *high-pass* 16 Hz (Butterworth orde 4), nilai mutlak, *low-pass* 0,7 Hz (orde 2), fase nol, rerata per detik | | nb07; K9 |
| P-21 | Porsi daya *sigma* (12–15 Hz) EEG pada N2 | SC 2,0%; ST plasebo 3,1%; ST temazepam 5,5% | median atas *epoch*, porsi daya 0,5–30 Hz | nb07 s14 |
| P-22 | Porsi delta EEG pada N2 | SC 81,4%; plasebo 79,6%; temazepam 75,4% | | nb07 s14 |
| P-23 | EMG ST: AUC Wake vs REM | SC 0,879; plasebo 0,984; temazepam 0,992 | median Wake (satuan IQR): 0,280 / 1,480 / 1,644 | nb07 s14 |
| P-24 | EOG 10–30 Hz pada N2 | SC 6,5%; plasebo 9,6%; temazepam 15,6% | | nb07 s14 |
| P-25 | Porsi kelas ST (set uji 42.405; W / N1 / N2 / N3 / REM) | 9,8 / 8,6 / 46,8 / 15,1 / 19,7% | | T/07_st_manifest (n_*); tab_data |

## 3. *Baseline* GBDT

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| B-01 | Fitur | 33 per *epoch* (12 per kanal EEG, 5 EOG, 4 EMG); konteks ±2 → 165 kolom | | nb03 s14; K5 |
| B-02 | Model | `HistGradientBoostingClassifier`, laju belajar 0,1, 31 daun, `max_bins` 63, bobot kelas seimbang, *early stopping* pada *log-loss* validasi (20 iterasi, maks. 500) | | K5 |
| B-03 | SC-20 (20 *fold*, satu subjek per *fold*) | ACC 84,1; MF1 79,2; κ 0,784 | 0,840854 / 0,792042 / 0,783618 | T/03_baseline_metrics |
| B-04 | SC-20 F1 per kelas | W 89,8; N1 49,3; N2 86,8; N3 83,6; REM 86,5 | | T/03_baseline_metrics |
| B-05 | SC-78 (10 *fold*) | ACC 80,7; MF1 76,5; κ 0,739 | 0,806547 / 0,764628 / 0,739163 | T/03_baseline_metrics |
| B-06 | SC-78 F1 per kelas | W 91,8; N1 51,0; N2 81,5; N3 74,6; REM 83,5 | | T/03_baseline_metrics |
| B-07 | MF1 per *fold* | SC-20 78,6 ± 5,8; SC-78 76,4 ± 2,4 | | T/03_baseline_metrics |
| B-08 | Tangga sinyal SC-20 (MF1 / κ) | Fpz-Cz 68,4 / 0,665; + Pz-Oz 72,5 / 0,712; + EOG 75,1 / 0,736; + EMG 76,6 / 0,754; + konteks ±2 79,2 / 0,784 | F1-N1: 29,3 / 34,6 / 41,7 / 43,7 / 49,3; F1-REM: 68,4 / 73,9 / 79,1 / 82,9 / 86,5 | T/03_baseline_ablation |
| B-09 | Pentingnya kelompok fitur SC-78 (penurunan MF1 saat diacak) | Fpz-Cz 21,60; Pz-Oz 19,77; EOG 11,19; EMG 1,94 poin | | nb03 s35; T/03_baseline_importance |
| B-10 | Usia vs MF1 per subjek SC-78 | r = −0,43 | dengan usia resmi; MF1 per kelompok: 25–39 79,0 (n 20); 40–59 73,2 (21); 60–79 71,2 (21); ≥ 80 68,7 (16) | nb03 s38; T/03_baseline_per_subject |
| B-11 | EMG bertanda | MF1 74,3 (63 subjek EMG baik) vs 68,8 (15 subjek bertanda) | | nb03 s38 |
| B-12 | Sensitivitas SC-78 | W 89,3; N1 60,0; N2 76,9; N3 84,6; REM 83,8 | | nb05 s22; TR |
| B-13 | *Precision* SC-78 | W 94,4; N1 44,3; N2 86,7; N3 66,7; REM 83,2 | | TR |
| B-14 | Porsi tebakan SC-78 | N1 14,9%; N3 8,5% (porsi sebenarnya 11,0% dan 6,7%) | | TR |
| B-15 | Sensitivitas SC-20 | W 87,5; N1 55,3; N2 85,0; N3 86,1; REM 87,3 | | nb04 s31 |
| B-16 | Waktu | SC-20 211 detik; SC-78 694 detik | | nb03 s20, s23 |

## 4. CNN + Bi-LSTM pada SC-20

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| C-01 | Parameter total | 1.089.477 | EEG 262.400; EOG 65.872; EMG 1.712; Bi-LSTM 757.760; kepala 1.285; LayerNorm fusi 448 | nb04 s11; `SleepNet.fuse` |
| C-02 | Porsi parameter di Bi-LSTM | 69,6% | 757.760 / 1.089.477 | dihitung |
| C-03 | Vektor fusi per *epoch* | 224 (EEG 128 + EOG 64 + EMG 32) | | `SleepNet` |
| C-04 | Kernel cabang dua skala | 50 sampel (0,5 detik, *stride* 6) dan 400 sampel (4 detik, *stride* 50) | | CATATAN 7.2; `DualScaleBranch` |
| C-05 | Pelatihan | AdamW, laju belajar 0,001, *cosine annealing*, *gradient clipping* 1,0, *dropout* 0,3; *early stopping* MF1 validasi, kesabaran 6, maks. 30 putaran latih; 32 jendela × 20 *epoch* = 640 *epoch* per *batch* | *weight decay* 10⁻⁴; jendela latih digeser 10 *epoch* |  K6; nb06 s10 |
| C-06 | Bobot kelas (∝ 1/√frekuensi, rerata 1), SC-20 | W 0,89; N1 1,52; N2 0,60; N3 1,07; REM 0,92 | | nb04 s14 |
| C-07 | Validasi | 2 subjek per *fold*, identik dengan *baseline*; latih 17 subjek | | nb04 s17 |
| C-08 | Uji menghafal | 16 jendela, akurasi 100% (*loss* akhir 0,001) | | nb04 s20 |
| C-09 | CE (3 *seed*) | ACC 85,1 ± 0,1; MF1 80,1 ± 0,4; κ 0,795 ± 0,001; F1-N1 53,0 ± 1,1; MF1 validasi 82,5 ± 0,2 | *seed*: 80,42 / 80,14 / 79,72 | T/04_cnn_sc20_metrics; T/04_cnn_sc20_runs |
| C-10 | *Focal* berbobot (3 *seed*) | ACC 84,5 ± 0,6; MF1 80,2 ± 0,9; κ 0,790 ± 0,008; F1-N1 53,4 ± 2,4; validasi 82,4 ± 0,1 | | T/04_cnn_sc20_metrics |
| C-11 | CE − *baseline*, per subjek | +0,64 poin, IK 95% [−0,52; 2,07]; 12 dari 20; *p* = 0,475 | 0,637694; 0,474905; IK dihitung ulang dengan algoritme `sleep_dl.paired` (replikasi diverifikasi pada IK SC-78) | T/04_cnn_sc20_paired_tests; buat_tabel.py |
| C-12 | *Focal* − *baseline* | +0,56; 14 dari 20; *p* = 0,202 | | T/04_cnn_sc20_paired_tests |
| C-13 | *Focal* − CE | −0,07; 11 dari 20; *p* = 0,927 | | T/04_cnn_sc20_paired_tests |
| C-14 | Sensitivitas CE / *focal* | CE: W 89,4; N1 50,5; N2 88,1; N3 81,2; REM 89,0. *Focal*: 87,9; 60,1; 84,9; 85,0; 88,6 | | nb04 s31 |
| C-15 | Putaran latih terbaik | median 6, rentang 1–30 | | nb04 s38 |
| C-16 | Waktu GPU nb04 | 167,9 menit ≈ 2,8 jam (6 *run*) | | TR |
| C-17 | Kesepakatan hipnogram SC4001E | *baseline* 86,2%; CNN 86,7% | ilustrasi saja | nb04 s41 |

## 5. CNN + Bi-LSTM pada SC-78 (patokan utama)

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| E-01 | *Fold* | 10 (`GroupKFold`), per *fold* 7–8 subjek uji, 7–8 validasi, 63 latih | identik dengan *baseline* (MF1 per *fold* ulang 76,4 ± 2,4) | nb05 s8 |
| E-02 | CNN (3 *seed*) | ACC 83,6 ± 0,4; **MF1 78,0 ± 0,6**; **κ 0,774 ± 0,005** | *seed*: MF1 77,36 / 78,49 / 78,27 | T/05_cnn_sc78_metrics; T/05_cnn_sc78_runs |
| E-03 | CNN F1 per kelas | W 93,2 ± 0,2; N1 52,7 ± 0,8; N2 85,0 ± 0,3; N3 73,7 ± 1,8; REM 85,6 ± 0,1 | | T/05_cnn_sc78_metrics |
| E-04 | Selisih gabungan CNN − *baseline* | ACC +3,0; MF1 +1,6; κ +0,035; F1: W +1,4; N1 +1,7; N2 +3,6; N3 −0,9; REM +2,1 | | T/05_cnn_sc78_metrics |
| E-05 | **Per subjek CNN − *baseline*** | **+1,06 poin, IK 95% [−0,26; 2,29]; 48 dari 78; *p* = 0,005**; median +1,6 | 1,057598; −0,257704; 2,288199; *p* 0,005243 | T/05_cnn_sc78_paired_tests; nb05 s19 |
| E-06 | Simpangan baku MF1 antar-*fold* | CNN 3,1; *baseline* 2,4 | | nb05 s16 |
| E-07 | Sebaran MF1 per subjek antar-*seed* | sekitar 1,8 poin (tipikal) | | nb05 s19 |
| E-08 | Tiga kegagalan besar (*baseline* → CNN) | subjek 36 (51 th): 67,1 → 42,1; subjek 17 (31 th): 69,5 → 54,1; subjek 25 (56 th): 80,0 → 64,7 | selisih −25,0 / −15,4 / −15,3; pola kesalahan (REM tak dikenali dan N3→N2; Wake→REM/N1; N3 hampir tak pernah dikenali: sensitivitas 1,1%, lihat E-33) dari KEPUTUSAN K7 | T/05_cnn_sc78_per_subject; K7 |
| E-09 | Rentang MF1 per subjek | CNN 42,1–88,4; *baseline* 40,3–86,6 | | T/05_cnn_sc78_per_subject |
| E-10 | Sensitivitas CNN (rerata per *seed*) | W 92,0; N1 50,7; N2 86,8; N3 73,2; REM 86,4 | selisih vs *baseline*: +2,7 / −9,3 / +10,0 / −11,4 / +2,6 | nb05 s22; TR |
| E-11 | *Precision* CNN (rerata per *seed*) | W 94,3; N1 54,8; N2 83,3; N3 74,2; REM 84,9 | | TR |
| E-12 | Porsi tebakan CNN (rerata per *seed*) | N1 10,2%; N3 6,6% | | TR |
| E-13 | Kelompok usia (MF1 per subjek *baseline* / CNN / selisih [IK]; lebih baik; *p*) | 25–39: 79,0 / 80,4 / +1,40 [−0,73; 3,05]; 14/20; 0,012. 40–59: 73,2 / 72,7 / −0,51 [−3,83; 2,14]; 13/21; 0,412. 60–79: 71,2 / 72,4 / +1,18 [−1,17; 4,03]; 11/21; 0,838. ≥ 80: 68,7 / 71,2 / +2,52 [0,89; 4,28]; 10/16; 0,025 | uji eksploratif; Holm 4 uji: 25–39 0,048, ≥ 80 0,075 (dihitung) | T/05_cnn_sc78_age_groups |
| E-14 | Korelasi usia | usia–MF1: *baseline* −0,43, CNN −0,37; usia–selisih 0,07 | dengan usia resmi (−0,42 / −0,36 / 0,065 bila usia dari *header* malam kedua) | TR; lihat STATUS (perbedaan usia) |
| E-15 | EMG bertanda, subjek ≥ 60 th | selisih CNN − *baseline*: bertanda +3,3 (11 subjek) vs tidak +1,1 (26) | | nb05 s28 |
| E-16 | Rekaman EMG bertanda saja (17 rekaman, 24.725 *epoch*) | MF1 *baseline* 72,2 vs CNN 75,3; F1-REM 71,6 vs 75,0 | tanpa rekaman bertanda: 77,0 vs 78,3 | T/05_cnn_sc78_emg |
| E-17 | SC-20 dalam SC-78: ~63 vs 17 subjek latih | MF1 gabungan 80,8 vs 80,1; per subjek +1,15 [−0,42; 2,46], 14 dari 20, *p* = 0,030 | 0,029575 | T/05_cnn_sc78_paired_tests |
| E-18 | Putaran latih terbaik | median 5, rentang 1–18 | | nb05 s34 |
| E-19 | Waktu GPU | 167,5 menit ≈ 2,8 jam (3 *seed*) | 54,1 / 58,7 / 54,7 | TR; T/05_cnn_sc78_runs |
| E-30 | Komposisi label, median 75 subjek SC-78 lain (% *epoch* dinilai) | W 28,4 / N1 9,6 / N2 36,8 / N3 6,0 / REM 14,4 | sensitivitas CNN median subjek lain: W 93,8; N1 53,9; N2 88,2; N3 77,2; REM 91,0 | tools/analisis_kegagalan.py (Revisi R1, 4 Des 2026) |
| E-31 | Subjek 36 (1 rekaman, 824 *epoch*) | komposisi W 18,9 / N1 6,4 / N2 60,6 / N3 5,8 / REM 8,3; sensitivitas GBDT vs CNN: N3 79,2 vs 3,5; REM 73,5 vs 0,0; N2 79,8 vs 92,9 | CNN: N3 → N2 95,1% (48 *epoch* N3); REM → N2 43,6% (68 *epoch* REM); porsi tebakan CNN N2 67,7%, N3 0,2%, REM 0,0% | tools/analisis_kegagalan.py |
| E-32 | Subjek 17 (2 rekaman, 2.775 *epoch*) | komposisi W 31,2 / N1 2,3 / N2 36,6 / N3 14,5 / REM 15,4; sensitivitas GBDT vs CNN: W 74,1 vs 36,8; N3 70,7 vs 45,9 | CNN: W → REM 36,9% (865 *epoch* W); N3 → N2 53,6%; porsi tebakan REM 25,8%; MF1 CNN per malam 57,7 dan 49,3 | tools/analisis_kegagalan.py |
| E-33 | Subjek 25 (2 rekaman, 1.992 *epoch*) | komposisi W 17,2 / N1 10,8 / N2 49,9 / N3 6,0 / REM 16,1; sensitivitas GBDT vs CNN: N3 87,5 vs 1,1; REM 94,1 vs 91,2 | CNN: N3 → N2 98,9% (120 *epoch* N3); MF1 CNN per malam 65,9 dan 63,1 | tools/analisis_kegagalan.py |
| E-34 | Ketiga subjek gagal dan tanda EMG | tidak satu pun bertanda EMG bermasalah | kolom flag_emg | T/05_cnn_sc78_per_subject |
| E-35 | Subjek 17 pada model SC-20 (17 subjek latih) | MF1 CNN 63,8 (SC-78: 54,1) | kegagalan sudah tampak dengan data latih berbeda | nb05 s33 |
| E-36 | Porsi tebakan N3 SC-78 (Revisi R1, tinjauan R1R2) | porsi N3 sebenarnya 6,7%; tebakan CNN 6,6 / 6,4 / 6,6% per *seed*; tebakan GBDT 8,5% | 6,67; 6,65/6,44/6,65; 8,46 | baseline_predictions.npz, cnn_sc78_runs (dihitung ulang) |
| E-37 | Subjek 17 per malam (CNN SC-78, rerata 3 *seed*) | SC4171E: sensitivitas W 30,5%, W → REM 18,0% (176 *epoch* W); SC4172E: W 38,4%, W → REM 41,7% (689 *epoch* W) | | idem |
| E-38 | Subjek 17 pada model SC-20 | MF1 CNN 63,8 vs *baseline* 65,3 (selisih ≈ −1,5); sensitivitas W CNN 72,4%, W → REM 1,8% (865 *epoch* W). Kegagalan khas CNN (W → REM) baru muncul pada model SC-78; E-35 tidak boleh dibaca sebagai "sudah gagal di SC-20" | 0,638 vs 0,653 | T/04_cnn_sc20_per_subject; cnn_sc20_predictions.npz |
| E-39 | IQR EOG mentah SC4362F (subjek 36) | 6,02, terkecil dari 153 rekaman SC (median 18,19) | | T/02_cache_manifest (iqr_eog) |
| E-20 | Jendela latih SC-78 | 19.492 jendela | | nb05 s11 |

## 6. Ablasi pada SC-20

Referensi = CNN + Bi-LSTM dengan CE tanpa bobot, jendela 20. Selisih = lengan − referensi per subjek (n = 20); *p* Holm atas 9 lengan.

| ID | Lengan | MF1 (3 *seed*) | κ | Selisih [IK 95%] | Lebih baik | *p* | *p* Holm | Sumber |
|---|---|---|---|---|---|---|---|---|
| A-01 | Referensi (CE) | 80,1 ± 0,4 | 0,795 | – | – | – | – | T/06_ablation_summary |
| A-02 | *Focal* berbobot | 80,2 ± 0,9 | 0,790 | −0,07 [−1,13; 0,95] | 11 | 0,927 | 1,000 | T/06_ablation_paired |
| A-03 | CE berbobot | 80,7 ± 0,3 | 0,795 | +0,39 [−0,60; 1,36] | 12 | 0,498 | 1,000 | T/06_ablation_paired |
| A-04 | *Focal* tanpa bobot | 79,9 ± 0,2 | 0,791 | −0,42 [−1,42; 0,61] | 7 | 0,522 | 1,000 | T/06_ablation_paired |
| A-05 | **Tanpa Bi-LSTM** | **77,6 ± 0,1** | 0,769 | **−2,34 [−3,43; −1,37]** | **3** | **< 0,001** (0,000082) | **< 0,001** (0,000738) | T/06_ablation_paired |
| A-06 | Hanya EEG Fpz-Cz | 78,3 ± 0,4 | 0,778 | −1,75 [−3,21; −0,25] | 7 | 0,044 | 0,352 | T/06_ablation_paired |
| A-07 | EEG dua kanal | 79,0 ± 0,3 | 0,781 | −1,19 [−2,36; 0,07] | 7 | 0,070 | 0,487 | T/06_ablation_paired |
| A-08 | EEG + EOG | 79,9 ± 0,1 | 0,788 | −0,11 [−0,93; 0,77] | 8 | 0,522 | 1,000 | T/06_ablation_paired |
| A-09 | Jendela 10 *epoch* | 80,1 ± 0,3 | 0,793 | +0,01 [−0,73; 0,79] | 8 | 0,674 | 1,000 | T/06_ablation_paired |
| A-10 | Jendela 30 *epoch* | 80,1 ± 0,8 | 0,794 | −0,03 [−0,76; 0,73] | 10 | 0,956 | 1,000 | T/06_ablation_paired |

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| A-11 | *Baseline* pada *epoch* yang sama | MF1 79,2 | | nb06 s16 |
| A-12 | Kontras 2×2: bobot kelas (rerata atas γ) | +0,37 [−0,45; 1,26]; 11 dari 20; *p* = 0,756 (tanpa koreksi) | 0,367326 | T/06_ablation_loss_contrasts |
| A-13 | Kontras 2×2: γ = 2 (rerata atas bobot) | −0,44 [−1,02; 0,13]; 7 dari 20; *p* = 0,231 | −0,442084 | T/06_ablation_loss_contrasts |
| A-14 | Kontras 2×2: interaksi | −0,04 [−1,28; 1,07]; 11 dari 20; *p* = 0,869 | | T/06_ablation_loss_contrasts |
| A-15 | Kisi 2×2 MF1 (γ0/γ2 × tanpa/dengan bobot) | γ0: 80,1 / 80,7; γ2: 79,9 / 80,2 | F1-N1: γ0 53,0 / 54,6; γ2 53,0 / 53,4 | T/06_ablation_loss_grid |
| A-16 | Pergantian tahap per jam | pakar 12,3; *baseline* 15,1; tanpa Bi-LSTM 19,5; jendela 10: 11,5; 20: 10,6; 30: 10,6 | 12,3469; 15,0869; 19,48; 11,51; 10,61; 10,60 | T/06_ablation_context; TR |
| A-17 | F1 per kelas tanpa Bi-LSTM vs referensi | W 88,9 vs 91,0; N1 47,1 vs 53,0; N2 86,3 vs 87,2; N3 82,6 vs 82,0; REM 83,2 vs 87,2 | | T/06_ablation_context |
| A-18 | Tangga modalitas CNN (MF1; F1-N1; F1-REM) | Fpz-Cz 78,3; 48,0; 85,5 → + Pz-Oz 79,0; 52,2; 83,7 → + EOG 79,9; 54,7; 85,4 → + EMG 80,1; 53,0; 87,2 | langkah CNN +0,7 / +0,9 / +0,2; GBDT tanpa konteks +4,2 / +2,5 / +1,5 | T/06_ablation_modality |
| A-19 | Kanal EEG kedua (EEG dua kanal − Fpz-Cz) | +0,57 [−0,34; 1,51]; 12 dari 20; *p* = 0,261 | | nb06 s28 |
| A-20 | Parameter lengan | tanpa Bi-LSTM 331.557; Fpz-Cz 901.797; EEG dua kanal 923.397; EEG + EOG 1.054.933 | | nb06 s10 |
| A-21 | Waktu GPU | lengan baru 11,9 jam + kebocoran 1,7 jam | | nb06 s34 |
| A-22 | Bobot kelas: pergeseran (rerata 3 *seed*; CE / CE berbobot / *focal* berbobot / *focal* tanpa bobot) | Sensitivitas N1 50,5 / 60,4 / 60,1 / 49,9; N3 81,2 / 84,9 / 85,0 / 81,0; N2 88,1 / 85,7 / 84,9 / 88,0. *Precision* N1 55,9 / 49,9 / 48,0 / 56,4. Porsi tebakan N1 6,0 / 8,0 / 8,3 / 5,9% (sebenarnya 6,6%) | bobot kelas, bukan γ, yang menggeser profil | TR (SC-20 loss arms) |

## 7. Kebocoran data (SC-20)

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| L-01 | CNN per subjek (*seed* 0) | ACC 85,1; MF1 80,4; F1-N1 54,2; κ 0,796 | 80,420095 | T/06_ablation_leakage |
| L-02 | CNN acak per *epoch* (*seed* 0) | ACC 93,3; MF1 90,6; F1-N1 75,4; κ 0,908 | 90,623232 | T/06_ablation_leakage |
| L-03 | **Penggelembungan CNN** | **+10,2 poin MF1** | 10,203; satu *seed* | dihitung dari L-01, L-02 |
| L-04 | GBDT per subjek / acak | ACC 84,1 / 90,0; MF1 79,2 / 86,2; F1-N1 49,3 / 63,6; κ 0,784 / 0,863 | | T/03_baseline_leakage; T/06_ablation_leakage |
| L-05 | **Penggelembungan GBDT** | **+7,0 poin MF1** | 7,045 | dihitung |
| L-06 | Pembagian bocor | 20 *fold* acak per *epoch*; per *fold* sekitar 36.172 latih, 4.020 validasi, 2.115 uji, dari ke-39 malam | | nb06 s7 |
| L-07 | Riwayat (sebelum *pre-processing*) | GBDT 81,0 (acak) vs 73,7 (per subjek) | tidak dipakai di makalah | README §8 |

## 8. Uji eksternal *zero-shot* pada ST

| ID | Besaran | Nilai | Nilai mentah / catatan | Sumber |
|---|---|---|---|---|
| ST-01 | Model akhir | dilatih pada 70 subjek SC (137 rekaman), validasi 8 subjek SC (27, 30, 46, 50, 64, 72, 76, 80); 3 *seed*; tanpa penyetelan pada ST | | nb08 s5 |
| ST-02 | MF1 validasi model akhir | lengkap 74,2 / 74,8 / 73,7; EEG saja 74,4 / 74,0 / 72,7 | putaran terbaik 7, 12, 7 dan 13, 15, 8 | T/08_final_models |
| ST-03 | Parameter EEG saja | 923.397 | | T/08_final_models |
| ST-04 | GBDT akhir | dilatih pada 174.814 *epoch* SC, 225 iterasi *boosting* | | nb08 s11 |
| ST-05 | **CNN lengkap, ST** | **MF1 79,0 ± 0,5; κ 0,761 ± 0,003**; ACC 83,4 ± 0,3 | | T/08_st_metrics |
| ST-06 | CNN lengkap per kondisi | plasebo MF1 78,2 ± 0,4, κ 0,750 ± 0,004; temazepam 79,7 ± 0,6, κ 0,771 ± 0,003 | | T/08_st_metrics |
| ST-07 | CNN EEG saja, ST | MF1 75,9 ± 1,2; κ 0,714 ± 0,019; plasebo 75,6; temazepam 76,1 | | T/08_st_metrics |
| ST-07b | F1 per kelas CNN EEG saja, ST | W 82,9 ± 1,9; N1 51,9 ± 2,8; N2 84,0 ± 1,4; N3 80,6 ± 0,8; REM 79,8 ± 2,9 | | T/08_st_metrics |
| ST-08 | GBDT, ST | MF1 77,6; κ 0,739; plasebo 77,6; temazepam 77,5 | | T/08_st_metrics |
| ST-09 | F1 per kelas CNN, ST | W 83,9 ± 1,5; N1 55,9 ± 1,8; N2 86,6 ± 0,5; N3 80,8 ± 0,3; REM 87,6 ± 0,4 | | T/08_st_metrics |
| ST-10 | F1 per kelas CNN plasebo → temazepam | W 82,9 → 85,3; N1 55,9 → 55,9; N2 85,3 → 87,8; **N3 77,1 → 84,4**; **REM 90,0 → 85,1** | | T/08_st_metrics |
| ST-11 | F1-REM EEG saja | 79,8 (ST semua); plasebo 83,2 → temazepam 76,4 | lengkap − EEG saja = 7,8 poin | T/08_st_metrics |
| ST-12 | F1 per kelas GBDT, ST | W 79,9; N1 57,4; N2 85,7; N3 79,6; REM 85,5 | | T/08_st_metrics |
| ST-13 | Usia (MF1 per subjek CNN: SC-78 vs ST; n SC/ST) | 18–39: 80,4 vs 80,4 (20/12); 40–59: 72,7 vs 73,0 (21/6); 60–79: 72,4 vs 76,5 (21/4) | GBDT: 79,0 vs 78,4; 73,2 vs 70,1; 71,2 vs 76,0. Kelompok "18–39" di SC berisi usia 25–39 | T/08_st_age_groups |
| ST-14 | Rerata MF1 per subjek | SC-78 CNN 74,3; ST CNN 77,6 | | nb08 s17 |
| ST-15 | Temazepam − plasebo, CNN | +2,33 [−1,06; 5,68]; 13 dari 22; *p* = 0,176; Holm 0,529 | | T/08_st_paired_tests |
| ST-16 | Temazepam − plasebo, EEG saja | +1,04 [−2,54; 4,51]; 12; *p* = 0,524; Holm 1,000 | | T/08_st_paired_tests |
| ST-17 | Temazepam − plasebo, GBDT | +0,41 [−2,97; 3,80]; 13; *p* = 0,849; Holm 1,000 | | T/08_st_paired_tests |
| ST-18 | CNN − GBDT (ST) | +1,91 [0,41; 3,68]; 14 dari 22; *p* = 0,036; **Holm 0,144** | 0,035875; 0,143501 | T/08_st_paired_tests |
| ST-19 | **CNN lengkap − EEG saja (ST)** | **+3,17 [1,92; 4,45]; 20 dari 22; *p* < 0,001; Holm < 0,001** | 0,000081; Holm 0,000403 | T/08_st_paired_tests |
| ST-20 | Komposisi tahap pakar (set uji 42.405) | plasebo W 11,1; N1 9,7; N2 44,9; N3 14,9; REM 19,5. Temazepam 8,4; 7,6; 48,7; 15,4; 19,9 | selisih: −2,6; −2,1; +3,9; +0,5; +0,3 poin persentase | T/08_st_stage_mix |
| ST-21 | Komposisi tahap prediksi CNN | plasebo 12,9; 6,6; 46,7; 16,3; 17,5. Temazepam 9,6; 4,7; 52,6; 17,0; 16,0 | selisih: −3,3; −1,9; **+5,9**; +0,7; **−1,5** | T/08_st_stage_mix |
| ST-22 | Komposisi prediksi GBDT, selisih | −2,8; −2,3; +5,0; +1,6; −1,5 | | T/08_st_stage_mix |
| ST-23 | Komposisi pakar (jendela sebelum aturan EEG datar, 42.467) | plasebo 11,3; 9,6; 44,8; 14,8; 19,5. Temazepam 8,5; 7,6; 48,7; 15,4; 19,8 | **jangan dipakai di makalah**; dipakai CATATAN 2.11/10.2 | nb07 s8 |
| ST-24 | **Sensitivitas REM CNN plasebo → temazepam** | **85,3% → 76,9%** (dibulatkan 85% → 77%) | rerata matriks per *seed*; identik dengan gambar notebook 08 | TR (st_pred_per_seed) |
| ST-25 | **REM terbaca N2** | **11,3% → 20,9%** | | TR (st_pred_per_seed) |
| ST-26 | Sensitivitas N3 | 80,8% → 88,8% | N3 terbaca N2: 18,9% → 11,0% | TR (st_pred_per_seed) |
| ST-27 | Sensitivitas lain CNN plasebo → temazepam | W 89,8 → 91,4; N1 47,0 → 45,4; N2 87,1 → 91,3 | | TR (st_pred_per_seed) |
| ST-28 | EEG saja: REM terbaca N2 | 22,8% → 32,0% (sensitivitas REM 74,4% → 65,1%) | rerata per *seed* | TR (st_pred_per_seed) |
| ST-29 | GBDT: REM terbaca N2 | 9,2% → 19,2% (sensitivitas REM 83,5% → 74,5%) | | TR |
| ST-30 | Versi *ensemble* CNN (tidak dipakai) | REM 86,0% → 77,4%; REM→N2 11,1% → 20,7%; N3 81,0% → 89,1% | pembanding saja | TR |
| ST-31 | Subjek 18 (53 th) | MF1 CNN plasebo 62,9; temazepam 48,4 | sulit untuk semua model | T/08_st_per_subject |
| ST-32 | Rentang MF1 per subjek CNN | plasebo 62,4–90,4; temazepam 48,4–92,8 | | T/08_st_per_subject |
| ST-33 | Waktu GPU model akhir | 45,3 menit (6 model) | | T/08_final_models |
| ST-34 | REM → N2 per subjek, CNN (temazepam − plasebo; per *seed* lalu rerata) | median 5,7% → 13,5%; rerata +8,84 [3,96; 13,94] poin persentase; naik pada 16 dari 22; *p* = 0,004 (0,004151); Holm (3 model) 0,008 (0,0083) | eksploratif (Tahap 4, R1-12); semua subjek ≥ 68 *epoch* REM pakar per malam (median 189) | TR (paper/tools/rem_n2_per_subjek.py) |
| ST-35 | REM → N2 per subjek, CNN EEG saja | median 14,4% → 22,0%; +8,19 [2,64; 14,26]; naik pada 15 dari 22; *p* = 0,028 (0,027535); Holm 0,028 | | TR (rem_n2_per_subjek.py) |
| ST-36 | REM → N2 per subjek, GBDT | median 3,5% → 11,6%; +8,85 [4,40; 13,76]; naik pada 17 dari 22; *p* = 0,001 (0,001304); Holm 0,004 (0,0039) | | TR (rem_n2_per_subjek.py) |
| ST-37 | Porsi REM pakar per subjek (temazepam − plasebo) | +0,38 [−2,07; 2,82] poin persentase; naik pada 13 dari 22; *p* = 0,750 | sensitivitas REM per subjek (tidak dipakai di naskah): CNN −8,51 [−13,77; −3,42], 7/22 naik, *p* = 0,013; GBDT −10,01, *p* = 0,001 | TR (rem_n2_per_subjek.py) |

## 9. Skala eksperimen (untuk tabel skala dan slide 8)

| ID | Besaran | Nilai | Rincian | Sumber |
|---|---|---|---|---|
| S-01 | Himpunan data | 3 (SC-20 ⊂ SC-78; ST) | | – |
| S-02 | Subjek / rekaman dipakai | 100 subjek; 197 rekaman | SC 78/153; ST 22/44 | D-01, D-02 |
| S-03 | *Epoch* berlabel yang dinilai | SC-78 195.469; ST 42.405; total 237.874 | SC-20 42.307 bagian dari SC-78 | P-04, P-18 |
| S-04 | Modalitas / kanal | 3 modalitas, 4 kanal (EEG Fpz-Cz, EEG Pz-Oz, EOG, EMG) | | D-16, D-17 |
| S-05 | **Model *deep learning* dilatih** | **656** | SC-20: 2 *loss* × 3 *seed* × 20 *fold* = 120. SC-78: 3 × 10 = 30. Ablasi: 8 lengan × 3 × 20 = 480, kebocoran 1 × 20 = 20. Model akhir ST: 2 × 3 = 6 | TR (jumlah *fold* per `.npz`) |
| S-06 | Model GBDT dilatih | 131 | SC-20 20; tangga sinyal 4 × 20 = 80; kebocoran 20; SC-78 10; ST 1 | nb03 s20–s32; nb08 s11 |
| S-07 | **Total model dilatih** | **787** | 656 + 131 | S-05 + S-06 |
| S-08 | Konfigurasi CNN berbeda | 12 | SC-20: CE, *focal* + 8 lengan ablasi + kebocoran; SC-78: 1 (beku); ST: lengkap dan EEG saja (2, satu sama dengan lengan EEG dua kanal) | nb04, nb06, nb08 |
| S-09 | *Seed* | 3 per konfigurasi (kebocoran 1) | | – |
| S-10 | Skema *fold* | SC-20: 20 *fold* satu subjek; SC-78: 10 *fold* `GroupKFold`; 2 / 7–8 subjek validasi per *fold* | | C-07, E-01 |
| S-11 | Waktu GPU tercatat | sekitar 20,0 jam (1.199 menit) | SC-20 2,8; SC-78 2,8; ablasi 13,6; ST 0,8 jam; GPU RTX 3050 6 GB *Laptop* | TR; nb04 s2 |
| S-12 | Perbandingan berpasangan per subjek | 31 (semula 27) | SC-20 3; SC-78 2 + 4 kelompok usia; ablasi 9 + 3 kontras + 1 kanal EEG; ST 5; REM → N2 per subjek 3 model + porsi REM pakar (Tahap 4, ST-34–ST-37) | T/04, T/05, T/06, T/08 |
| S-13 | Keluarga koreksi Holm | 3 dilaporkan (9 lengan ablasi; 5 perbandingan ST; REM → N2 eksploratif 3 model) | kelompok usia: Holm hanya di K7 | DEF-04 |
| S-14 | Ulangan *bootstrap* | 10.000 per perbandingan | | DEF-03 |
| S-15 | Data mentah | 8,1 GB; 3.849,0 jam rekaman | | D-03 |

## 10. Literatur (terverifikasi Tahap 1)

Semua angka di bawah dibaca dari tabel asal oleh penelaah Tahap 1 (lokasi di `literatur/catatan_baca/<kunci>.md`). Hanya rujukan [B] (dan [B\*] untuk TinySleepNet) yang boleh memberi angka.

| ID | Klaim | Nilai | Status | Sumber (lokasi) |
|---|---|---|---|---|
| LIT-01 | Kesepakatan antarpakar AASM, keseluruhan | 82,6% | [B] | rosenberg2013aasm (Abstrak) |
| LIT-02 | Kesepakatan per tahap | N1 63,0%; Wake 84,1%; N3 67,4%; N2 85,2%; REM tertinggi (kualitatif saja) | [B] | rosenberg2013aasm (Abstrak, Hasil, Pembahasan) |
| LIT-03 | Skala program | > 2.500 penilai; 9 potongan rekaman; 1.800 *epoch*; 3.296.905 keputusan | [B] | rosenberg2013aasm (Abstrak, Hasil) |
| LIT-03b | Pola ketidaksepakatan | N1 dinilai N2 21,7% dan W 10,9%; N3 dinilai N2 32,3%; 12% *bout* N1 ≥ 3 *epoch* | [B] | rosenberg2013aasm (Hasil) |
| LIT-03c | κ antarpakar (meta-analisis 11 studi) | 0,76 (IK 95% 0,71–0,81); N1 0,24; W 0,70; N2 0,57; N3 0,57; REM 0,69 | [B] | lee2022interrater (Tabel 1–2) |
| LIT-04 | AttnSleep Tabel I, SC-78 | W 65.951; N1 21.522; N2 69.132; N3 13.039; REM 25.835; total 195.479 | [B] | eldele2021attention (Tabel I) |
| LIT-05 | AttnSleep Tabel I, SC-20 | W 8.285; total 42.308 | [B] | eldele2021attention (Tabel I) |
| LIT-06 | DeepSleepNet Tabel I, SC-20 | W 7.927; total 41.950 | [B] | supratak2017deepsleepnet (Tabel I) |
| LIT-06b | MMASleepNet porsi kelas SC-78 | 33,74 / 11,01 / 35,37 / 6,67 / 13,22%; total 195.479 | [B] | zheng2022mmasleepnet (Tabel 1) |
| LIT-07 | AttnSleep 1 / 3 *epoch*, SC-78 (20-*fold*) | MF1 75,1 / 78,1; κ 0,74 / 0,77; F1-N1 42,0 / 47,4 (Tabel II–III: F1-N1 1 *epoch* 42,1) | [B] | eldele2021attention (Tabel V, VI) |
| LIT-07b | AttnSleep 1 / 3 *epoch*, SC-20 | MF1 78,1 / 80,9; κ 0,79 / 0,80; F1-N1 42,6 / 47,9 (Tabel II: 42,8) | [B] | eldele2021attention (Tabel V, VI) |
| LIT-08 | Uji ulang oleh AttnSleep, SC-78 | DeepSleepNet 71,8 / 0,70 / 45,0; SeqSleepNet (3 *epoch*) 76,3 / 0,76 / 46,0 | [B] | eldele2021attention (Tabel V, VI) |
| LIT-08b | Uji ulang oleh AttnSleep, SC-20 | SeqSleepNet 78,0 / 0,79 / 43,8 | [B] | eldele2021attention (Tabel VI) |
| LIT-09 | MMASleepNet SC-78 / SC-20 | 77,60 / 0,761 / 49,05; 82,65 / 0,826 / 54,75 | [B] | zheng2022mmasleepnet (Tabel 3) |
| LIT-09b | SalientSleepNet diuji ulang MMASleepNet, SC-78 / SC-20 | 76,51 / 0,759 / 50,52; 80,58 / 0,810 / 49,86 | [B] | zheng2022mmasleepnet (Tabel 3) |
| LIT-09d | AttnSleep diuji ulang MMASleepNet, SC-78 (10-*fold*) | 73,80 / 0,738 / 36,98 (vs laporan sendiri 75,1 / 0,74 / 42,0) | [B] | zheng2022mmasleepnet (Tabel 3) |
| LIT-09e | AttnSleep diuji ulang MMASleepNet, SC-20 | MF1 71,35; κ 0,7143; F1-N1 32,70 (vs laporan sendiri 78,1; selisih hampir 7 poin) | [B] | zheng2022mmasleepnet (Tabel 3); dipakai di Diskusi (Tahap 4, R2-10) |
| LIT-09c | SalientSleepNet laporan sendiri, SC-78 / SC-20 (20-*fold*, Fpz-Cz + EOG) | MF1 79,5 / 83,0; F1-N1 54,2 / 56,2; κ tidak dilaporkan; 0,9 juta parameter | [B] | jia2021salientsleepnet (Tabel 1) |
| LIT-10 | DeepSleepNet SC-20 (Fpz-Cz / Pz-Oz) | MF1 76,9 / 73,1; κ 0,76; F1-N1 46,6 | [B] | supratak2017deepsleepnet (Tabel IV) |
| LIT-10b | TinySleepNet SC-78 (10-*fold*) / SC-20 (20-*fold*) | 78,1 / 0,77 / 51,0; 80,5 / 0,80 / 51,4 | [B\*] | supratak2020tinysleepnet (gambar tabel repositori penulis) |
| LIT-10c | EEGSNet SC-78 (20 kelompok per subjek) / SC-20 (LOSO) | 77,26 / 0,77 / 50,03; 81,57 / 0,82 / 52,41; titik henti dipilih dengan data uji | [B] | li2022deep (Tabel 8, 9; Bag. 2.5) |
| LIT-10d | XSleepNet2 SC-78 (10-*fold*, ±30 menit) | EEG + EOG 78,7 / 0,778; EEG saja 77,9 / 0,778; F1-N1 tidak terbaca | [B] | phan2022xsleepnet (Tabel 2) |
| LIT-10e | SleepTransformer SC-78 (10-*fold*, Fpz-Cz) | 74,3 / 0,743 / 40,4; dengan pralatih SHHS 78,8 / 0,789 / 48,5 | [B] | phan2022sleeptransformer (Tabel I) |
| LIT-10f | CMT SC-78 (5-*fold*, Fpz-Cz + EOG) | 79,4 / 0,785 / 54,3; *epoch* tunggal 74,7 / 0,736 / 45,3 | [B] | pradeepkumar2024toward (Tabel I, III) |
| LIT-11 | Kebocoran di literatur | CV per rekaman galat 2% vs per subjek 7–9% (27% pada 2 subjek); 28 dari 62 studi memakai CV per rekaman (data aktivitas ponsel) | [B] | saeb2017need (Gambar 2, 5) |
| LIT-11b | Taksonomi kebocoran | 8 jenis; L3.2 nonindependensi latih-uji; 294 makalah di 17 bidang | [B] | kapoor2023leakage (Gambar 1) |
| LIT-11c | Angka per *epoch* vs per subjek di satu makalah | EEGSNet EDF-8 per *epoch* MF1 87,78 vs SC-78 per subjek 77,26 (himpunan data berbeda) | [B] | li2022deep (Tabel 7, 9) |
| LIT-12 | Plante dkk. 2015 (temazepam 15 mg, 18 dewasa sehat 18–29 tahun, *open-label*) | N1 12,6 → 8,3%; N2 61,2 → 64,3%; N3 10,2 → 11,8%; REM 16,0 → 15,6% (semua tidak bermakna); daya 10,33–13,83 Hz naik; durasi *spindle* 0,89 → 0,98 detik | [B] | plante2015effects (Tabel 1, 2; Gambar 1) |
| LIT-12b | Plante dkk. 2016 | SWA 1–4,5 Hz 21,2 → 17,2 µV²/Hz, *p* = 0,002 | [B] | plante2016effects (Tabel 1) |
| LIT-13 | Generalisasi lintas data | U-Sleep F1 rerata 0,73–0,82 pada 8 kohort *hold-out*; transfer MASS → ST plasebo MF1 73,0 (langsung), 74,5 (dari nol), 76,2 (*finetuning*) | [B] | perslev2021usleep (Tabel 2); phan2021towards (Tabel IV) |
| LIT-14 | Multimodal di literatur | 25% dari 36 studi memakai campuran sinyal (pernyataan penulis) | [B] | loh2020automated (Bag. 6.3) |
| LIT-15 | *Focal loss* pada Sleep-EDF | Duan dkk.: ACC 87,5, κ 0,83; *recall* N1 28,9% | [B] | duan2021novel (Tabel 4; teks) |
| LIT-16 | Angka tinggi dari protokol longgar | Zhao dkk.: ACC rerata 89,91 (terbaik 94,15), 9 subjek latih, tanpa validasi silang | [B] | zhao2022deep (Tabel 4) |

## 11. Pencocokan Lampiran B runbook dan CATATAN Bab 11

Setiap kalimat klaim di Lampiran B dan tabel Bab 11 CATATAN dicocokkan dengan ID di atas.

| No. | Klaim | Hasil | ID |
|---|---|---|---|
| B1 | SC-78 78,0 ± 0,6 vs 76,5; κ 0,774 vs 0,739; +1,06 [−0,26; 2,29]; 48/78; *p* = 0,005 | Cocok | E-02, B-05, E-05 |
| B2 | SC-20 +0,64; 12/20; *p* = 0,475 | Cocok | C-11 |
| B3 | Tanpa Bi-LSTM −2,34 [−3,43; −1,37]; 3/20 lebih baik; *p* Holm < 0,001; jendela 10 dan 30 ≈ 0 | Cocok (Holm 0,000738). CATATAN 2.6, 9.3, 11.1 menulis "0,001": ganti dengan "< 0,001" | A-05, A-09, A-10 |
| B4 | Fpz-Cz saja −1,75; *p* 0,044; Holm 0,352 | Cocok | A-06 |
| B5 | *Focal* vs CE −0,07 (*p* = 0,927); γ −0,44 [−1,02; 0,13], *p* 0,231; bobot +0,37, *p* 0,756 | Cocok | A-02, A-12, A-13 |
| B6 | Kebocoran 80,4 → 90,6 (+10,2); 79,2 → 86,2 (+7,0); F1-N1 54,2 → 75,4 | Cocok | L-01–L-05 |
| B7 | ST 79,0 ± 0,5, κ 0,761; 18–39: 80,4 vs 80,4; +3,17 [1,92; 4,45], 20/22, Holm < 0,001; CNN vs GBDT +1,91 [0,41; 3,68], 14/22, *p* 0,036, Holm 0,144 | Cocok. Runbook §3 dan CATATAN 10.3 menulis "0,0004" dan "0,00008": ganti dengan "< 0,001" | ST-05, ST-13, ST-18, ST-19 |
| B8 | Temazepam +2,33, Holm 0,529; F1-REM 90,0 → 85,1; F1-N3 77,1 → 84,4; sensitivitas REM 85% → 77%; REM pakar +0,3, model −1,5; N2 model +5,9 vs pakar +3,9 | Cocok. Sensitivitas REM dikonfirmasi dari gambar (rerata per *seed*) | ST-10, ST-15, ST-20, ST-21, ST-24 |
| B9 | Literatur: setara, tidak jelas unggul | Cocok, dengan koreksi: tiga model melaporkan 0,7–1,5 poin MF1 lebih tinggi (XSleepNet2, CMT, SalientSleepNet) dan F1-N1 52,7 bukan tertinggi (54,2–54,3). Kalimat "F1-N1 termasuk yang tertinggi" (runbook §3, CATATAN 3.3) dilemahkan menjadi "termasuk kelompok atas" | LIT-07–LIT-10f |
| Bab 11.1 | Seluruh baris tabel "Perjalanan angka" | Cocok, kecuali format *p* Holm "0,001" (baris tanpa Bi-LSTM) | – |
| Bab 11.2 | P1–P4 | Cocok | – |
