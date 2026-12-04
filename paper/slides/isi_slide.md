# Isi slide

## Catatan umum

- **Format:** 16:9, ukuran 1920 × 1080, templat Canva `DAHcrWMLyvQ`. Tata letak (T1–T10) mengikuti halaman templat; lihat `alur.md` §4.
- **Judul:** setiap slide memakai judul besar berhuruf kapital (kata kunci pendek) dan **subjudul berupa kalimat pesan**.
- **Teks:** isi minimal 20 pt. Angka mengikuti format Indonesia (koma desimal).
- **Visual:** semua visual ada di `aset/` dalam format PNG 300 dpi, berhuruf Arial, dengan palet Okabe-Ito yang ramah buta warna.
- **Logo:** sudut kanan atas memuat "Kelompok 8 · IF542-F", menggantikan logo Northline.

---

## Slide utama

### S1 · Judul (T1) · P1

- **Judul besar:** KLASIFIKASI TAHAP TIDUR OTOMATIS
- **Subjudul:** CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded
- **Kiri bawah:** Kelompok 8: Jap Feodrian Calvin · Alya Virgia Aurelline · Rio Hawari Putra Hakim
- **Kanan bawah:** (IF542-F) *Deep Learning*, Informatika UMN · Dosen pengampu: Ajie Kusuma Wardhana, S.Kom., M.Eng.

### S2 · Masalah (T3, tiga angka besar) · P1

- **Judul:** PAKAR PUN TIDAK SELALU SEPAKAT
- **Subjudul:** Menilai tahap tidur secara manual itu mahal, dan pakar hanya sepakat 82,6%
- **Angka besar:**
  - **82,6%** kesepakatan dengan skor mayoritas, lebih dari 2.500 penilai
  - **63,0%** kesepakatan untuk tahap N1, yang tersulit
  - **0,24** κ antarpakar untuk N1 (meta-analisis)
- **Catatan kaki:** Rosenberg & Van Hout, 2013; Lee dkk., 2022

### S3 · Data (T2) · P1

- **Judul:** SATU DATA, TIGA KELOMPOK
- **Subjudul:** Satu basis data publik, tiga kelompok subjek, dan tiga sinyal
- **Paragraf:** PhysioNet Sleep-EDF Expanded, dengan EEG Fpz-Cz dan Pz-Oz, EOG horizontal, serta EMG dagu. Setiap *epoch* 30 detik diberi satu label: W, N1, N2, N3, atau REM.
- **Visual:** `aset/s4_sinyal.png` (satu *epoch* N2 vs REM; perhatikan EMG yang hampir datar saat REM)
- **Butir:**
  - **01 Sleep Cassette (SC):** 78 subjek, 153 rekaman, usia 25–101 tahun, untuk evaluasi utama. SC-20 adalah 20 subjek pertama (25–34 tahun), dipakai untuk ablasi dan kebocoran.
  - **02 Sleep Telemetry (ST):** 22 subjek, 44 malam (plasebo dan temazepam), dari perangkat lain. Data ini **tidak pernah dipakai untuk melatih**.

### S4 · Pertanyaan (T7, empat langkah) · P1

- **Judul:** EMPAT PERTANYAAN
- **Subjudul:** Empat pertanyaan yang belum dijawab literatur
- **Kotak (foto diganti ikon atau dihapus):**
  - **01 Lebih baik?** Apakah model mengungguli *baseline* fitur buatan tangan, dinilai per subjek?
  - **02 Apa yang penting?** Konteks waktu, *loss*, bobot kelas, atau jumlah sinyal?
  - **03 Seberapa bocor?** Berapa poin palsu yang muncul bila data dibagi per *epoch*?
  - **04 Tahan?** Apakah model tetap akurat di perangkat lain dan di bawah obat tidur?

### S5 · *Pre-processing* (T5) · P1

- **Judul:** DARI REKAMAN KE *EPOCH*
- **Subjudul:** Dari rekaman sekitar 22 jam ke *epoch* 30 detik yang bersih
- **Butir:**
  - Label R&K diubah ke AASM (N3 + N4 → N3)
  - *Trimming* ±30 menit di sekitar tidur, sehingga porsi Wake turun dari 68,8% ke 33,7%
  - Filter 0,3–35 Hz dan *robust scaling* per rekaman
  - Pemeriksaan mutu, sisanya 195.469 *epoch* berlabel di SC-78
- **Visual:** `aset/g1_pipeline.png` (lebar penuh di bawah) dan `aset/g3_distribusi_kelas.png` (kecil, kanan)

### S6 · Model (T4) · P2

- **Judul:** MODEL
- **Subjudul:** CNN multi-cabang untuk setiap sinyal, dan Bi-LSTM untuk membaca konteks 10 menit
- **Visual utama:** `aset/g2_arsitektur.png`
- **Teks:**
  - Tiga cabang CNN (EEG dan EOG dua skala, EMG). Bi-LSTM membaca 20 *epoch* berurutan. Total 1.089.477 parameter, 69,6% di antaranya pada Bi-LSTM.
  - **Pembanding:** *baseline* GBDT dengan 33 fitur buatan tangan per *epoch*, ditambah ±2 *epoch* tetangga (165 kolom).

### S7 · Evaluasi (T8, tiga butir) · P2

- **Judul:** EVALUASI YANG JUJUR
- **Subjudul:** Semua hasil dinilai per subjek, tanpa kebocoran
- **Butir:**
  - **Validasi silang per subjek:** 10 *fold* di SC-78 dan 20 *fold* di SC-20. Subjek validasi terpisah dipakai untuk penghentian dini.
  - **Tiga *seed*** untuk setiap konfigurasi, dengan pembagian *fold* yang sama.
  - **Uji per subjek:** IK 95% *bootstrap* (10.000 ulangan), uji Wilcoxon, dan koreksi Holm.
- **Visual:** `aset/s5_fold.png` (skema satu *fold* SC-78: setiap kotak adalah satu subjek, dibagi menjadi latih, validasi, dan uji)

### S8 · Skala (T3, empat angka) · P2

- **Judul:** SKALA EKSPERIMEN
- **Subjudul:** Semua angka di slide lain berasal dari eksperimen sebesar ini
- **Angka besar:**
  - **237.874** *epoch* berlabel dinilai, dari 100 subjek
  - **787** model dilatih (656 *deep learning* + 131 GBDT)
  - **31** perbandingan berpasangan per subjek
  - **≈ 20** jam GPU (RTX 3050 6 GB)

### S9 · Hasil utama (T5) · P2

- **Judul:** HASIL UTAMA: SC-78
- **Subjudul:** Di 78 subjek, model lebih baik pada 48 subjek
- **Butir:**
  - *Macro-F1* 78,0 ± 0,6 vs 76,5; κ 0,774 vs 0,739
  - Lebih baik pada 48 dari 78 subjek (Wilcoxon, *p* = 0,005)
  - Rerata selisih per subjek +1,06 [−0,26; 2,29], **belum terbukti**
  - Penyebabnya beberapa kegagalan besar, misalnya subjek 36 yang turun dari 67,1 ke 42,1
- **Visual:** `aset/g5_per_subjek_sc78.png`

### S10 · Literatur (T6, tabel) · P2

- **Judul:** POSISI TERHADAP LITERATUR
- **Subjudul:** Setara dengan model terbitan; F1-N1 termasuk kelompok atas
- **Tabel** (SC-78, validasi per subjek):

  | Model | *Macro-F1* | F1-N1 |
  |---|---|---|
  | SleepTransformer | 74,3 | 40,4 |
  | AttnSleep | 75,1 | 42,0 |
  | *Baseline* GBDT (kami) | 76,5 | 51,0 |
  | MMASleepNet | 77,6 | 49,05 |
  | **CNN + Bi-LSTM (kami)** | **78,0** | **52,7** |
  | XSleepNet2 | 78,7 | – |
  | CMT | 79,4 | 54,3 |
  | SalientSleepNet | 79,5 | 54,2 |

- **Catatan kecil:** protokol dan sumber angka berbeda antarbaris; sebagian model hanya memakai EEG.

### S11 · Ablasi (T5) · P3

- **Judul:** APA YANG PENTING?
- **Subjudul:** Hanya konteks waktu yang terbukti; *focal loss* tidak membantu
- **Butir:**
  - Tanpa Bi-LSTM: −2,34 poin [−3,43; −1,37]; hanya 3 dari 20 subjek lebih baik tanpanya (*p* Holm < 0,001)
  - Jendela 10 atau 30 *epoch* sama dengan 20 (+0,01 dan −0,03)
  - *Focal loss* −0,44 (*p* = 0,231); bobot kelas +0,37 (*p* = 0,756)
  - EEG saja −1,75, tidak bermakna setelah koreksi Holm (0,352)
- **Visual:** `aset/g6_forest.png`
- **Catatan kecil:** SC-20, yaitu 20 subjek muda

### S12 · Kebocoran (T5) · P3

- **Judul:** KEBOCORAN DATA
- **Subjudul:** Pembagian acak per *epoch* menambah 10 poin palsu
- **Butir:**
  - Data (SC-20) dan model sama, hanya cara membaginya yang berbeda
  - CNN: 80,4 → 90,6 (+10,2 poin; satu *seed*)
  - GBDT: 79,2 → 86,2 (+7,0 poin)
  - Penyebabnya, *epoch* tetangga dari malam yang sama ikut masuk ke data latih dan data uji
- **Visual:** `aset/s1_kebocoran.png`

### S13 · Uji eksternal (T5) · P3

- **Judul:** UJI EKSTERNAL
- **Subjudul:** Tanpa penyetelan, model bertahan di data eksternal
- **Butir:**
  - ST: *macro-F1* 79,0 ± 0,5; κ 0,761
  - Pada usia yang sama tidak lebih rendah daripada SC (18–39 tahun: 80,4 vs 80,4)
  - EOG + EMG menambah 3,17 poin [1,92; 4,45] dibandingkan EEG saja, naik pada 20 dari 22 subjek (*p* Holm < 0,001)
  - CNN vs GBDT di ST: +1,91, tidak bermakna setelah koreksi Holm (0,144)
- **Visual:** `aset/s2_st_sinyal.png`

### S14 · Temazepam (T5) · P3

- **Judul:** EFEK OBAT TIDUR
- **Subjudul:** Di bawah temazepam, REM lebih sering terbaca sebagai N2
- **Butir:**
  - *Macro-F1* tidak turun (+2,33; *p* Holm = 0,529)
  - Sensitivitas REM turun dari 85,3% ke 76,9%
  - Porsi REM yang terbaca N2 naik pada 16 dari 22 subjek; median 5,7% → 13,5% (*p* Holm = 0,008; eksploratif)
  - Porsi REM menurut pakar tidak berubah (+0,38; *p* = 0,750)
  - **Dugaan, belum diuji:** temazepam menaikkan aktivitas *spindle* yang mirip N2
- **Visual:** `aset/s3_rem_n2.png`; matriks lengkapnya di C7

### S15 · Penutup (T8, tiga kolom) · P3

- **Judul:** KESIMPULAN
- **Subjudul:** Kesimpulan, keterbatasan, dan langkah berikutnya
- **Kolom 1 (Kesimpulan):**
  - konteks antar-*epoch* adalah kunci;
  - evaluasi per subjek wajib;
  - model bertahan di perangkat lain, tetapi obat tidur menggeser kesalahannya.
- **Kolom 2 (Keterbatasan):**
  - ablasi hanya pada 20 subjek muda;
  - tiga kegagalan besar belum diselidiki;
  - "eksternal" masih berasal dari basis data yang sama.
- **Kolom 3 (Langkah berikutnya):**
  - ablasi pada 78 subjek;
  - menyelidiki subjek yang gagal;
  - menguji dugaan *spindle* dan basis data lain.

### S16 · Terima kasih (T10) · semua

- **Judul:** TERIMA KASIH
- **Subjudul:** Pertanyaan dan diskusi
- **Baris:**
  - **Data:** PhysioNet Sleep-EDF Expanded (ODC-By 1.0)
  - **Kode:** tersedia atas permintaan
  - **Makalah:** format IEEE, 13 halaman

---

## Slide cadangan (setelah S16)

### C1 · Hiperparameter (T6)

Subjudul: Pengaturan pelatihan CNN + Bi-LSTM.

| Bagian | Nilai |
|---|---|
| Optimasi | AdamW, laju belajar 0,001, *cosine annealing*, *gradient clipping* 1,0 |
| Regularisasi | *dropout* 0,3 |
| Penghentian dini | MF1 validasi, kesabaran 6, maksimal 30 putaran latih |
| *Batch* | 32 jendela × 20 *epoch* |
| *Loss* | *cross-entropy* tanpa bobot (dipilih dari validasi SC-20) |

### C2 · Matriks konfusi SC-78

Visual `aset/g4_konfusi_sc78.png`. Subjudul: N1 tertukar dengan W dan N2, seperti pada pakar.

### C3 · F1 per kelas SC-78 (T6)

| Kelas | W | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| CNN | 93,2 | 52,7 | 85,0 | 73,7 | 85,6 |
| GBDT | 91,8 | 51,0 | 81,5 | 74,6 | 83,5 |

Subjudul: N3 hampir sama karena GBDT memakai bobot kelas. Keterangan: F1 per kelas (%) pada SC-78.

### C4 · Desain 2×2 *loss* (T6)

| | Tanpa bobot | Dengan bobot |
|---|---|---|
| CE (γ = 0) | 80,1 | 80,7 |
| *Focal* (γ = 2) | 79,9 | 80,2 |

Subjudul: γ = 2 tidak membantu; efek bobot kelas juga tidak bermakna. Keterangan: *macro-F1* (%) pada SC-20, rerata 3 *seed*. Kontras γ: −0,44 (*p* = 0,231). Kontras bobot: +0,37 (*p* = 0,756).

### C5 · Pergantian tahap per jam (T6)

| Sumber hipnogram | Pergantian per jam |
|---|---|
| Pakar | 12,3 |
| *Baseline* GBDT | 15,1 |
| Tanpa Bi-LSTM | 19,5 |
| CNN + Bi-LSTM (20 *epoch*) | 10,6 |

Subjudul: Konteks membuat hipnogram lebih tenang. Keterangan: rerata pergantian tahap per jam pada SC-20.

### C6 · Kegagalan per subjek (T6)

| Subjek (usia) | GBDT | CNN + Bi-LSTM | Selisih |
|---|---|---|---|
| 36 (51 tahun) | 67,1 | 42,1 | −25,0 |
| 17 (31 tahun) | 69,5 | 54,1 | −15,4 |
| 25 (56 tahun) | 80,0 | 64,7 | −15,3 |

Subjudul: Tiga kegagalan besar: CNN jauh di bawah GBDT. Keterangan: *macro-F1* per subjek (%) pada SC-78. Penyebabnya belum diselidiki (langkah berikutnya).

### C7 · Matriks konfusi ST, plasebo vs temazepam

Visual `aset/g7_st_konfusi.png`.

### C8 · Daftar rujukan

Rujukan utama yang dikutip di slide: Rosenberg & Van Hout 2013; Lee dkk. 2022; Kemp dkk. 2000; Supratak dkk. 2017; Eldele dkk. 2021; Phan dkk. 2022; Zheng dkk. 2022; Pradeepkumar dkk. 2024; Jia dkk. 2021; Saeb dkk. 2017; Plante dkk. 2015.
