# Automated Sleep Stage Classification using Multimodal Hybrid Deep Learning

## Catatan Presentasi Menyeluruh (Fase 0–6)

Catatan ini merangkum seluruh proyek untuk presentasi akhir: masalah, landasan teori, tinjauan pustaka, data, setiap fase beserta notebook-nya, hasil, analisis, dan keterbatasan.

Bab 2 (landasan teori) dan Bab 3 (tinjauan pustaka dan *research gap*) disusun dari proposal kelompok, tabel *research gap* kelompok, dan peta literatur UTS AI706. Jurnal acuan utama dibaca ulang untuk memastikan angka dan klaimnya sesuai dengan sumber aslinya.

Bab 4–10 mengikuti satu fase per bab dan memuat:
- tujuan dan pertanyaan fase;
- potongan kode utama (sudah disaring, hanya yang menggambarkan proses);
- hasil berupa tabel dan grafik;
- makna, catatan jujur, dan jembatan ke fase berikutnya.

Semua angka berasal dari keluaran notebook yang sudah dijalankan. Penjelasan sel demi sel ada di `docs/belajar/01–08`, dan alasan setiap keputusan desain ada di `docs/catatan/KEPUTUSAN_DESAIN.md` (K1–K9).

**Konvensi.** *Epoch* berarti satu potongan sinyal 30 detik. Satu kali lewat seluruh data latih disebut **putaran latih**. MF1 berarti Macro-F1 dalam persen.

---

## Daftar isi

1. [Pendahuluan: masalah, data, dan cara menilai](#1-pendahuluan-masalah-data-dan-cara-menilai)
2. [Landasan teori](#2-landasan-teori)
3. [Tinjauan pustaka dan research gap](#3-tinjauan-pustaka-dan-research-gap)
4. [Fase 0 dan EDA: mengenal data](#4-fase-0-dan-eda-mengenal-data-notebook-01)
5. [Fase 1: pre-processing](#5-fase-1-pre-processing-notebook-02)
6. [Fase 2: baseline fitur manual](#6-fase-2-baseline-fitur-manual-notebook-03)
7. [Fase 3: CNN multi-cabang + Bi-LSTM pada 20 subjek](#7-fase-3-cnn-multi-cabang--bi-lstm-pada-20-subjek-notebook-04)
8. [Fase 4: benchmark 78 subjek](#8-fase-4-benchmark-78-subjek-notebook-05)
9. [Fase 5: ablasi](#9-fase-5-ablasi-notebook-06)
10. [Fase 6: uji eksternal Sleep Telemetry](#10-fase-6-uji-eksternal-sleep-telemetry-notebook-07-dan-08)
11. [Sintesis: jawaban pertanyaan penelitian](#11-sintesis-jawaban-pertanyaan-penelitian)
12. [Keterbatasan dan pekerjaan lanjutan](#12-keterbatasan-dan-pekerjaan-lanjutan)
13. [Antisipasi pertanyaan lintas fase](#13-antisipasi-pertanyaan-lintas-fase)
14. [Lampiran](#14-lampiran)

---

## 1. Pendahuluan: masalah, data, dan cara menilai

### 1.1 Masalah

*Sleep staging* adalah pemberian label tahap tidur pada setiap 30 detik rekaman polisomnografi (PSG). Standar AASM memakai lima tahap:

| Tahap | Ciri utama | Sinyal yang paling membantu |
|---|---|---|
| Wake | Irama alfa (8–12 Hz), gerakan mata, otot aktif | EEG, EOG, EMG |
| N1 | Peralihan; theta (4–8 Hz), alfa menghilang | EEG (paling sulit) |
| N2 | *Spindle* (12–15 Hz) dan *K-complex* | EEG |
| N3 | Gelombang lambat dan tinggi (delta, 0,5–4 Hz) | EEG |
| REM | EEG mirip N1, gerakan mata cepat, otot lumpuh | EOG, EMG |

Penilaian manual oleh pakar lambat, dan kesepakatan antarpakar pun terbatas: 82,6% secara keseluruhan dan hanya 63,0% untuk N1 (Rosenberg & Van Hout, 2013; lihat 2.3). Proyek ini membangun model yang memberi label otomatis dari tiga jenis sinyal sekaligus (multimodal), memakai gabungan CNN dan Bi-LSTM (hibrida).

### 1.2 Pertanyaan penelitian

| Kode | Pertanyaan | Dijawab di |
|---|---|---|
| P1 | Apakah CNN multi-cabang + Bi-LSTM lebih baik daripada *baseline* fitur manual, bila dinilai per subjek yang belum pernah dilihat? | Fase 2–4 |
| P2 | Komponen mana yang benar-benar berperan: konteks waktu, jenis *loss*, bobot kelas, atau jumlah sinyal? | Fase 5 |
| P3 | Seberapa besar skor menggelembung bila data dibagi dengan cara yang bocor? | Fase 2 dan 5 |
| P4 | Apakah model tetap akurat pada data dari perangkat lain dan di bawah pengaruh obat tidur? | Fase 6 |

### 1.3 Data: PhysioNet Sleep-EDF Expanded

| Kelompok | Rekaman | Subjek | Peran dalam proyek |
|---|---|---|---|
| **Sleep Cassette (SC-78)** | 153 | 78 (25–101 tahun) | Data utama: pelatihan dan validasi silang |
| SC-20 | 39 | 20 (25–34 tahun) | Bagian SC untuk percobaan cepat (Fase 3 dan 5) |
| **Sleep Telemetry (ST)** | 44 | 22 (18–79 tahun) | Uji eksternal saja; separuh malam dengan temazepam |

Sinyal yang dipakai per *epoch*:

| Sinyal | Frekuensi | Sampel per *epoch* | Gunanya |
|---|---|---|---|
| EEG Fpz-Cz dan Pz-Oz | 100 Hz | 2 × 3.000 | Gelombang otak |
| EOG horizontal | 100 Hz | 3.000 | Gerakan mata |
| EMG dagu | 1 Hz (*envelope*) | 30 | Tegangan otot |

### 1.4 Cara menilai

- **Metrik utama: Macro-F1.** Rerata F1 kelima tahap dengan bobot sama. Akurasi menyesatkan karena kelas tidak seimbang (N3 hanya 6,7%).
- **Cohen's κ:** kesepakatan dengan pakar setelah dikoreksi kebetulan.
- **Validasi per subjek.** Satu orang tidak pernah muncul di data latih dan data uji sekaligus.
- **Uji berpasangan per subjek.** Kedua model dinilai pada orang yang sama, lalu selisihnya dirangkum dengan interval *bootstrap* 95% dan uji Wilcoxon. Bila ada beberapa perbandingan sekaligus, *p* dikoreksi dengan metode Holm.
- **Tiga *seed*** untuk setiap model *deep learning*, dilaporkan rerata ± simpangan baku.

### 1.5 Peta fase

```
Fase 0   Fase 1            Fase 2      Fase 3            Fase 4         Fase 5     Fase 6
EDA  ──► Pre-processing ──► Baseline ──► CNN + Bi-LSTM ──► Benchmark ──► Ablasi ──► Uji eksternal
(01)     (02)               (03)        SC-20 (04)        SC-78 (05)    SC-20 (06) ST (07, 08)
memahami mengubah data      pembanding  model utama       patokan utama komponen   generalisasi
```

| Fase | Notebook | Pertanyaan fase | Jawaban singkat |
|---|---|---|---|
| 0 / EDA | 01 | Seperti apa datanya? | SC hampir sehari penuh, Wake 68,8%; tidur berubah menurut usia |
| 1 | 02 | Bagaimana sinyal mentah dijadikan data siap latih? | 195.469 *epoch* berlabel, 153 berkas, diverifikasi |
| 2 | 03 | Seberapa jauh fitur manual bisa melangkah? | MF1 79,2 (SC-20) dan 76,5 (SC-78) |
| 3 | 04 | Apakah model DL lebih baik pada 20 subjek? | 80,1; belum terbukti per subjek |
| 4 | 05 | Apakah keunggulan bertahan pada 78 subjek? | 78,0 vs 76,5; lebih baik pada 48 dari 78 subjek |
| 5 | 06 | Komponen mana yang berperan? | Hanya konteks waktu yang terbukti |
| 6 | 07–08 | Apakah model bertahan di data eksternal? | Ya: MF1 79,0; obat menggeser kesalahan REM → N2 |

### 1.6 Perubahan dari rancangan awal

Rancangan awal (Ref-1) menetapkan *focal loss* sebagai *loss* utama. Fase 3 dan 5 menunjukkan *focal loss* tidak lebih baik daripada *cross-entropy* biasa, sehingga model akhir memakai **cross-entropy tanpa bobot kelas**. Perubahan lain dari Ref-1 (penanganan *epoch* tanpa label, transformasi EMG, dua kanal EEG) dicatat di K1, K2, dan K4.

---

## 2. Landasan teori

Bab ini mengumpulkan teori yang mendasari setiap keputusan proyek. Bahannya diambil dari proposal kelompok, peta literatur UTS AI706 (*Literature Review Map*), tabel *research gap* kelompok, dan jurnal acuan yang dibaca ulang untuk catatan ini. Setiap subbab ditutup dengan kaitan langsung ke proyek.

### 2.1 Fisiologi tidur dan standar penilaian

**Dua keadaan, lima tahap.** Tidur terdiri atas tidur NREM (N1, N2, N3) dan tidur REM. Sepanjang malam, tahap-tahap ini membentuk siklus berulang sekitar 90–120 menit, kira-kira 4–6 kali dalam satu malam. Pola dalam satu siklus kurang lebih Wake → N1 → N2 → N3 → N2 → REM:
- **Awal malam:** N3 dominan dan REM singkat.
- **Menjelang pagi:** N3 menyusut, sedangkan REM memanjang.

**Ciri tiap tahap.**

| Tahap | Ciri EEG | Ciri EOG | Ciri EMG dagu | Porsi tipikal |
|---|---|---|---|---|
| Wake | Alfa 8–12 Hz (terutama di belakang kepala saat mata terpejam); beta saat aktif | Kedipan, gerakan mata cepat saat terjaga | Tinggi | Bervariasi |
| N1 | Alfa menghilang, aktivitas campuran amplitudo rendah dominan theta 4–8 Hz; *vertex sharp waves* | Gerakan mata lambat bergulir (*slow eye movements*) | Lebih rendah daripada Wake | 5–10% |
| N2 | *Sleep spindle* (sekitar 11–16 Hz, ≥ 0,5 detik) dan *K-complex* | Umumnya tenang | Rendah | Sekitar 50% |
| N3 | Gelombang lambat 0,5–2 Hz beramplitudo > 75 µV, menempati > 20% *epoch* | Tenang (gelombang lambat bisa terbawa ke kanal EOG) | Rendah | 10–20% |
| REM | Amplitudo rendah, frekuensi campuran (mirip N1); gelombang gigi gergaji | **Gerakan mata cepat** | **Paling rendah (atonia)** | Sekitar 15–25% |

**Koreksi kecil terhadap proposal.** Proposal menulis "REM: gelombang beta". Menurut aturan penilaian, EEG REM berciri amplitudo rendah dengan frekuensi campuran, mirip N1 dan bisa menyerupai Wake. Karena itu **EEG saja tidak cukup untuk mengenali REM**. Penentunya EOG (gerakan mata cepat) dan EMG (otot lumpuh). Hal ini terbukti di proyek: tanpa EOG dan EMG, F1-REM di ST turun 7,8 poin (Fase 6).

**Dua standar penilaian.**

| | Rechtschaffen & Kales (1968) | AASM (2007, diperbarui berkala) |
|---|---|---|
| Tahap tidur dalam | Tahap 3 dan tahap 4 terpisah | Digabung menjadi N3 |
| *Movement time* | Tahap tersendiri | Dihapus |
| Kanal acuan | C4-A1 / C3-A2 | Frontal, sentral, oksipital |

Sleep-EDF dinilai dengan R&K (1968) oleh teknisi terlatih, memakai kanal Fpz-Cz/Pz-Oz sebagai pengganti C4-A1 (van Sweden dkk., 1990). Proyek ini memetakan label ke lima kelas AASM, yaitu tahap 3 + 4 → N3. *Movement time* dan *epoch* tak dinilai diberi label −1 (K1).

**Aturan penilaian memakai konteks.** Pakar tidak menilai satu *epoch* secara terisolasi. Contohnya, *epoch* tanpa *spindle* atau *K-complex* tetap dinilai N2 bila didahului N2 dan tidak ada *arousal* di antaranya. Aturan semacam ini adalah dasar teoretis mengapa model perlu membaca *epoch* tetangga (Bi-LSTM). Ablasi Fase 5 membuktikannya: tanpa konteks, MF1 turun 2,3 poin.

**Kaitan dengan proyek.** Cabang model mengikuti fisiologi ini:
- EEG untuk alfa, *spindle*, dan gelombang lambat;
- EOG untuk gerakan mata;
- EMG untuk atonia.

Usia juga mengubah komposisi tidur (Ohayon dkk., 2004): N3 menyusut dan tidur makin terputus. Hal ini terlihat di data SC, dengan N3 13,5% pada usia 25–39 tahun dan 2,8% pada usia 80 tahun ke atas.

### 2.2 Polisomnografi dan sinyal Sleep-EDF

**Polisomnografi (PSG)** merekam beberapa sinyal fisiologis secara bersamaan sepanjang malam. Sleep-EDF menyimpan setiap malam sebagai dua berkas:
- `*-PSG.edf`: sinyal;
- `*-Hypnogram.edf`: anotasi pakar berupa rentang waktu dan tahapnya.

**Dua studi dalam Sleep-EDF** (menurut halaman PhysioNet):

| | Sleep Cassette (SC) | Sleep Telemetry (ST) |
|---|---|---|
| Tujuan studi | Pengaruh usia pada tidur, 1987–1991 | Pengaruh temazepam pada tidur, 1994 |
| Subjek | Sehat, 25–101 tahun, tanpa obat tidur | 22 subjek dengan sedikit kesulitan memulai tidur, selain itu sehat |
| Tempat | Rumah, perekam kaset mirip *Walkman*, sekitar 20 jam | Rumah sakit, telemetri, sekitar 9 jam |
| EMG dagu | *Envelope* (HP, penyearahan, LP) dalam µV rms, 1 Hz | Sinyal 100 Hz |
| EEG dan EOG | 100 Hz | 100 Hz |

Proposal menyebut subjek ST "pasien insomnia". Halaman PhysioNet lebih hati-hati: subjek "mengalami sedikit kesulitan memulai tidur, tetapi selain itu sehat". Dosis temazepam tidak dinyatakan di halaman tersebut.

**Frekuensi sampel dan Nyquist.** Agar sinyal tidak terdistorsi (*aliasing*), frekuensi sampel harus memenuhi *f*ₛ ≥ 2 · *f*ₘₐₓ. Informasi tahap tidur pada EEG berada di bawah sekitar 35 Hz, sehingga *f*ₛ minimal 70 Hz. Rekaman 100 Hz memenuhi syarat ini, dengan batas Nyquist 50 Hz.

**Kaitan dengan proyek.**
1. Batas Nyquist 50 Hz menjadi alasan tiruan *envelope* EMG ST hanya bisa memakai pita 16–50 Hz (Fase 6).
2. Rantai olahan EMG SC tercatat di *header* EDF sebagai "HP:16Hz Rectification LP:0.7Hz". Rantai inilah yang ditiru di notebook 07.
3. EMG SC tetap 30 nilai per *epoch*. Rencana awal untuk *upsampling* ke 100 Hz yang sempat tertulis di proposal tidak dipakai, sehingga cabang EMG dibuat kecil.

### 2.3 Kesepakatan antarpakar: plafon yang realistis

Program reliabilitas AASM (Rosenberg & Van Hout, 2013) melibatkan lebih dari 2.500 penilai yang menilai 9 potongan rekaman (1.800 *epoch*, lebih dari 3,2 juta keputusan).

| Ukuran | Kesepakatan dengan skor mayoritas |
|---|---|
| Keseluruhan | **82,6%** |
| Wake | 84,1% |
| N1 | **63,0%** (terendah) |
| N3 | 67,4% |
| REM | Tertinggi; N2 dan W mendekati |

Pola ketidaksepakatan pakar:
- N1 paling sering dinilai N2 (21,7%) atau W (10,9%).
- N3 hampir selalu dinilai N2 (32,3%).
- Hanya 12% rentetan N1 yang panjangnya 3 *epoch* atau lebih, sehingga N1 singkat dan sulit dinilai.

**Kaitan dengan proyek.**
1. **Kesalahan model meniru kesalahan pakar.** N1 tertukar dengan N2, W, dan REM; N3 tertukar dengan N2 (Fase 2–4). Ini batas yang melekat pada label, bukan semata kelemahan model.
2. **F1-N1 model (52,7 di SC-78, 55,9 di ST) mendekati plafon pakar.** Perbandingan ini tidak setara, karena kesepakatan pakar bukan F1. Namun keduanya menunjukkan bahwa N1 sulit bagi siapa pun.
3. **κ 0,774 tergolong kesepakatan "substansial"** menurut skala Landis & Koch (1977).

### 2.4 Pemrosesan sinyal

**Filter Butterworth fase-nol.** Butterworth memiliki respons datar di pita lolos. Menjalankannya maju lalu mundur (`sosfiltfilt`) memberi dua hal:
- tidak ada pergeseran fase, sehingga *K-complex* tetap berada di *epoch* yang benar;
- penguatan menjadi kuadrat respons tunggal, sehingga −3 dB di frekuensi potong menjadi **−6 dB**. Inilah angka −6,0 dB pada 0,3 dan 35 Hz di notebook 02.

**Spektrum Welch.** Sinyal dipotong menjadi segmen 4 detik yang tumpang tindih 50%, lalu periodogram setiap segmen dirata-ratakan. Resolusi frekuensinya 1/4 detik = 0,25 Hz. Daya pita adalah luas di bawah spektrum pada rentang pita itu. Daya relatif adalah daya pita dibagi daya total, sehingga tidak bergantung pada skala rekaman.

**Parameter Hjorth** (Hjorth, 1970):
- *activity* = var(*x*);
- *mobility* = √(var(*x*′) / var(*x*)), perkiraan frekuensi rata-rata;
- *complexity* = *mobility*(*x*′) / *mobility*(*x*), ukuran seberapa berubah-ubah frekuensinya.

**Normalisasi *robust*.** *z* = (*x* − median) / IQR, lalu dibatasi ±20. Median dan IQR tidak terpengaruh beberapa artefak besar, sedangkan rerata dan simpangan baku terpengaruh.

**`arcsinh`.** arcsinh(*x*) = ln(*x* + √(*x*² + 1)). Fungsi ini hampir linear di dekat nol dan menyerupai ln(2*x*) untuk nilai besar, tetapi tetap terdefinisi untuk nilai negatif. Karena itu `arcsinh` cocok untuk EMG SC, yang 4,2% nilainya negatif (K4).

### 2.5 1D-CNN: ekstraksi ciri dalam satu *epoch*

**Konvolusi 1D.** Satu filter dengan bobot *w* sepanjang *k* sampel digeser sepanjang sinyal dengan langkah *s*:

*y*[*t*] = *b* + Σⱼ *w*[*j*] · *x*[*t*·*s* + *j*],  *j* = 0 … *k* − 1

Setiap filter menjadi "stensil pola" yang dipelajari dari data. Nilai keluarannya tinggi ketika potongan sinyal mirip dengan pola filter.

**Mengapa dua ukuran kernel.** DeepSleepNet (Supratak dkk., 2017) memakai dua jalur:
- kernel kecil *F*ₛ/2 untuk detail waktu (kapan pola muncul);
- kernel besar 4·*F*ₛ untuk detail frekuensi.

Pada 100 Hz, kedua jalur itu menjadi kernel 50 dan 400 sampel:

| Jalur | Panjang kernel | Yang muat di dalamnya |
|---|---|---|
| Pendek | 0,5 detik | Sekitar 6 siklus *spindle* 12 Hz, 4–6 siklus alfa |
| Panjang | 4 detik | Satu siklus utuh gelombang 0,25 Hz, beberapa siklus delta |

Model proyek memakai rancangan yang sama untuk EEG dan EOG. EMG hanya 30 nilai per *epoch*, jadi cabangnya cukup dua konvolusi kecil.

**Komponen lain.**
- *Batch normalization* untuk menstabilkan skala aktivasi.
- *Max pooling* untuk merangkum dan memperpendek sinyal.
- *Global average pooling* yang mengubah peta ciri menjadi satu vektor per *epoch*, tanpa memedulikan posisi pola.
- *Dropout* 0,3 untuk mengurangi hafalan.

**Mengapa sinyal 1D mentah, bukan spektrogram 2D.**

| Pendekatan | Contoh | Kelebihan | Kekurangan |
|---|---|---|---|
| Fitur manual + ML klasik | Satapathy dkk. 2024; *baseline* proyek | Bisa ditafsirkan, cepat | Ciri ditentukan peneliti; konteks terbatas |
| Spektrogram 2D + 2D-CNN | EEGSNet (Li dkk. 2022), SeqSleepNet | Representasi waktu-frekuensi eksplisit | Langkah transformasi tambahan; resolusi waktu dibatasi jendela STFT |
| Dekomposisi (wavelet, VMD, HHT) + DL | Zhao dkk. 2022; Zhu dkk. 2025; Duan dkk. 2021 | Menyaring derau | Komputasi dan hiperparameter dekomposisi tambahan |
| Transformer murni | TSEDSleepNet (Zhang dkk. 2024) | Konteks jangka panjang | Lebih banyak parameter dan data |
| **1D mentah + CNN multi-cabang + Bi-LSTM** | DeepSleepNet; **proyek ini** | *End-to-end*, resolusi 100 Hz utuh, multimodal | Ciri kurang mudah ditafsirkan |

**Mengapa multi-cabang.** EEG, EOG, dan EMG berbeda dalam amplitudo, frekuensi, dan panjang sampel: 3.000 untuk EEG dan EOG, 30 untuk EMG. Cabang terpisah membiarkan setiap sinyal punya filter sendiri sebelum digabung (*late fusion*). Ini juga memungkinkan ablasi dengan mematikan satu cabang (Fase 5 dan 6).

### 2.6 LSTM dan Bi-LSTM: konteks antar-*epoch*

**LSTM** (Hochreiter & Schmidhuber, 1997) menyimpan memori sel *c*ₜ yang diatur oleh tiga gerbang:

```
fₜ = σ(W_f·[hₜ₋₁, xₜ] + b_f)          gerbang lupa
iₜ = σ(W_i·[hₜ₋₁, xₜ] + b_i)          gerbang masuk
c̃ₜ = tanh(W_c·[hₜ₋₁, xₜ] + b_c)       kandidat memori
cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ c̃ₜ               memori baru
oₜ = σ(W_o·[hₜ₋₁, xₜ] + b_o)          gerbang keluar
hₜ = oₜ ⊙ tanh(cₜ)                    keluaran
```

**Bi-LSTM** (Schuster & Paliwal, 1997) menjalankan dua LSTM, satu maju dan satu mundur, lalu menggabungkan keluarannya: *h*ₜ = [*h*ₜ⁽→⁾ ; *h*ₜ⁽←⁾]. Dengan begitu, tebakan untuk *epoch t* memakai *epoch* sebelum **dan** sesudahnya. Contoh: bila *epoch t* − 1 dan *t* + 1 sama-sama N2, kemungkinan besar *epoch t* juga N2, walaupun *spindle*-nya tidak terlihat.

**Hitungan parameter Bi-LSTM proyek.** Satu arah, satu lapis LSTM PyTorch punya 4·*h*·(*d* + *h* + 2) parameter (*d* = dimensi masukan, *h* = unit; "+2" karena ada dua vektor bias):

| Lapis | *d* | Per arah | Dua arah |
|---|---|---|---|
| 1 | 224 | 4·128·(224 + 128 + 2) = 181.248 | 362.496 |
| 2 | 256 | 4·128·(256 + 128 + 2) = 197.632 | 395.264 |
| **Total** | | | **757.760** |

Hasil ini sama persis dengan tabel parameter di Fase 3: sekitar 70% parameter model berada di Bi-LSTM.

**Paradigma *sequence-to-sequence*.** Model membaca 20 *epoch* sekaligus dan memberi 20 tebakan (*many-to-many*), mengikuti kerangka SeqSleepNet (Phan dkk., 2019). Tinjauan Phan & Mikkelsen (2022) mencatat bahwa kebanyakan sistem memakai CNN untuk merangkum *epoch* dan RNN untuk membaca urutan, persis pola proyek ini. Pembanding yang lebih baru mengganti RNN dengan *attention* (AttnSleep) atau Transformer (TSEDSleepNet).

**Kaitan dengan proyek.** Ini satu-satunya komponen yang terbukti di ablasi:
- tanpa Bi-LSTM, MF1 −2,34 (*p* Holm 0,001);
- hipnogram berganti tahap 19,5 kali per jam, dibandingkan 12,3 menurut pakar.

### 2.7 Fungsi *loss* dan ketimpangan kelas

**Cross-entropy (CE).** Untuk satu *epoch* dengan kelas benar *y* dan peluang tebakan *p*ₜ, CE = −log *p*ₜ.

**CE berbobot.** CE = −α_y · log *p*ₜ. Pembobotan yang setara dengan menggeser prior kelas memindahkan ambang keputusan ke arah kelas berbobot besar. Akibatnya sensitivitas kelas itu naik, tetapi *precision*-nya turun.

**Focal loss** (Lin dkk., 2017): FL = −α_y · (1 − *p*ₜ)^γ · log *p*ₜ. Faktor (1 − *p*ₜ)^γ mengecilkan *loss* *epoch* yang sudah mudah:

| *p*ₜ | (1 − *p*ₜ)² pada γ = 2 | Sisa *loss* dibanding CE |
|---|---|---|
| 0,9 (mudah) | 0,01 | 1% |
| 0,5 | 0,25 | 25% |
| 0,2 (sulit) | 0,64 | 64% |

**Bobot kelas di literatur.**

| Studi | Cara menangani ketimpangan |
|---|---|
| DeepSleepNet | *Oversampling* saat pra-latih |
| AttnSleep | CE berbobot *w*ₖ = µₖ · max(1, log(µₖ·*M*/*M*ₖ)); bobot tertinggi untuk N1, terendah untuk N3 |
| MMASleepNet | CE berbobot |
| CoSleepNet, Duan dkk. | *Focal loss* |
| Proyek ini | Bobot ∝ 1/√frekuensi, dinormalkan rerata 1; diuji dalam desain 2×2 |

**Mengapa *focal loss* tidak membantu di proyek ini (penjelasan teoretis, belum diuji).** *Focal loss* dirancang untuk deteksi objek, di mana puluhan ribu lokasi kandidat didominasi latar belakang yang mudah. Setelah *trimming*, ketimpangan Sleep-EDF hanya sekitar 5:1 (N2 : N3). Selain itu, kesulitan N1 bukan karena *epoch*-nya "mudah dan banyak", melainkan karena labelnya sendiri ambigu (kesepakatan pakar 63%). Menekan *epoch* mudah tidak menyelesaikan ambiguitas itu. Ini sejalan dengan hasil 2×2: efek γ = 2 −0,44 (*p* = 0,23), dan bobot kelas hanya menukar sensitivitas dengan *precision*.

### 2.8 Metrik evaluasi

| Metrik | Rumus | Catatan |
|---|---|---|
| Akurasi | Benar / semua | Menyesatkan bila kelas timpang |
| *Precision* kelas *k* | TPₖ / (TPₖ + FPₖ) | Dari semua tebakan *k*, berapa yang benar |
| *Recall* (sensitivitas) kelas *k* | TPₖ / (TPₖ + FNₖ) | Dari semua *k* sebenarnya, berapa yang tertangkap |
| F1 kelas *k* | 2·P·R / (P + R) | Rerata harmonik *precision* dan *recall* |
| **Macro-F1** | (F1_W + F1_N1 + F1_N2 + F1_N3 + F1_REM) / 5 | Setiap kelas berbobot 20% |
| **κ Cohen** | (*p*ₒ − *p*ₑ) / (1 − *p*ₑ) | *p*ₒ kesepakatan teramati, *p*ₑ kesepakatan karena kebetulan |

**Skala κ** (Landis & Koch, 1977):

| κ | Tafsiran |
|---|---|
| 0,41–0,60 | Sedang |
| 0,61–0,80 | Substansial |
| 0,81–1,00 | Hampir sempurna |

**MF1 per subjek.** MF1 per subjek dihitung hanya dari tahap yang benar-benar dimiliki subjek itu. Dengan cara ini, subjek tanpa N3 tidak otomatis mendapat F1-N3 = 0.

### 2.9 Validasi dan kebocoran data

**Masalahnya.** *Epoch* bertetangga dari malam yang sama hampir kembar, dan setiap orang punya ciri sinyal yang khas. Bila data dibagi acak per *epoch* (*record-wise*), model bisa "mengenali orangnya" atau menyalin tetangga yang hampir kembar.

**Bukti umum.** Saeb dkk. (2017) menunjukkan bahwa validasi silang per rekaman *"often massively overestimates"* akurasi. Pada data pengenalan aktivitas mereka, galat per rekaman sekitar 2%, sedangkan galat per subjek 7–27% tergantung jumlah subjek. Rekomendasinya: pakai validasi per subjek untuk model diagnosis, dan sisihkan data validasi terpisah untuk penyetelan.

**Bukti di sleep staging dan di proyek ini.**

| Sumber | Bocor (acak per *epoch*) | Benar (per subjek) | Selisih |
|---|---|---|---|
| Zhu dkk. 2020 (dua subset berbeda, tidak terkontrol) | MF1 84,5 | MF1 77,8 | Sekitar 6,7 |
| *Baseline* proyek, SC-20 | MF1 86,2 | MF1 79,2 | +7,0 |
| CNN + Bi-LSTM proyek, SC-20 | MF1 90,6 | MF1 80,4 | **+10,2** |

**Validasi bersarang.** Di setiap *fold*, sekitar 10% subjek latih disisihkan untuk penghentian dini. Tanpa itu, titik henti akan dipilih dari data uji, sehingga skornya terlalu optimistis.

### 2.10 Statistik perbandingan model

- **Berpasangan per subjek.** Variasi antarsubjek (MF1 per subjek sekitar 40–93) jauh lebih besar daripada selisih antar-model (1–2 poin). Membandingkan kedua model pada orang yang sama menghapus variasi itu.
- **Interval *bootstrap* 95%** (Efron, 1979). Subjek diambil ulang secara acak dengan pengembalian sebanyak 10.000 kali. Rerata selisih dihitung setiap kali, lalu persentil 2,5 dan 97,5 menjadi batas interval. Bila interval tidak mencakup nol, rerata selisih terbukti tidak nol.
- **Uji Wilcoxon bertanda** (Wilcoxon, 1945). Uji ini meranking |selisih| lalu menjumlahkan ranking yang positif, sehingga tahan terhadap beberapa selisih ekstrem. Karena itu Wilcoxon bisa bermakna walaupun interval *bootstrap* mencakup nol, seperti pada SC-78 dengan tiga kegagalan besar.
- **Koreksi Holm** (Holm, 1979). Nilai *p* diurutkan dari kecil ke besar, lalu *p*₍ᵢ₎ dikali (*m* − *i* + 1) dan diambil maksimum kumulatifnya. Koreksi ini menjaga peluang setidaknya satu temuan palsu tetap ≤ 5% saat ada *m* perbandingan sekaligus.

### 2.11 Pergeseran domain dan efek temazepam

**Pergeseran domain.** Model *deep learning* mengasumsikan data uji berasal dari distribusi yang sama dengan data latih. Phan & Mikkelsen (2022) menyebut *data mismatch* (beda perangkat, populasi, atau protokol) sebagai salah satu tantangan utama, karena melanggar asumsi data independen dan berdistribusi identik. Mereka juga mencatat bahwa *sleep staging* otomatis belum banyak dipakai di klinik. Uji ST di proyek ini mengukur dua sumber pergeseran sekaligus:
- perangkat, yaitu EMG mentah dan penguat EOG yang berbeda;
- obat.

**Temazepam** adalah obat tidur golongan benzodiazepin yang memperkuat kerja reseptor GABA-A. Bukti EEG terdekat datang dari Plante dkk.:

| Temuan | Sumber | Yang terlihat di proyek |
|---|---|---|
| Daya pita *spindle* 10,33–13,83 Hz naik; durasi dan amplitudo *spindle* lambat naik | Plante dkk. 2015 (18 dewasa sehat, 15 mg oral, EEG 173 kanal) | Porsi daya *sigma* EEG pada N2: placebo 3,1% → temazepam 5,5% (notebook 07) |
| Aktivitas gelombang lambat turun, terutama di akhir malam | Plante dkk. 2016 (dataset yang sama) | Porsi delta EEG pada N2 turun 79,6% → 75,4% |
| Arsitektur tidur: N1 12,6 → 8,3%, N2 61,2 → 64,3%, REM 16,0 → 15,6% (semua tidak bermakna) | Plante dkk. 2015, Tabel 1 | Pakar ST: N1 9,6 → 7,6%, N2 44,8 → 48,7%, **REM 19,5 → 19,8%** |

**Tafsiran untuk Fase 6.**
1. Kenaikan *spindle* pada malam temazepam adalah efek obat yang dikenal, bukan kesalahan pengolahan.
2. Literatur dan pakar sama-sama menunjukkan REM hampir tidak berubah. Jadi "REM berkurang" pada prediksi model (−1,5 poin persentase) adalah **artefak model**, bukan efek obat yang sebenarnya.
3. Mekanisme yang paling masuk akal: *spindle* adalah penanda khas N2. Aktivitas sigma yang meningkat di bawah temazepam membuat sebagian *epoch* REM terbaca sebagai N2 (REM → N2 naik dari 11% ke 21%). Ini masih dugaan yang belum diuji langsung.

**Keterbatasan pembanding.** Subjek Plante dkk. muda dan sehat, dengan dosis 15 mg dan desain yang tidak tersamar. Subjek ST berusia 18–79 tahun dengan sedikit kesulitan tidur. Arah efeknya sama, tetapi besarnya tidak bisa dibandingkan langsung.

---

## 3. Tinjauan pustaka dan *research gap*

### 3.1 Cara literatur dikumpulkan

Literatur proyek berasal dari dua jalur:
1. **Tabel *research gap* kelompok** (10 paper, 2021–2025): dasar proposal dan empat *gap*.
2. **Peta literatur UTS AI706** (*AI Software & Toolkits*).
   - Pencarian dilakukan dengan Elicit, lalu penyaringan dan ekstraksi dengan Gemini.
   - Setiap angka diverifikasi manual terhadap PDF, DOI (doi.org dan Crossref), dan status *peer-review*.
   - Tujuh sumber final ditetapkan, dan uji kontrol halusinasi menunjukkan referensi dari "ingatan" AI tetap perlu dicek.

Untuk catatan ini, sumber kunci dibaca ulang:
- halaman dataset PhysioNet;
- DeepSleepNet, AttnSleep (Tabel I, V, dan VI);
- MMASleepNet;
- Zhao dkk. (2022), Duan dkk. (2021), dan Saeb dkk. (2017);
- Rosenberg & Van Hout (2013), Plante dkk. (2015, 2016), dan Phan & Mikkelsen (2022).

Kolom "Status" pada tabel di bawah menandai tingkat verifikasinya.

### 3.2 Peta literatur

| Studi | Data dan masukan | Arsitektur | Ketimpangan kelas | Validasi | Hasil utama (MF1 / κ; F1-N1) | Status |
|---|---|---|---|---|---|---|
| DeepSleepNet, Supratak dkk. 2017 | SC-20; Fpz-Cz mentah | 2 jalur CNN + Bi-LSTM + *shortcut* | *Oversampling* (pra-latih) | Per subjek, 20-*fold* | 76,9 / 0,76; N1 46,6 | Dibaca ulang |
| SeqSleepNet, Phan dkk. 2019 | Spektrogram; 3 *epoch* | RNN hierarkis + *attention* | – | – | SC-78 (diuji ulang oleh AttnSleep): 76,3 / 0,76; N1 46,0 | Dibaca ulang (Tabel VI AttnSleep) |
| TinySleepNet, Supratak & Guo 2020 | EEG kanal tunggal | CNN ringkas + LSTM satu arah | – | k-*fold* | F1-N1 SC-78 sekitar 51,0; sekitar 1,3 juta parameter (sumber sekunder) | Sebagian |
| Zhu dkk. 2020 | SC-8 dan SC-20; Fpz-Cz | CNN + *attention* | CE berbobot (N1 = 4,0) | Acak 70/30 dan LOSO | 84,5 (acak) vs 77,8 (LOSO); N1 47,1 | UTS |
| AttnSleep, Eldele dkk. 2021 | SC-20 dan SC-78; Fpz-Cz | MRCNN + AFR + *multi-head attention* | CE berbobot (N1 tertinggi) | Per subjek, 20-*fold* | SC-20 78,1 / 0,79; SC-78 75,1 / 0,74; N1 42,6 / 42,0 | Dibaca ulang |
| Fu dkk. 2021 | SC-20; Fpz-Cz | Bi-LSTM + *attention*, tanpa CNN | Tidak ada | Per subjek, 5-*fold* | 82,14 / 0,766 | UTS |
| SalientSleepNet, Jia dkk. 2021 | EEG + EOG | U²-Net + *multimodal attention* | – | – | Diuji ulang MMASleepNet: SC-20 80,58; SC-78 76,51; N1 49,9 / 50,5 | Sebagian |
| Duan dkk. 2021 | SC-20; EEG + EOG | HHT + 3D-CNN + LSTM + DBN | *Focal loss* (subjaringan) | Per subjek (kurang jelas) | Akurasi 87,5; κ 0,83 | Sebagian |
| STQS, Pathak dkk. 2021 | SHHS; EEG + EOG + EMG | CNN spasial-temporal + Bi-LSTM | – | – | Akurasi sekitar 85; MF1 79 | Tabel kelompok |
| Liu dkk. 2022 | SC-20 | ResNet multi-skala + BiGRU + *attention* | *Label smoothing* | 10-*fold*, pemisahan subjek tidak dinyatakan | κ 0,79; akurasi 84,24 | UTS |
| MMASleepNet, Zheng dkk. 2022 | SC-20 dan SC-78; **EEG + EOG + EMG** | CNN multi-cabang 2 aliran + fusi *attention* | CE berbobot | k = 20 dan 10 | SC-20 82,65; SC-78 77,60 / 0,761; N1 54,75 / 49,05 | Dibaca ulang |
| Zhao dkk. 2022 | Sleep-EDF; Fpz-Cz + EOG | Wavelet + 4 CNN + 3 LSTM satu arah (sekitar 2,45 juta parameter) | Tidak ada | 9 subjek latih, 5 rekaman uji | Akurasi rerata 89,91 (terbaik 94,15); MF1 tidak dilaporkan | Dibaca ulang |
| EEGSNet, Li dkk. 2022 | Spektrogram STFT; EEG | 2D-CNN + Bi-LSTM + *auxiliary classifier* (sekitar 0,6 juta parameter) | – | Sebagian per *epoch* (EDF-8) | F1-N1 SC-20 52,41; SC-78 50,03 | Tabel kelompok |
| CoSleepNet, Efe & Özşen 2023 | 4 basis data; EEG + EOG | CNN-LSTM + DCT | *Focal loss* | Per subjek, k-*fold* | Akurasi 87,11; κ 0,818; MF1 79,83 | Abstrak |
| Satapathy dkk. 2024 | Sleep-EDF; EEG + EOG + EMG | 63 fitur → ReliefF → AdaBoost + RF | – | Per *epoch* dan per subjek | Akurasi sekitar 91,08 (per subjek) | Tabel kelompok |
| TSEDSleepNet, Zhang dkk. 2024 | SC-39 dan SC-153; EEG + EOG | *Encoder-decoder* 2 aliran + Transformer | *Lovász loss* | – | SC-39 84,8; SC-153 79,7 | Tabel kelompok |
| Zhu dkk. 2025 | 13 subjek; Fpz-Cz | VMD + FFT + CNN + Bi-LSTM | Tidak ada | Tanpa validasi silang | Akurasi 92,07; F1-N1 0,45 | Tabel kelompok |
| Tinjauan: Loh dkk. 2020; Liu dkk. 2024; Phan & Mikkelsen 2022 | – | – | – | – | Hanya sekitar 25% studi memakai sinyal campuran; F1-N1 umumnya sekitar 40–56%; adopsi klinis masih rendah | UTS, tabel kelompok, dibaca ulang |

**Pola yang terlihat.**
1. **F1-N1 selalu jauh di bawah MF1.** Rentangnya sekitar 42–55 di semua studi, apa pun arsitekturnya. Ini selaras dengan plafon pakar 63%.
2. **Angka tertinggi umumnya datang dari protokol yang lebih longgar.** Contohnya pembagian per *epoch* (Zhu 2020), subjek sedikit (Zhu 2025, Zhao 2022), atau SC-20 saja. Angka pada SC-78 dengan validasi per subjek berkumpul di sekitar 75–78.
3. **Multimodal penuh (EEG + EOG + EMG) jarang dipakai.** Dalam set ini hanya MMASleepNet, STQS, dan Satapathy dkk.
4. **Hampir tidak ada studi yang mengisolasi komponennya.** Arsitektur, *loss*, dan masukan biasanya diubah bersamaan, dan tidak ada studi yang menguji generalisasi ke data dengan obat.

### 3.3 Posisi hasil proyek terhadap literatur

**Pemeriksaan kesetaraan data.** Sebelum membandingkan angka, perlu dipastikan datanya sama. Jumlah *epoch* hasil *trimming* ±30 menit di proyek ini praktis identik dengan yang dilaporkan literatur:

| Sumber | Wake | N1 | N2 | N3 | REM | Total |
|---|---|---|---|---|---|---|
| **Proyek, SC-78** | 65.941 | 21.522 | 69.132 | 13.039 | 25.835 | 195.469 |
| AttnSleep, Tabel I | 65.951 | 21.522 | 69.132 | 13.039 | 25.835 | 195.479 |
| MMASleepNet, Tabel 1 | 33,74% | 11,01% | 35,37% | 6,67% | 13,22% | 195.479 |
| **Proyek, SC-20** | 8.284 | 2.804 | 17.799 | 5.703 | 7.717 | 42.307 |
| AttnSleep, Tabel I | 8.285 | 2.804 | 17.799 | 5.703 | 7.717 | 42.308 |
| DeepSleepNet, Tabel I | 7.927 | 2.804 | 17.799 | 5.703 | 7.717 | 41.950 |

N1–REM sama persis; yang berbeda hanya beberapa *epoch* Wake, akibat aturan batas jendela. Ini bukti eksternal bahwa *pre-processing* proyek benar, sekaligus membuat perbandingan angka di bawah sah sejauh protokolnya serupa.

**Perbandingan pada SC-78** (validasi per subjek; semua EEG kanal tunggal kecuali yang ditandai):

| Model | Masukan | *Fold* | MF1 | κ | F1-N1 |
|---|---|---|---|---|---|
| DeepSleepNet (diuji ulang AttnSleep) | Fpz-Cz, 1 *epoch* | 20 | 71,8 | 0,70 | 45,0 |
| AttnSleep | Fpz-Cz, 1 *epoch* | 20 | 75,1 | 0,74 | 42,0 |
| SeqSleepNet (diuji ulang AttnSleep) | Fpz-Cz, 3 *epoch* | 20 | 76,3 | 0,76 | 46,0 |
| SalientSleepNet (diuji ulang MMASleepNet) | Multimodal | 10 | 76,51 | 0,759 | 50,5 |
| *Baseline* GBDT proyek | EEG + EOG + EMG, konteks ±2 | 10 | 76,5 | 0,739 | 51,0 |
| MMASleepNet | EEG + EOG + EMG | 10 | 77,60 | 0,761 | 49,05 |
| AttnSleep | Fpz-Cz, 3 *epoch* | 20 | 78,1 | 0,77 | 47,4 |
| **CNN + Bi-LSTM proyek** | **EEG + EOG + EMG, 20 *epoch*** | **10** | **78,0 ± 0,6** | **0,774** | **52,7** |

**Perbandingan pada SC-20.**

| Model | MF1 | κ | F1-N1 |
|---|---|---|---|
| DeepSleepNet | 76,9 | 0,76 | 46,6 |
| SeqSleepNet (diuji ulang AttnSleep) | 78,0 | 0,79 | 43,8 |
| AttnSleep, 1 *epoch* / 3 *epoch* | 78,1 / 80,9 | 0,79 / 0,80 | 42,6 / 47,9 |
| *Baseline* GBDT proyek | 79,2 | 0,784 | 49,3 |
| **CNN + Bi-LSTM proyek** | **80,1 ± 0,4** | **0,795** | **53,0** |
| SalientSleepNet (diuji ulang MMASleepNet) | 80,58 | 0,810 | 49,86 |
| Fu dkk. 2021 (5-*fold*) | 82,14 | 0,766 | – |
| MMASleepNet | 82,65 | – | 54,75 |

**Cara membaca dan batasnya.**
1. Model proyek berada **di jajaran yang sama** dengan model terbitan pada protokol per subjek. Pada SC-78, MF1 78,0 dan κ 0,774 setara dengan AttnSleep 3 *epoch* (78,1 / 0,77) dan sedikit di atas MMASleepNet (77,60). Model ini tidak lebih unggul secara meyakinkan. Selisih antarstudi di bawah sekitar 2 poin tidak bisa ditafsirkan, karena:
   - jumlah *fold* berbeda (10 vs 20);
   - saluran masukan berbeda;
   - sebagian angka berasal dari penerapan ulang oleh penulis lain;
   - kebanyakan studi hanya satu kali *run* tanpa simpangan baku.
2. **F1-N1 proyek (52,7 di SC-78) termasuk yang tertinggi di tabel**, padahal tanpa bobot kelas. Dugaannya, gabungan EOG dan konteks 20 *epoch* membantu mengenali peralihan Wake → N1 → N2.
3. ***Baseline* GBDT proyek setara dengan beberapa model *deep learning* terbitan** (76,5 vs 75,1–76,3). Karena itu klaim "DL jauh lebih baik daripada fitur manual" tidak didukung oleh data proyek ini. Yang didukung hanyalah keunggulan kecil yang konsisten (Fase 4 dan 6).

### 3.4 Empat *gap* proposal, ditinjau ulang dengan hasil proyek

| *Gap* dalam proposal | Rencana | Hasil proyek | Status |
|---|---|---|---|
| 1. Modalitas: banyak studi tanpa EMG; EMG penentu REM | CNN multi-cabang EEG + EOG + EMG | SC-20: sinyal tambahan hanya +0,2–0,9 poin per langkah, tidak terbukti; EMG +1,8 F1-REM. ST: EOG + EMG **+3,2 poin, terbukti** (Holm 0,0004), terutama REM | **Terbukti di data eksternal**, lemah di data internal |
| 2. Kelas minoritas N1 dan *focal loss* | *Focal loss* γ = 2 + bobot | 2×2: γ = 2 −0,44 (*p* = 0,23); bobot kelas hanya menukar sensitivitas dengan *precision* | **Tidak didukung.** Model akhir memakai CE tanpa bobot |
| 3. Arsitektur berlebihan; perlu Bi-LSTM dua arah | CNN + Bi-LSTM 2 lapis, sekitar 1 juta parameter | 1,09 juta parameter; Bi-LSTM satu-satunya komponen yang terbukti (−2,34 tanpa Bi-LSTM); setara model *attention* pada SC-78 | **Didukung** |
| 4. Kebocoran data dan validasi lemah | *GroupKFold* per subjek, validasi bersarang, uji kebocoran | Kebocoran +7,0 (GBDT) dan +10,2 (CNN) poin; seluruh hasil per subjek dengan uji berpasangan dan koreksi Holm | **Didukung dan diukur** |

**Pernyataan *gap* akhir dari tabel kelompok** (baris terakhir *spreadsheet*) berbunyi: belum ada studi terkontrol yang mengisolasi kontribusi modalitas, fungsi *loss*, dan konteks temporal pada Sleep-EDF dengan validasi per subjek yang seragam, serta menguji generalisasi ke lansia (SC-78) dan subjek ST dengan temazepam.

Proyek ini menjawab pernyataan itu secara langsung:

| Bagian pernyataan *gap* | Dijawab di |
|---|---|
| Isolasi modalitas, *loss*, dan konteks | Fase 5 (desain satu faktor per lengan dan 2×2) |
| Generalisasi ke lansia | Fase 4 (analisis kelompok usia) |
| Generalisasi ke ST dengan temazepam | Fase 6 (uji *zero-shot* dengan pembanding EEG saja dan pembanding seusia) |

### 3.5 Kontribusi proyek

1. **Evaluasi terkontrol** komponen CNN + Bi-LSTM multimodal pada Sleep-EDF: hanya konteks waktu yang terbukti, sedangkan *focal loss* tidak.
2. **Pengukuran kebocoran pada model akhir** (+10,2 poin), lebih besar daripada pada *baseline* (+7,0).
3. **Uji eksternal *zero-shot* pada ST** dengan kontrol perangkat (model EEG saja) dan kontrol usia. Uji ini menemukan bahwa temazepam menggeser kesalahan REM → N2 dan menimbulkan bias "REM berkurang" yang tidak ada menurut pakar maupun literatur.
4. **Pelaporan statistik per subjek** (*bootstrap*, Wilcoxon, Holm, 3 *seed*), yang jarang dilakukan di literatur pembanding.

### 3.6 Catatan verifikasi atas dokumen sebelumnya

Saat sumber dibaca ulang, ditemukan beberapa hal di dokumen kelompok yang perlu diperbaiki sebelum presentasi:

| Dokumen | Tertulis | Seharusnya |
|---|---|---|
| Tabel *research gap* (CoSleepNet) | DOI 10.1109/TNSRE.2021.3076234 | Itu DOI **AttnSleep**. DOI CoSleepNet: **10.1016/j.bspc.2022.104299** (*Biomed. Signal Process. Control* 80, 104299) |
| Tabel *research gap* (Zhao dkk.) | Akurasi 94,15% | 94,15% adalah kelompok uji terbaik; reratanya 89,91%. Dilatih dari 9 subjek, MF1 tidak dilaporkan. Terbit di *Technology and Health Care* 30(2), DOI 10.3233/THC-212847 |
| Proposal (teori REM) | EEG REM = gelombang beta | EEG REM beramplitudo rendah dengan frekuensi campuran (mirip N1); penentunya EOG dan EMG |
| Proposal (ketimpangan) | N1 < 5%, N2 > 50% | Berlaku pada rekaman utuh (N1 5,2%). Setelah *trimming*, N1 11,0% dan N2 35,4% |
| Proposal (EMG) | EMG di-*upsample* ke 100 Hz (satu paragraf) | Tidak dilakukan; EMG tetap 30 nilai per *epoch* (K4) |
| Proposal (ST) | "Pasien insomnia", temazepam 20 mg | PhysioNet: "sedikit kesulitan memulai tidur, selain itu sehat"; dosis tidak dinyatakan di halaman dataset |
| Proposal (*focal loss*) | *Focal loss* menyelesaikan masalah N1 | Tidak terbukti pada data ini (Fase 5) |
| Proposal (pita *spindle*) | 12–14 Hz, 12–16 Hz, 11–16 Hz (berbeda di beberapa tempat) | Definisi AASM 11–16 Hz; fitur *baseline* memakai 12–15 Hz. Cukup sebutkan bahwa batas pita bervariasi antarpenulis |
| UTS (*research gap*) | Belum ada studi yang menggabungkan multimodal + *focal loss* + per subjek | Benar untuk 7 sumber UTS. Di luar set itu, MMASleepNet (multimodal + CE berbobot) dan CoSleepNet (*focal loss* + per subjek) mendekati. Kebaruan proyek lebih tepat dirumuskan sebagai **isolasi terkontrol dan uji eksternal** (3.4–3.5) |

---

## 4. Fase 0 dan EDA: mengenal data (notebook 01)

### 4.1 Tujuan

- Menyiapkan lingkungan kerja yang bisa diulang oleh anggota tim (Python 3.11, `requirements.txt`, PyTorch sesuai perangkat).
- Memahami isi dataset sebelum menyentuh sinyal: jumlah rekaman, lama rekaman, komposisi tahap, dan pengaruh usia.

**Pemisahan kerja.** Skrip `scripts/edfx_eda.py` membaca *header* dan label ke-197 rekaman sekali saja (8,1 GB berkas mentah) lalu menyimpan ringkasannya ke `results/eda/eda_records.json`. Notebook 01 hanya membaca ringkasan itu, sehingga bisa dijalankan ulang dalam hitungan detik.

### 4.2 Sel utama

Ringkasan dimuat, lalu dibagi menjadi tiga kelompok:

```python
df = pd.DataFrame(json.load(open(ROOT / "results" / "eda" / "eda_records.json")))
for tag in ("full", "trim"):            # jumlah epoch per tahap, sebelum dan sesudah trimming
    counts = pd.DataFrame(df.pop(tag).tolist(), columns=LABELS).add_prefix(f"{tag}_")
    df = pd.concat([df, counts], axis=1)

sc   = df[df["group"] == "SC"]          # SC-78: semua Sleep Cassette
sc20 = sc[sc["subject_no"] < 20]        # SC-20: subjek 00-19
st   = df[df["group"] == "ST"]          # ST: disimpan untuk uji eksternal
```

Sebelum grafik dibuat, jumlah rekaman dan *epoch* dicocokkan dengan angka yang dihitung terpisah memakai `assert`. Notebook berhenti bila ada yang tidak cocok.

### 4.3 Hasil

| | SC-78 | SC-20 | ST |
|---|---|---|---|
| Rekaman / subjek | 153 / 78 | 39 / 20 | 44 / 22 |
| Usia (tahun) | 25–101 | 25–34 | 18–78 |
| Rerata durasi rekaman | 22,7 jam | 22,9 jam | 8,6 jam |
| *Epoch* berlabel setelah *trimming* | 195.469 | 42.307 | 42.467 |

**Temuan 1: Wake mendominasi karena alat merekam hampir sehari penuh.**

![Distribusi tahap sebelum dan sesudah trimming](../../results/figures/01_class_share_before_after.png)

*Cara membaca:* batang abu-abu adalah porsi tiap tahap pada rekaman utuh, batang berwarna setelah hanya disisakan periode tidur ±30 menit. *Trimming* hanya membuang Wake yang jauh dari tidur, sehingga porsi Wake turun dari 68,8% ke 33,7%. Jumlah *epoch* tidur tidak berubah.

| Tahap | Sebelum | Sesudah |
|---|---|---|
| Wake | 68,8% | 33,7% |
| N1 | 5,2% | 11,0% |
| N2 | 16,7% | 35,4% |
| N3 | 3,1% | 6,7% |
| REM | 6,2% | 13,2% |

Tanpa *trimming*, model yang selalu menebak "Wake" sudah benar 69%. Setelah *trimming* pun N1 dan N3 tetap jarang, sehingga **Macro-F1 dipakai sebagai metrik utama**.

**Temuan 2: variasi antar-rekaman besar, terutama Wake dan N3.**

![Menit per tahap per rekaman](../../results/figures/01_minutes_per_stage.png)

*Cara membaca:* batang adalah rerata menit per malam, garis adalah simpangan baku, dan setiap titik satu rekaman. Wake sangat miring (median 140 menit, rerata 216), sedangkan N2 dan REM stabil.

**Temuan 3: komposisi tidur berubah besar menurut usia.**

![Komposisi tahap menurut usia](../../results/figures/01_stage_by_age.png)

*Cara membaca:* setiap batang satu kelompok usia, dibagi menurut porsi tahap. N3 menyusut dari 13,5% (25–39 tahun) ke 2,8% (80 tahun ke atas), sedangkan Wake dan N1 bertambah.

| Usia | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| 25–39 | 19,6 | 6,6 | 42,1 | 13,5 | 18,2 |
| 40–59 | 33,2 | 10,3 | 37,7 | 5,5 | 13,4 |
| 60–79 | 31,2 | 13,7 | 35,9 | 6,2 | 13,0 |
| 80+ | 48,0 | 12,6 | 27,3 | 2,8 | 9,3 |

**Temuan 4: ST berbeda dari SC.**

![Durasi rekaman SC vs ST](../../results/figures/01_recording_duration.png)

*Cara membaca:* SC direkam di rumah sekitar 23 jam, ST di rumah sakit hanya malam hari (sekitar 9 jam). ST juga berbeda dalam perangkat EMG dan obat, sehingga tidak dicampur ke data latih.

### 4.4 Makna untuk rancangan

1. **Trimming ±30 menit diperlukan** agar Wake tidak mendominasi. Batas ini mengikuti konvensi literatur pada dataset ini (Supratak dkk., 2017).
2. **Macro-F1, bukan akurasi**, karena ketimpangan kelas.
3. **SC-20 tidak mewakili semua usia.** SC-20 cocok untuk percobaan cepat, tetapi patokan utama harus memakai 78 subjek.
4. **ST disisihkan** sebagai uji eksternal.

**Keterbatasan.** Statistik dihitung per rekaman, bukan per subjek, dan mutu sinyal belum diperiksa (baru di Fase 1).

**Jembatan ke Fase 1.** Di notebook 01, *trimming* baru dihitung. Pemotongan sinyal yang sebenarnya dilakukan di notebook 02.

---

## 5. Fase 1: *pre-processing* (notebook 02)

### 5.1 Tujuan

Mengubah 153 rekaman mentah (format EDF) menjadi data siap latih: satu label per *epoch*, sinyal yang sudah disaring dan dinormalkan, lalu disimpan per rekaman. Ini satu-satunya tempat sinyal SC mentah dibaca dan diubah; semua notebook sesudahnya membaca hasilnya.

```
Berkas EDF  →  label per epoch  →  trimming  →  filter EEG/EOG  →  penanganan EMG  →  normalisasi  →  QC  →  simpan + verifikasi
   A–C              D                 E              F                  G                H           I          J
```

### 5.2 Sel utama

**Label per *epoch* (bagian D).** Berkas label menyimpan rentang waktu. Rentang itu dipecah menjadi satu label per 30 detik:
- tahap 3 dan 4 (standar lama R&K) digabung menjadi N3;
- *Movement time* dan *epoch* yang tidak dinilai diberi label −1.

```python
STAGE_TO_LABEL = {"Sleep stage W": 0, "Sleep stage 1": 1, "Sleep stage 2": 2, "Sleep stage 3": 3,
                  "Sleep stage 4": 3, "Sleep stage R": 4, "Movement time": -1, "Sleep stage ?": -1}

def hypnogram_to_epochs(annotations, signal_seconds):
    labels = np.full(int(signal_seconds // 30), -1, dtype=np.int8)
    for onset, duration, text in annotations:
        start, stop = int(onset // 30), int((onset + duration) // 30)
        labels[start:min(stop, len(labels))] = STAGE_TO_LABEL[text]     # dipotong ke panjang sinyal
    return labels
```

**Label −1 tidak dibuang (K1).** *Epoch* itu tetap di urutan supaya Bi-LSTM tidak membaca dua *epoch* yang berjauhan seolah-olah bersebelahan. Namun *epoch* itu tidak dihitung dalam *loss* maupun metrik.

***Trimming* (bagian E).** Disisakan 30 menit (60 *epoch*) sebelum *epoch* tidur pertama sampai 30 menit sesudah *epoch* tidur terakhir:

```python
def sleep_window(labels, margin=60):
    sleep = np.flatnonzero((labels >= 1) & (labels <= 4))          # N1-REM
    return max(0, sleep[0] - margin), min(len(labels), sleep[-1] + margin + 1)
```

**Filter dan normalisasi (bagian F dan H).**

```python
sos_band = signal.butter(4, (0.3, 35.0), btype="bandpass", fs=100, output="sos")

def bandpass(x):                      # EEG dan EOG; maju-mundur agar gelombang tidak bergeser waktu
    return signal.sosfiltfilt(sos_band, x)

def robust_scale(x):                  # per rekaman, per kanal, sesudah trimming
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return np.clip((x - med) / (q3 - q1), -20, 20)

emg = np.arcsinh(robust_scale(emg_raw))   # EMG: tanpa filter, robust scaling lalu arcsinh (K4)
```

### 5.3 Hasil dan grafik

**Satu rekaman contoh (SC4001E).**

![Hipnogram SC4001E](../../results/figures/02_hypnogram_SC4001E.png)

*Cara membaca:* sumbu datar adalah jam rekaman, sumbu tegak tahap tidur. Subjek terjaga berjam-jam sebelum tidur pertama dan sesudah bangun, karena alat dipasang sejak sore.

![Jendela trimming SC4001E](../../results/figures/02_trim_window_SC4001E.png)

*Cara membaca:* daerah yang disisakan adalah periode tidur ±30 menit. Dari 22,1 jam, tersisa 7,0 jam. Wake turun dari 1.997 ke 188 *epoch*, sedangkan *epoch* tidur tidak berubah.

**Hasil *trimming* pada seluruh SC.**

| Tahap | Sebelum | Sesudah |
|---|---|---|
| Wake | 285.433 | 65.941 |
| N1 | 21.522 | 21.522 |
| N2 | 69.132 | 69.132 |
| N3 | 13.039 | 13.039 |
| REM | 25.835 | 25.835 |

Jendela berisi 195.767 *epoch*. Sebanyak 298 di antaranya berlabel −1, sehingga tersisa **195.469 *epoch* berlabel**. Angka per rekaman dicocokkan dengan skrip EDA. Jumlah N1–REM juga **sama persis** dengan yang dilaporkan AttnSleep (Tabel I) dan DeepSleepNet (Tabel I); selisihnya hanya beberapa *epoch* Wake (lihat 3.3).

**Setiap sinyal membawa informasi berbeda.**

![Sinyal mentah pada tiga tahap](../../results/figures/02_raw_signals_by_stage_SC4001E.png)

*Cara membaca:* tiga kolom adalah contoh Wake, N3, dan REM; baris adalah EEG, EOG, dan EMG.
- N3 terlihat dari gelombang lambat dan tinggi pada EEG.
- REM terlihat dari gerakan mata pada EOG dan EMG yang hampir datar.
- EEG saat REM mirip Wake, sehingga EOG dan EMG diperlukan untuk membedakan keduanya.

**Filter tidak mengubah pita tidur.**

![Respons filter](../../results/figures/02_filter_psd_SC4001E.png)

*Cara membaca:* spektrum sebelum dan sesudah filter berhimpit pada 0,5–30 Hz. Yang terpotong hanya energi di atas 35 Hz (derau otot dan listrik) dan di bawah 0,3 Hz (pergeseran garis dasar).

**EMG perlu cara khusus (K4).** EMG SC bukan sinyal mentah, melainkan *envelope* 1 Hz yang dibuat perangkat. Sebanyak 4,2% nilainya negatif karena masalah kalibrasi, jadi logaritma tidak bisa dipakai. Empat cara dibandingkan:

| Cara | Nilai rusak | Kemiringan | AUC Wake vs REM |
|---|---|---|---|
| Mentah | 0,000% | 3,28 | 0,842 |
| Logaritma | 4,274% | −2,92 | 0,817 |
| *Robust scaling* | 0,357% | −2,42 | 0,838 |
| ***Robust scaling* + `arcsinh`** | **0,357%** | **−0,87** | **0,850** |

![EMG per tahap](../../results/figures/02_emg_by_stage.png)

*Cara membaca:* EMG turun berurutan dari Wake ke REM. Rendahnya EMG saat REM (otot lumpuh) adalah pembeda REM dari Wake yang paling tegas.

**Catatan jujur.** Selisih AUC terhadap data mentah hanya 0,008. `arcsinh` dipilih terutama karena distribusinya lebih simetris dan terbatas untuk jaringan saraf.

![Sinyal setelah diolah](../../results/figures/02_normalised_signals_by_stage_SC4001E.png)

*Cara membaca:* *epoch* yang sama setelah *trimming*, filter, dan normalisasi. Skalanya kini sebanding antarkanal (median 0, IQR 1).

**Pemeriksaan mutu 153 rekaman (bagian I).**

![Pemeriksaan mutu](../../results/figures/02_qc_amplitude_and_clipping.png)

*Cara membaca:* setiap titik satu rekaman. Skala mentah antar-rekaman berbeda hingga sekitar 8 kali untuk EEG dan sekitar 73 kali untuk EMG. Inilah alasan normalisasi dilakukan per rekaman.

- EEG dan EOG bersih: tidak ada EEG datar, dan pemotongan nilai paling banyak 0,35%.
- 17 rekaman EMG ditandai bermasalah; 11 di antaranya milik subjek 80 tahun ke atas.
- **Tidak ada rekaman yang dibuang.** Membuangnya akan menghapus sebagian besar subjek tertua. Tandanya disimpan dan dianalisis di Fase 4.

**Penyimpanan dan verifikasi (bagian J).** Semua hasil disimpan sebagai 153 berkas `.npz` (3,55 GB; EEG/EOG dalam `float16`). Setiap berkas dibaca ulang dan diperiksa: bentuk, tipe data, rentang label −1 sampai 4, urutan *epoch*, dan jumlah per tahap. Galat terbesar akibat `float16` adalah 0,0078.

| Data per rekaman | Bentuk |
|---|---|
| EEG | (*epoch*, 2, 3.000) |
| EOG | (*epoch*, 3.000) |
| EMG | (*epoch*, 30) |
| Label, nomor *epoch* asli | (*epoch*,) |
| Subjek, malam, usia | skalar |

### 5.4 Makna dan catatan

1. Data siap latih, dan **jumlahnya dibuktikan** di setiap langkah, sehingga tidak ada label yang bergeser.
2. Normalisasi per rekaman diperlukan karena skala alat berbeda jauh antar-rekaman. Perbedaan itu tidak berasal dari tahap tidur.
3. Kedua kanal EEG disimpan agar jumlah kanal bisa diuji di Fase 5 (K2).

**Keterbatasan.**
- Normalisasi memakai statistik seluruh malam. Ini sah untuk evaluasi, tetapi statistik itu tidak tersedia pada pemakaian waktu nyata.
- Batas filter dan batas ±20 dipilih dari konvensi, bukan dioptimasi.

**Jembatan ke Fase 2.** Data ini dipakai pertama kali oleh model sederhana untuk menetapkan batas bawah.

---

## 6. Fase 2: *baseline* fitur manual (notebook 03)

### 6.1 Tujuan

Membangun pembanding yang kuat tanpa *deep learning*: fitur yang dipilih berdasarkan ilmu tidur, lalu *gradient boosting*. *Baseline* punya tiga fungsi:
- batas bawah yang harus dilampaui;
- uji kewarasan data;
- pembanding untuk analisis sinyal dan kebocoran.

### 6.2 Sel utama

**33 fitur per *epoch*** dari ciri yang dipakai pakar: alfa, theta, *spindle*, gelombang lambat, gerakan mata, dan tonus otot.

| Kanal | Jumlah | Fitur |
|---|---|---|
| Setiap kanal EEG | 12 | Daya total, daya relatif 6 pita, rasio theta/alfa dan delta/beta, Hjorth *mobility* dan *complexity*, kurtosis |
| EOG | 5 | Daya gerakan lambat dan cepat, rasio keduanya, amplitudo puncak-ke-puncak, kurtosis |
| EMG | 4 | Rerata, simpangan baku, minimum, maksimum |

```python
BANDS = {"delta1": (0.5, 2), "delta2": (2, 4), "theta": (4, 8), "alpha": (8, 12), "sigma": (12, 15), "beta": (15, 30)}

def eeg_features(x):
    f, p = welch(x, fs=100, nperseg=400, axis=-1)                  # spektrum, jendela 4 detik
    total = band_power(f, p, 0.5, 30)
    rel = {n: band_power(f, p, lo, hi) / total for n, (lo, hi) in BANDS.items()}
    mobility, complexity = hjorth(x)
    return {"log_total": log(total), **{f"rel_{n}": log(v) for n, v in rel.items()},
            "theta_alpha": log(rel["theta"] / rel["alpha"]),
            "delta_beta": log((rel["delta1"] + rel["delta2"]) / rel["beta"]),
            "mobility": mobility, "complexity": complexity, "kurtosis": kurtosis(x, axis=1)}
```

**Konteks dari *epoch* tetangga.** Fitur dua *epoch* sebelum dan dua sesudahnya ditempelkan, sehingga setiap baris berisi 165 kolom. Tetangga yang berada di rekaman lain diisi kosong (NaN), bukan nol:

```python
def add_context(X, rec, k=2):
    blocks = [X]
    for shift in [-2, -1, 1, 2]:
        neighbour = np.roll(X, -shift, axis=0)
        neighbour[np.roll(rec, -shift) != rec] = np.nan     # jangan ambil tetangga dari rekaman lain
        blocks.append(neighbour)
    return np.hstack(blocks)
```

**Model dan validasi.**

```python
gbdt = HistGradientBoostingClassifier(max_iter=500, learning_rate=0.1, max_leaf_nodes=31, max_bins=63,
                                      early_stopping=True, scoring="loss", n_iter_no_change=20,
                                      class_weight="balanced")
```

- **SC-20:** satu subjek uji per *fold* (20 *fold*).
- **SC-78:** 10 *fold* per subjek (`GroupKFold`).
- Di setiap *fold*, sekitar 10% subjek latih disisihkan sebagai validasi untuk penghentian dini. Data uji tidak dipakai untuk keputusan apa pun.

### 6.3 Hasil dan grafik

**Fitur berperilaku sesuai fisiologi.**

![Fitur per tahap](../../results/figures/03_features_by_stage.png)

*Cara membaca:* setiap panel satu fitur, dipisah per tahap. Gelombang lambat tertinggi saat N3, alfa tertinggi saat Wake, dan EMG terendah saat REM. Satu pengecualian: daya *sigma* tidak tertinggi saat N2. Dugaannya, *spindle* yang singkat tenggelam dalam rata-rata 30 detik (belum diuji).

**Angka *baseline*.**

| Data | Akurasi | MF1 | κ | F1 Wake | F1 N1 | F1 N2 | F1 N3 | F1 REM |
|---|---|---|---|---|---|---|---|---|
| SC-20 (20 *fold*) | 84,1 | **79,2** | 0,784 | 89,8 | 49,3 | 86,8 | 83,6 | 86,5 |
| SC-78 (10 *fold*) | 80,7 | **76,5** | 0,739 | 91,8 | 51,0 | 81,5 | 74,6 | 83,5 |

![Matriks konfusi baseline](../../results/figures/03_baseline_confusion.png)

*Cara membaca:* baris adalah tahap sebenarnya, kolom tebakan model, dan angkanya persen per baris. N1 hanya benar 55–60%. Sisanya tertukar dengan N2, Wake, dan REM, yaitu tahap yang secara fisiologis bertetangga dengan N1.

**Sumbangan tiap sinyal dan konteks (SC-20).**

| Masukan | MF1 | F1-N1 | F1-REM |
|---|---|---|---|
| EEG Fpz-Cz | 68,4 | 29,3 | 68,4 |
| + EEG Pz-Oz | 72,5 | 34,6 | 73,9 |
| + EOG | 75,1 | 41,7 | 79,1 |
| + EMG | 76,6 | 43,7 | 82,9 |
| + konteks ±2 *epoch* | **79,2** | 49,3 | 86,5 |

Setiap tambahan menolong tahap yang sesuai dengan fisiologinya:
- Pz-Oz membantu Wake, lewat irama alfa;
- EOG dan EMG membantu REM;
- konteks membantu N1 dan REM.

**Kebocoran data (SC-20).**

| Pembagian | Akurasi | MF1 | F1-N1 | κ |
|---|---|---|---|---|
| Per subjek (benar) | 84,1 | 79,2 | 49,3 | 0,784 |
| Acak per *epoch* (bocor) | 90,0 | 86,2 | 63,6 | 0,863 |

Pembagian acak menaikkan MF1 **7 poin secara palsu**. Penyebabnya, *epoch* tetangga dari malam yang sama, yang isinya hampir kembar, ikut masuk ke data latih.

**Sinyal yang paling diandalkan (SC-78).**

![Pentingnya fitur](../../results/figures/03_feature_importance.png)

*Cara membaca:* seberapa besar MF1 turun bila satu kelompok fitur diacak.
- EEG Fpz-Cz (21,6 poin) dan Pz-Oz (19,8 poin) paling diandalkan.
- Berikutnya EOG (11,2 poin) dan EMG (1,9 poin).
- EMG tampak kecil karena sebagian informasinya juga ada di sinyal lain.

**Usia.**

![MF1 per subjek menurut usia](../../results/figures/03_per_subject_mf1.png)

*Cara membaca:* setiap titik satu subjek SC-78. MF1 turun dari 79,0 (25–39 tahun) ke 68,7 (80 tahun ke atas). Korelasi usia dengan skor adalah −0,43.

### 6.4 Makna dan catatan

1. **Batas bawah yang harus dilampaui** adalah MF1 79,2 (SC-20) dan 76,5 (SC-78), dengan pembagian data yang sama persis.
2. **Sinyal tambahan dan konteks menaikkan skor.** Karena itu model *deep learning* dirancang multimodal dan membaca urutan.
3. **Evaluasi wajib per subjek** (P3).
4. ***Baseline* ini tidak lemah.** Skornya dekat dengan model *deep learning* awal di literatur, misalnya DeepSleepNet dengan MF1 76,9 pada SC-20, walaupun protokolnya tidak persis sama.

**Catatan jujur.**
- Analisis tambahan berasal dari satu *seed*.
- *Baseline* memakai bobot kelas seimbang, sedangkan model DL referensi tidak. Perbedaan ini memengaruhi perbandingan N1 dan N3, dan dibahas di Fase 4 dan 5.

**Jembatan ke Fase 3.** Pertanyaan berikutnya: bisakah model yang mempelajari ciri sendiri dari sinyal dan membaca urutan yang lebih panjang melampaui angka ini?

---

## 7. Fase 3: CNN multi-cabang + Bi-LSTM pada 20 subjek (notebook 04)

### 7.1 Tujuan

Membangun model utama dan mengujinya pada SC-20 dengan pembagian data dan subjek validasi yang **sama persis** dengan *baseline*. Model ini mempelajari ciri sendiri dari sinyal (CNN) dan membaca urutan 20 *epoch* (Bi-LSTM).

**Versi perombakan.** Versi pertama Fase 3 mencapai MF1 78,6, di bawah *baseline*, dan punya beberapa kelemahan. Notebook 04 adalah perombakannya:

| Masalah pada versi pertama | Perbaikan |
|---|---|
| Rumus *focal loss* salah (bobot kelas ikut menjadi pangkat) | Rumus dibetulkan dan diuji dengan tiga cara |
| Tidak ada pembanding *cross-entropy* | CE dijalankan dengan pengaturan yang sama |
| Validasi hanya 1 subjek | 2 subjek, identik dengan *baseline* |
| Dua jalur kernel EEG tidak benar-benar paralel | Dua jalur paralel dalam satu cabang |
| Hanya dijalankan sekali | 3 *seed* dan uji berpasangan per subjek |

### 7.2 Arsitektur

```
EEG (2 kanal × 3.000) ─► cabang dua skala ─► 128 ┐
EOG (1 kanal × 3.000) ─► cabang dua skala ─►  64 ├─► gabung 224 ─► Bi-LSTM 2 lapis (128 per arah) ─► 5 skor per epoch
EMG (30 nilai)        ─► 2 konvolusi kecil ─►  32 ┘
              (dikerjakan untuk setiap epoch)              (membaca 20 epoch maju dan mundur)
```

**Cabang dua skala** (mengikuti DeepSleepNet, Supratak dkk., 2017). Dua jalur paralel membaca sinyal yang sama:

```python
class DualScaleBranch(nn.Module):
    def __init__(self, c_in, width, out_dim, dropout):
        super().__init__()
        self.small = nn.Sequential(conv_block(c_in, width, 50, stride=6), ...)    # kernel 0,5 s: alfa, spindle
        self.large = nn.Sequential(conv_block(c_in, width, 400, stride=50), ...)  # kernel 4 s: gelombang lambat
        self.project = nn.Linear(4 * width, out_dim)

    def forward(self, x):
        return self.project(torch.cat([self.small(x), self.large(x)], dim=1))
```

**Model lengkap.** CNN dikerjakan per *epoch*, lalu Bi-LSTM membaca deretan vektornya:

```python
class SleepNet(nn.Module):
    def __init__(self, dropout=0.3, hidden=128, eeg_channels=(0, 1), eog=True, emg=True, temporal="lstm"):
        self.eeg = DualScaleBranch(len(eeg_channels), 48, 128, dropout)
        self.eog = DualScaleBranch(1, 24, 64, dropout)
        self.emg = nn.Sequential(conv_block(1, 16, 5), conv_block(16, 32, 3), nn.AdaptiveAvgPool1d(1), nn.Flatten())
        self.lstm = nn.LSTM(224, hidden, num_layers=2, batch_first=True, bidirectional=True, dropout=dropout)
        self.head = nn.Sequential(nn.Dropout(dropout), nn.Linear(2 * hidden, 5))

    def forward(self, eeg, eog, emg):                        # (batch, 20 epoch, kanal, sampel)
        feats = torch.cat([self.eeg(eeg), self.eog(eog), self.emg(emg)], dim=1)   # per epoch
        feats, _ = self.lstm(self.fuse(feats).reshape(b, 20, -1))                 # konteks antar-epoch
        return self.head(feats)                              # (batch, 20, 5): satu tebakan per epoch
```

Argumen `eeg_channels`, `eog`, `emg`, dan `temporal` dipakai untuk mematikan bagian tertentu pada ablasi Fase 5.

| Komponen | Parameter |
|---|---|
| Cabang EEG | 262.400 |
| Cabang EOG | 65.872 |
| Cabang EMG | 1.712 |
| Bi-LSTM | 757.760 |
| Kepala dan normalisasi | 1.733 |
| **Total** | **1.089.477** |

### 7.3 Pengaturan pelatihan

| Aspek | Nilai |
|---|---|
| Jendela | 20 *epoch* (10 menit), digeser 10 *epoch*; tidak melintasi rekaman |
| Inferensi | Peluang dari jendela yang tumpang tindih dirata-ratakan per *epoch* |
| Optimasi | AdamW, laju belajar 0,001, *cosine annealing*, *gradient clipping* 1,0, *dropout* 0,3 |
| Penghentian dini | Macro-F1 validasi, kesabaran 6, maksimum 30 putaran latih |
| *Loss* | CE tanpa bobot kelas **dan** *focal loss* (γ = 2) dengan bobot kelas |
| Pengulangan | 3 *seed* × 2 *loss* × 20 *fold* |

***Focal loss* yang benar.** *p*ₜ adalah peluang kelas yang benar. Bobot kelas α hanya menjadi pengali, dan label −1 dibuang:

```python
def forward(self, logits, target):
    keep = target != -1
    logp_t = F.log_softmax(logits[keep], dim=-1).gather(1, target[keep][:, None]).squeeze(1)
    p_t = logp_t.exp()
    return (-self.alpha[target[keep]] * (1 - p_t) ** self.gamma * logp_t).mean()
```

Rumus ini diuji dengan tiga cara: γ = 0 tanpa bobot harus sama persis dengan CE, hasilnya cocok dengan hitungan tangan, dan label −1 tidak memengaruhi *loss*. Sebelum pelatihan juga ada **uji menghafal**: model harus mampu menghafal 16 jendela dengan akurasi 100%. Kalau ada kesalahan pada data, label, atau gradien, uji ini gagal.

### 7.4 Hasil

| | Akurasi | MF1 | κ | F1-N1 |
|---|---|---|---|---|
| *Baseline* | 84,1 | 79,2 | 0,784 | 49,3 |
| CNN + Bi-LSTM, CE | 85,1 ± 0,1 | **80,1 ± 0,4** | 0,795 ± 0,001 | 53,0 ± 1,1 |
| CNN + Bi-LSTM, *focal* | 84,5 ± 0,6 | 80,2 ± 0,9 | 0,790 ± 0,008 | 53,4 ± 2,4 |

**Uji per subjek (n = 20).**

| Perbandingan | Rerata selisih | Subjek lebih baik | *p* Wilcoxon |
|---|---|---|---|
| CE − *baseline* | +0,64 | 12 dari 20 | 0,475 |
| *Focal* − *baseline* | +0,56 | 14 dari 20 | 0,202 |
| *Focal* − CE | −0,07 | 11 dari 20 | 0,927 |

![Per subjek SC-20](../../results/figures/04_cnn_sc20_per_subject.png)

*Cara membaca:* setiap titik satu subjek; sumbu datar MF1 *baseline*, sumbu tegak MF1 model. Titik di atas garis diagonal berarti model lebih baik untuk subjek itu. Titiknya tersebar di kedua sisi garis, sehingga keunggulan belum terbukti.

![Matriks konfusi SC-20](../../results/figures/04_cnn_sc20_confusion.png)

*Cara membaca:* persentase per baris untuk *baseline*, CE, dan *focal*. Sensitivitasnya sebagai berikut:

| Sensitivitas (%) | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| *Baseline* | 87,5 | 55,3 | 85,0 | 86,1 | 87,3 |
| CE | 89,4 | 50,5 | 88,1 | 81,2 | 89,0 |
| *Focal* | 87,9 | 60,1 | 84,9 | 85,0 | 88,6 |

CE kuat di kelas besar (Wake, N2, REM), sedangkan *focal* dengan bobot kelas memulihkan N1 dan N3. Ini tukar-tambah antarkelas, bukan perbaikan menyeluruh.

![Kurva pelatihan SC-20](../../results/figures/04_cnn_sc20_training.png)

*Cara membaca:* MF1 validasi per putaran latih, satu garis per *fold*. Putaran terbaik bermedian 6, dan hanya satu *fold* yang mencapai batas 30 putaran. Skor naik-turun 1–3 poin karena data validasi hanya 2 subjek.

![Hipnogram contoh](../../results/figures/04_cnn_sc20_hypnogram.png)

*Cara membaca:* hipnogram pakar, *baseline*, dan model pada satu rekaman. Kesepakatan dengan pakar 86,2% untuk *baseline* dan 86,7% untuk model. Grafik ini hanya ilustrasi visual, bukan bukti.

### 7.5 Makna dan catatan jujur

1. Model sekitar **1 poin di atas *baseline*, tetapi belum terbukti per subjek** (p ≥ 0,20). Selisih itu hanya sekitar dua kali simpangan baku antar-*seed*.
2. **CE dipilih** berdasarkan MF1 validasi (82,5 vs 82,4). Selisih ini praktis seri, jadi CE dipertahankan karena lebih sederhana dan lebih stabil.
3. **Koreksi (K6).** "CE vs *focal*" ternyata mengubah dua hal sekaligus: bentuk *loss* dan bobot kelas. Keduanya dipisahkan di Fase 5.
4. Hanya 20 subjek berusia 25–34 tahun.

**Jembatan ke Fase 4.** Pengaturan model **dibekukan**, lalu model diuji pada seluruh 78 subjek.

---

## 8. Fase 4: benchmark 78 subjek (notebook 05)

### 8.1 Tujuan

Menjadi patokan utama proyek: model Fase 3 (CE tanpa bobot) diuji **tanpa penyetelan ulang** pada seluruh SC-78 (usia 25–101 tahun), dengan 10 *fold* yang identik dengan *baseline*.

**Mengapa dibekukan.** SC-20 adalah bagian dari SC-78. Bila pengaturan dipilih ulang setelah melihat hasil SC-20, angka SC-78 akan terlalu optimistis.

### 8.2 Sel utama

**Kode bersama.** Model, pelatihan, *fold*, dan statistik dipindah ke `src/sleep_dl.py`. Kesamaannya dengan notebook 04 dibuktikan oleh `tests/test_sleep_dl.py`: bobot awal, keluaran, dan satu pelatihan pendek identik bit demi bit. Alasannya, kode yang disalin antar-notebook pernah menjadi sumber kesalahan pada versi pertama.

**Pelatihan satu *fold*** dengan penghentian dini pada Macro-F1 validasi:

```python
def train_fold(train_recs, val_recs, cfg, seed):
    model = SleepNet(dropout=cfg["dropout"], **cfg.get("model", {}))
    optim = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    for epoch in range(1, cfg["max_epochs"] + 1):
        ...                                                   # satu putaran latih, mixed precision, grad clip
        val_mf1 = macro_f1_of(model, val_recs, cfg["seq_len"])
        if val_mf1 > best_mf1:
            best_mf1, best_state, wait = val_mf1, copy.deepcopy(model.state_dict()), 0
        elif (wait := wait + 1) >= cfg["patience"]:
            break
    model.load_state_dict(best_state)                         # bobot terbaik, bukan bobot terakhir
```

***Fold* identik dengan *baseline*.** Notebook 03 tidak menyimpan daftar *fold*-nya, jadi kesamaan dibuktikan dengan cara lain: MF1 *baseline* dihitung ulang per *fold* dengan pembagian baru, dan hasilnya harus sama dengan angka tersimpan (76,4 ± 2,4). Satu subjek saja berpindah *fold* hampir pasti mengubah angka itu.

**Uji berpasangan per subjek:**

```python
def paired(a, b, n_boot=10_000):
    d = (a - b).dropna().to_numpy()                                   # selisih per subjek
    boots = d[rng.integers(0, len(d), size=(n_boot, len(d)))].mean(axis=1)
    return {"mean diff": 100 * d.mean(), "CI": np.percentile(boots, [2.5, 97.5]) * 100,
            "better": (d > 0).sum(), "p": wilcoxon(d).pvalue}
```

### 8.3 Hasil

| | Akurasi | MF1 | κ | F1 Wake | F1 N1 | F1 N2 | F1 N3 | F1 REM |
|---|---|---|---|---|---|---|---|---|
| CNN + Bi-LSTM | 83,6 ± 0,4 | **78,0 ± 0,6** | 0,774 ± 0,005 | 93,2 | 52,7 | 85,0 | 73,7 | 85,6 |
| *Baseline* | 80,7 | 76,5 | 0,739 | 91,8 | 51,0 | 81,5 | 74,6 | 83,5 |
| Selisih | +3,0 | +1,6 | +0,035 | +1,4 | +1,7 | +3,6 | −0,9 | +2,1 |

Pelatihan memakan sekitar 2,8 jam GPU untuk tiga *seed*.

**Per subjek (n = 78).**

![Per subjek SC-78](../../results/figures/05_cnn_sc78_per_subject.png)

*Cara membaca:* panel kiri, titik di atas garis berarti CNN lebih baik untuk subjek itu. Panel kanan, selisih per subjek terhadap usia (tidak ada pola).

- CNN lebih baik pada **48 dari 78 subjek**, median +1,6 poin, Wilcoxon **p = 0,005**.
- Rerata selisih +1,06 dengan interval 95% [−0,26; +2,29], jadi **belum terbukti di atas nol**.
- Penyebabnya tiga kegagalan besar yang muncul di ketiga *seed*:

| Subjek | Usia | *Baseline* | CNN | Pola kesalahan CNN |
|---|---|---|---|---|
| 36 | 51 | 67,1 | 42,1 | REM tidak dikenali; N3 terbaca N2 |
| 17 | 31 | 69,5 | 54,1 | Wake terbaca REM dan N1 |
| 25 | 56 | 80,0 | 64,7 | N3 tidak pernah ditebak |

**Mengapa dua uji tampak bertentangan?** Wilcoxon memakai peringkat, sehingga tiga kegagalan hanya dihitung tiga peringkat negatif. *Bootstrap* memakai besar selisih, sehingga tiga selisih −15 sampai −25 poin menarik rerata turun. Keduanya benar. Kalimat yang aman untuk presentasi: *"CNN lebih baik untuk subjek tipikal, tetapi sesekali gagal parah."*

**Jenis kesalahan.**

![Matriks konfusi SC-78](../../results/figures/05_cnn_sc78_confusion.png)

*Cara membaca:* persentase per baris untuk *baseline* dan CNN. Sensitivitas N1 (−9,3) dan N3 (−11,4) CNN lebih rendah, tetapi *precision*-nya lebih tinggi:

| | Porsi sebenarnya | Porsi tebakan *baseline* | Porsi tebakan CNN | *Precision* *baseline* | *Precision* CNN |
|---|---|---|---|---|---|
| N1 | 11,0% | 14,9% | 10,2% | 44,3 | 54,8 |
| N3 | 6,7% | 8,5% | 6,6% | 66,7 | 74,2 |

*Baseline* berbobot kelas sehingga lebih sering menebak N1 dan N3 daripada porsi sebenarnya. Perbedaan sensitivitas ini terutama berasal dari **bobot kelas, bukan dari arsitektur**.

**Usia dan EMG bermasalah.**

| Usia | *Baseline* | CNN | Selisih |
|---|---|---|---|
| 25–39 | 79,0 | 80,4 | +1,4 |
| 40–59 | 73,2 | 72,7 | −0,5 |
| 60–79 | 71,2 | 72,4 | +1,2 |
| 80+ | 68,7 | 71,2 | +2,5 |

- Kedua model kehilangan sekitar 10 poin dari kelompok termuda ke tertua. Keunggulan CNN tidak bergantung pada usia (korelasi usia–selisih 0,07).
- Pada subjek 60 tahun ke atas, keunggulan CNN justru sedikit lebih besar pada rekaman EMG bermasalah (+3,3) daripada yang tidak (+1,1). Jadi rekaman bertanda tetap dipakai.

**Mengapa MF1 turun dari 80,1 (SC-20) ke 78,0?** Pada 20 subjek muda yang sama, model yang dilatih dengan sekitar 63 subjek justru lebih baik daripada yang dilatih dengan 17 subjek (80,8 vs 80,1; 14 dari 20 subjek; p = 0,03). Penurunannya berasal dari subjek uji SC-78 yang lebih sulit, bukan dari model yang memburuk.

![Kurva pelatihan SC-78](../../results/figures/05_cnn_sc78_training.png)

*Cara membaca:* MF1 validasi per putaran latih per *fold*. Putaran terbaik bermedian 5 (rentang 1–18), dan skor sering naik-turun 2 poin atau lebih. Pemilihan titik henti dengan 7–8 subjek validasi berisik.

### 8.4 Makna dan catatan jujur

1. **Jawaban sementara P1:** CNN lebih baik pada skor gabungan dan untuk kebanyakan subjek, tetapi rerata keunggulannya per subjek belum terbukti.
2. Tiga kegagalan besar belum diselidiki penyebabnya.
3. Untuk 20 subjek muda, angka ini tidak sepenuhnya bersih karena dipakai selama pengembangan. Untuk 58 subjek lainnya, angkanya bersih.
4. *Run* sempat terhenti karena RAM laptop penuh, lalu dilanjutkan dari *fold* tersimpan (`run_cv` menyimpan hasil setiap *fold*).

**Jembatan ke Fase 5.** Model bekerja, tetapi **mengapa**? Bagian mana yang benar-benar berperan?

---

## 9. Fase 5: ablasi (notebook 06)

### 9.1 Tujuan

Menjawab P2 dan P3: komponen mana yang benar-benar berperan? Caranya, setiap percobaan (lengan) mengubah **satu hal saja** terhadap model referensi Fase 3, lalu selisihnya diukur per subjek pada 20 subjek SC-20.

**Mengapa satu hal per lengan.** Di Fase 3, "CE vs *focal*" ternyata mengubah dua hal sekaligus. Ablasi dirancang agar kesalahan itu tidak terulang.

### 9.2 Sel utama

Daftar lengan ditulis eksplisit; setiap lengan adalah perubahan kecil terhadap konfigurasi referensi:

```python
ARMS = {   # nama: (pertanyaan, perubahan terhadap referensi)
    "ce":       ("referensi", dict(loss="ce")),
    "ce_w":     ("loss",      dict(loss="ce_w")),                       # CE + bobot kelas
    "focal_uw": ("loss",      dict(loss="focal_uw")),                   # focal tanpa bobot
    "focal":    ("loss",      dict(loss="focal")),                      # focal + bobot (notebook 04)
    "cnn_only": ("konteks",   dict(model=dict(temporal="none"))),       # Bi-LSTM dibuang
    "seq10":    ("jendela",   dict(seq_len=10)),                        # jumlah epoch per batch dijaga ~640
    "seq30":    ("jendela",   dict(seq_len=30)),
    "eeg_fpz":  ("modalitas", dict(model=dict(eeg_channels=[0], eog=False, emg=False))),
    "eeg_2ch":  ("modalitas", dict(model=dict(eog=False, emg=False))),
    "eeg_eog":  ("modalitas", dict(model=dict(emg=False))),
    "leak":     ("kebocoran", dict(loss="ce")),                         # dengan pembagian acak per epoch
}
for arm, (_, change) in ARMS.items():
    cfg = {**REFERENCE, **change}
    for seed in SEEDS:
        runs[(arm, seed)] = sd.run_cv(arm, cfg, seed, records, FOLDS, ABLATION_RUNS)
```

Lengan *loss* membentuk desain 2×2: γ (0 atau 2) × bobot kelas (tidak atau ya). Selisih setiap lengan terhadap referensi diuji berpasangan per subjek, lalu *p* dikoreksi Holm untuk 9 perbandingan:

```python
for arm in ARM_NAMES[1:]:
    rows[arm] = sd.paired(per_subject[arm], per_subject["ce"])
paired_table["p (Holm)"] = sd.holm(paired_table["p"])
```

### 9.3 Hasil utama

| Lengan | MF1 | Selisih per subjek (interval 95%) | *p* (Holm) |
|---|---|---|---|
| Referensi (CE tanpa bobot) | 80,1 ± 0,4 | | |
| CE berbobot | 80,7 ± 0,3 | +0,39 (−0,60; +1,36) | 1,00 |
| *Focal* tanpa bobot | 79,9 ± 0,2 | −0,42 (−1,42; +0,61) | 1,00 |
| *Focal* berbobot | 80,2 ± 0,9 | −0,07 (−1,13; +0,95) | 1,00 |
| **Tanpa Bi-LSTM** | **77,6 ± 0,1** | **−2,34 (−3,43; −1,37)** | **0,001** |
| Jendela 10 *epoch* | 80,1 ± 0,3 | +0,01 (−0,73; +0,79) | 1,00 |
| Jendela 30 *epoch* | 80,1 ± 0,8 | −0,03 (−0,76; +0,73) | 1,00 |
| EEG Fpz-Cz saja | 78,3 ± 0,4 | −1,75 (−3,21; −0,25) | 0,35 |
| EEG 2 kanal | 79,0 ± 0,3 | −1,19 (−2,36; +0,07) | 0,49 |
| EEG + EOG | 79,9 ± 0,1 | −0,11 (−0,93; +0,77) | 1,00 |

*Baseline* pada *epoch* yang sama: MF1 79,2.

**Temuan 1: hanya konteks waktu yang terbukti.**

![Konteks waktu](../../results/figures/06_ablation_context.png)

*Cara membaca:*
- Panel kiri: MF1 menurut jumlah *epoch* yang dilihat model sekaligus. Tanpa konteks (1 *epoch*), MF1 77,6, di bawah *baseline* (garis putus-putus). Dengan 10, 20, atau 30 *epoch*, MF1 sama di sekitar 80,1.
- Panel kanan: berapa kali hipnogram berganti tahap per jam. Tanpa Bi-LSTM, prediksi berganti 19,5 kali per jam, jauh lebih sering daripada pakar (12,3) dan *baseline* (15,1). Dengan Bi-LSTM, angkanya 10,6–11,5.

Tanpa Bi-LSTM, 17 dari 20 subjek memburuk, terutama pada N1, REM, dan Wake. **Lima menit konteks sudah cukup.**

**Temuan 2: *loss* dan bobot kelas tidak mengubah mutu keseluruhan.**

![Loss 2x2](../../results/figures/06_ablation_loss.png)

*Cara membaca:*
- Panel kiri: MF1 dan F1-N1 pada γ = 0 dan γ = 2, dengan dan tanpa bobot. Garis yang hampir datar dan sejajar berarti tidak ada efek γ maupun interaksi.
- Panel kanan: sensitivitas per tahap untuk keempat *loss*. Bobot kelas (batang lebih gelap) menaikkan sensitivitas N1 dari sekitar 50% ke 60% dan N3 dari 81% ke 85%, tetapi menurunkan N2.

| Efek (desain 2×2) | Selisih per subjek | *p* tanpa koreksi |
|---|---|---|
| Bobot kelas | +0,37 (−0,45; +1,26) | 0,76 |
| γ = 2 (*focal*) | −0,44 (−1,02; +0,13) | 0,23 |
| Interaksi | −0,04 (−1,28; +1,07) | 0,87 |

Bobot kelas hanya **menggeser ambang keputusan**: model lebih sering menebak N1 (6,0% ke sekitar 8% tebakan), sehingga sensitivitas N1 naik tetapi *precision*-nya turun dari sekitar 56% ke 48–50%. *Focal loss* tidak menambah apa pun di atas bobot kelas. Ini juga mengoreksi Fase 3: pergeseran N1/N3 yang dulu tampak sebagai efek *focal loss* sebenarnya berasal dari bobot kelas. Penjelasan teoretis mengapa *focal loss* tidak membantu pada ketimpangan sedang seperti ini ada di 2.7.

**Temuan 3: sinyal tambahan membantu, tetapi landai.**

![Tangga modalitas](../../results/figures/06_ablation_modality.png)

*Cara membaca:* garis biru adalah CNN + Bi-LSTM, garis abu-abu GBDT tanpa konteks, dan garis putus-putus *baseline* dengan konteks. Kenaikan CNN landai (78,3 → 79,0 → 79,9 → 80,1), sedangkan GBDT curam (68,4 → 72,5 → 75,1 → 76,6).

- Setelah koreksi, tidak ada model dengan sinyal lebih sedikit yang terbukti lebih buruk daripada model lengkap.
- EMG tidak menaikkan MF1 keseluruhan, tetapi menaikkan F1-REM 1,8 poin.
- **Kanal EEG kedua:** +0,57 poin (p = 0,26), tidak terbukti membantu maupun merugikan. Dua kanal tetap dipakai (K2).

**Temuan 4: kebocoran data pada model akhir (K3).**

| | Akurasi | MF1 | F1-N1 | κ |
|---|---|---|---|---|
| Per subjek (benar) | 85,1 | 80,4 | 54,2 | 0,796 |
| Acak per *epoch* (bocor) | 93,3 | 90,6 | 75,4 | 0,908 |

Pembagian acak menggelembungkan MF1 **+10,2 poin** pada CNN, lebih besar daripada pada *baseline* (+7,0). Model yang lebih besar terkena lebih parah; penyebabnya masih dugaan (menghafal ciri khas satu malam).

### 9.4 Makna dan catatan jujur

1. **Jawaban P2:** kekuatan model berasal dari **konteks waktu** (Bi-LSTM). *Loss*, bobot kelas, panjang jendela, dan jumlah sinyal tidak terbukti mengubah mutu keseluruhan.
2. **Jawaban P3:** skor yang dilaporkan dengan pembagian acak per *epoch* bisa menggelembung 7–10 poin.
3. Konfigurasi referensi (CE tanpa bobot, jendela 20) dipertahankan, karena tidak ada lengan yang terbukti lebih baik.
4. **Daya uji rendah.** Dengan 20 subjek, selisih di bawah sekitar 1 poin tidak terdeteksi. "Tidak signifikan" berarti "tidak terbukti", bukan "tidak berpengaruh".
5. Hanya usia 25–34 tahun. Percobaan konfirmasi pada 78 subjek tidak dijalankan (biaya sekitar dua kali lipat).
6. Total sekitar 13,6 jam GPU.

**Jembatan ke Fase 6.** Semua angka sejauh ini berasal dari dalam SC. Tes terakhir adalah data yang tidak pernah dipakai untuk keputusan apa pun.

---

## 10. Fase 6: uji eksternal Sleep Telemetry (notebook 07 dan 08)

### 10.1 Tujuan

Menjawab P4: apakah model yang dilatih hanya pada SC tetap akurat pada data dari perangkat lain, yang separuh malamnya di bawah pengaruh temazepam (obat tidur golongan benzodiazepin)?

- **Data uji:** 22 subjek ST, masing-masing satu malam placebo dan satu malam temazepam dengan urutan diacak (desain *crossover*).
- **Zero-shot:** tidak ada pelatihan, penyetelan, maupun pemilihan model yang memakai ST (K9).

Fase ini dibagi dua: notebook 07 menyiapkan data dan memeriksa kesetaraannya, notebook 08 menguji model.

### 10.2 Notebook 07: menyiapkan ST

**Pengolahan identik dengan SC.** Fungsi notebook 02 disalin tanpa perubahan. Kesetaraannya dibuktikan dengan memproses ulang satu rekaman SC: label dan EMG identik, dan selisih EEG/EOG paling besar 0,0078 (pembulatan `float16`).

**Langkah baru: tiruan *envelope* EMG.** Perangkat SC menyimpan EMG sebagai *envelope* 1 Hz, sedangkan ST menyimpannya mentah pada 100 Hz. Rantai olahan perangkat SC (tercatat di *header* berkas) ditiru di perangkat lunak:

```python
def emg_envelope(x):
    """EMG mentah 100 Hz -> envelope 1 Hz: high-pass 16 Hz, nilai mutlak, low-pass 0,7 Hz, rata-rata per detik."""
    hp = signal.sosfiltfilt(sos_emg_hp, x)            # Butterworth orde 4, 16 Hz
    env = signal.sosfiltfilt(sos_emg_lp, np.abs(hp))  # Butterworth orde 2, 0,7 Hz
    return env[:len(env) // 100 * 100].reshape(-1, 100).mean(axis=1)
```

**Aturan tambahan.** *Epoch* yang EEG-nya datar (sinyal hilang) diberi label −1. Ada 1.260 *epoch* seperti itu, hampir semuanya di tepi malam, dan hanya 62 yang semula berlabel Wake. Kondisi obat diambil dari tabel subjek resmi, bukan dari nama berkas. Hasilnya **42.405 *epoch* berlabel** (21.157 placebo, 21.248 temazepam).

**Komposisi tahap menurut pakar.**

| Kondisi | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| Placebo | 11,3 | 9,6 | 44,8 | 14,8 | 19,5 |
| Temazepam | 8,5 | 7,6 | 48,7 | 15,4 | 19,8 |

Menurut pakar, temazepam membuat tidur lebih stabil: Wake dan N1 berkurang, N2 bertambah.

**Pemeriksaan kesetaraan SC vs ST.**

![Spektrum SC vs ST](../../results/figures/07_st_vs_sc_spectra.png)

*Cara membaca:* baris atas EEG Fpz-Cz, baris bawah EOG; setiap kolom satu tahap tidur. Abu-abu SC, biru ST placebo, oranye ST temazepam.
- EEG ST berimpit dengan SC di semua tahap. Satu-satunya perbedaan jelas adalah puncak *spindle* 12–15 Hz pada N2 dan N3 yang menguat di bawah temazepam. Ini efek benzodiazepin yang sudah dikenal, bukan kesalahan pengolahan.
- EOG ST membawa lebih banyak aktivitas cepat di semua tahap.

| | SC | ST placebo | ST temazepam |
|---|---|---|---|
| Porsi daya *sigma* EEG pada N2 | 2,0% | 3,1% | 5,5% |
| AUC EMG Wake vs REM | 0,88 | 0,98 | 0,99 |
| Median EMG saat Wake (satuan IQR) | 0,28 | 1,48 | 1,64 |

**Kesimpulan notebook 07.** EEG setara penuh. EOG dan EMG masih informatif (EMG bahkan memisahkan Wake dari REM lebih tajam), tetapi skalanya bergeser. Karena itu notebook 08 menambahkan **model pembanding EEG saja**, untuk memisahkan efek pergeseran perangkat dari efek obat.

### 10.3 Notebook 08: menguji model

**Model akhir dilatih ulang**, karena validasi silang Fase 4 hanya menyimpan prediksi, bukan bobot. Pelatihannya memakai 70 subjek SC, dengan 8 subjek SC sebagai validasi untuk penghentian dini. Pengaturan sama persis dengan Fase 3–4.

```python
VARIANTS = {"full": {},                                         # EEG, EOG, EMG (model utama)
            "eeg":  {"model": dict(eog=False, emg=False)}}      # pembanding EEG saja
for variant in VARIANTS:
    for seed in [0, 1, 2]:
        model, info = final_model(variant, seed)                 # latih, atau muat bobot tersimpan
        probs[(variant, seed)] = sd.predict_probs(model, st_records, seq_len=20)
```

*Baseline* GBDT juga dilatih ulang pada data latih yang sama. Total pelatihan sekitar 45 menit GPU.

**Hasil keseluruhan.**

| Model | MF1 SC-78 | MF1 ST | Placebo | Temazepam | κ SC-78 | κ ST |
|---|---|---|---|---|---|---|
| CNN + Bi-LSTM | 78,0 ± 0,6 | **79,0 ± 0,5** | 78,2 | 79,7 | 0,774 | 0,761 |
| CNN EEG saja | – | 75,9 ± 1,2 | 75,6 | 76,1 | – | 0,714 |
| *Baseline* GBDT | 76,5 | 77,6 | 77,6 | 77,5 | 0,739 | 0,739 |

**Pembanding seusia.** Subjek ST jauh lebih muda (median 35 vs 57 tahun), jadi skor ST yang lebih tinggi perlu diperiksa:

| Umur | Subjek SC / ST | CNN SC-78 | CNN ST |
|---|---|---|---|
| 18–39 | 20 / 12 | 80,4 | 80,4 |
| 40–59 | 21 / 6 | 72,7 | 73,0 |
| 60–79 | 21 / 4 | 72,4 | 76,5 |

Dalam kelompok umur yang sama, hasilnya setara. Kesimpulan yang tepat: **model tidak kehilangan akurasi** saat pindah perangkat dan kondisi. Angka ST yang lebih tinggi berasal dari umur.

**Placebo vs temazepam, berpasangan per subjek.**

![Placebo vs temazepam](../../results/figures/08_st_placebo_vs_temazepam.png)

*Cara membaca:* satu garis tipis per subjek dari malam placebo ke malam temazepam, dan garis tebal adalah rerata. Panel kiri CNN lengkap, tengah CNN EEG saja, kanan GBDT. Perbedaan antarsubjek (sekitar 48–93) jauh lebih besar daripada efek obat.

| Perbandingan (n = 22) | Selisih | Interval 95% | Membaik | *p* | *p* (Holm) |
|---|---|---|---|---|---|
| Temazepam − placebo, CNN | +2,33 | −1,06; +5,68 | 13 | 0,18 | 0,53 |
| Temazepam − placebo, CNN EEG saja | +1,04 | −2,54; +4,51 | 12 | 0,52 | 1,00 |
| Temazepam − placebo, GBDT | +0,41 | −2,97; +3,80 | 13 | 0,85 | 1,00 |
| CNN − GBDT | +1,91 | +0,41; +3,68 | 14 | 0,036 | 0,14 |
| **CNN lengkap − CNN EEG saja** | **+3,17** | **+1,92; +4,45** | **20** | **0,00008** | **0,0004** |

**Di mana kesalahan berpindah.**

![Matriks konfusi ST](../../results/figures/08_st_confusion.png)

*Cara membaca:* panel kiri placebo, tengah temazepam, kanan selisihnya (biru berarti naik, merah turun). Di bawah temazepam, REM yang dikenali turun dari 85% ke 77%, dan REM yang ditebak N2 naik dari 11% ke 21%. Sebaliknya, N3 yang dikenali naik dari 81% ke 89%.

| Perubahan porsi tahap, temazepam − placebo (poin %) | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| Pakar | −2,6 | −2,1 | +3,9 | +0,5 | +0,3 |
| CNN | −3,3 | −1,9 | +5,9 | +0,7 | −1,5 |
| GBDT | −2,8 | −2,3 | +5,0 | +1,6 | −1,5 |

Model menangkap arah efek obat pada Wake, N1, dan N2, tetapi melebihkan kenaikan N2 dan menunjukkan penurunan REM yang tidak dicatat pakar. GBDT melakukan kesalahan yang sama, jadi ini sifat data, bukan kelemahan khusus CNN. Literatur mendukung tafsiran ini (lihat 2.11). Plante dkk. (2015) menemukan bahwa temazepam menaikkan daya pita *spindle* tanpa mengubah porsi REM (16,0% → 15,6%), sama dengan catatan pakar ST (19,5% → 19,8%). Jadi "REM berkurang" adalah artefak model. Dugaan mekanismenya: *spindle* yang menguat (penanda khas N2) ikut muncul di *epoch* REM. Dugaan ini belum diuji langsung.

**Per tahap.** F1-Wake lebih rendah di ST (83,9 vs 93,2 di SC-78), karena Wake hanya sekitar 10% *epoch* ST. Tanpa EOG dan EMG, F1-REM turun 7,8 poin (87,6 → 79,8). Ini sesuai fisiologi: REM dikenali dari gerakan mata dan otot yang lumpuh.

### 10.4 Makna dan catatan jujur

1. **Jawaban P4: model menggeneralisasi.** MF1 79,0 dan κ 0,761 di ST, setara dengan SC pada kelompok umur yang sama. Angka SC-78 tidak terlihat melebih-lebihkan kemampuan model.
2. **Temazepam tidak menurunkan akurasi, tetapi menggeser kesalahan.** Model aman untuk *staging* umum, tetapi belum cocok untuk mengukur efek obat tidur pada REM.
3. **EOG dan EMG tetap berguna walaupun skalanya bergeser** (+3,2 poin, terbukti). Dugaannya, normalisasi per rekaman membuat model membaca pola relatif di dalam satu malam.
4. **CNN unggul atas GBDT secara konsisten** (+1,9 di ST, +1,1 di SC-78), tetapi belum terbukti secara statistik pada keduanya.
5. **Batas:** 22 subjek; "eksternal" hanya dalam arti perangkat, kondisi, dan subjek (basis data, montase, dan aturan penilaian R&K masih sama); kelompok 60–79 tahun di ST hanya 4 subjek.

---

## 11. Sintesis: jawaban pertanyaan penelitian

### 11.1 Perjalanan angka

| Fase | Data | Model | MF1 | κ | Catatan |
|---|---|---|---|---|---|
| 2 | SC-20 | *Baseline* GBDT | 79,2 | 0,784 | Batas bawah |
| 3 | SC-20 | CNN + Bi-LSTM (CE) | 80,1 ± 0,4 | 0,795 | +0,64 per subjek, p = 0,475 |
| 2 | SC-78 | *Baseline* GBDT | 76,5 | 0,739 | Batas bawah utama |
| 4 | SC-78 | CNN + Bi-LSTM (CE) | 78,0 ± 0,6 | 0,774 | Lebih baik pada 48/78 subjek, p = 0,005 |
| 5 | SC-20 | Tanpa Bi-LSTM | 77,6 ± 0,1 | 0,769 | −2,34 per subjek, p Holm 0,001 |
| 5 | SC-20 | Pembagian bocor | 90,6 | 0,908 | +10,2 poin palsu |
| 6 | ST | CNN + Bi-LSTM | 79,0 ± 0,5 | 0,761 | Setara SC pada umur sama |
| 6 | ST | *Baseline* GBDT | 77,6 | 0,739 | CNN +1,91 per subjek, p Holm 0,14 |

### 11.2 Jawaban

**P1. Apakah CNN multi-cabang + Bi-LSTM lebih baik daripada *baseline*?**
Ya, pada skor gabungan dan untuk kebanyakan subjek, dan konsisten di tiga data:

| Data | Selisih per subjek | Bukti |
|---|---|---|
| SC-20 | +0,6 | Belum terbukti |
| SC-78 | +1,1 | 48 dari 78 subjek, Wilcoxon p = 0,005 |
| ST | +1,9 | 14 dari 22 subjek |

Namun rerata keunggulan per subjek belum terbukti secara statistik, karena model sesekali gagal parah pada subjek tertentu. Keunggulan itu kecil (1–2 poin) dibandingkan variasi antarsubjek.

Terhadap literatur dengan validasi per subjek dan data yang terbukti setara (3.3), model proyek setara dengan model terbitan, bukan jelas unggul:

| Model (SC-78) | MF1 | κ |
|---|---|---|
| AttnSleep, 3 *epoch* | 78,1 | 0,77 |
| MMASleepNet | 77,60 | 0,761 |
| SeqSleepNet | 76,3 | 0,76 |
| **CNN + Bi-LSTM proyek** | **78,0** | **0,774** |

F1-N1 proyek (52,7) termasuk yang tertinggi di antara model-model tersebut.

**P2. Komponen mana yang berperan?**
- **Terbukti: konteks waktu** (Bi-LSTM). Tanpa Bi-LSTM, MF1 turun 2,3 poin dan hipnogram menjadi terlalu terpecah. Lima menit konteks sudah cukup.
- ***Focal loss* tidak lebih baik daripada CE.** Bobot kelas hanya menukar sensitivitas dengan *precision* pada N1 dan N3.
- **Sinyal tambahan:** pada SC-20 manfaatnya kecil dan belum terbukti. Pada ST, EOG + EMG terbukti menambah 3,2 poin, terutama untuk REM.

**P3. Seberapa besar kebocoran menggelembungkan skor?**
Pembagian acak per *epoch* menambah 7 poin palsu pada *baseline* dan 10,2 poin pada CNN. Karena itu semua hasil proyek ini dinilai per subjek.

**P4. Apakah model bertahan pada data eksternal?**
Ya. Tanpa penyetelan, MF1 di ST 79,0, setara dengan SC pada kelompok umur yang sama. Obat tidur tidak menurunkan akurasi keseluruhan, tetapi membuat REM lebih sering terbaca N2. Akibatnya, model akan bias bila dipakai untuk mengukur efek obat terhadap REM.

### 11.3 Konfigurasi model akhir

| Aspek | Pilihan akhir | Dasar |
|---|---|---|
| Masukan | EEG Fpz-Cz + Pz-Oz, EOG, EMG *envelope*; jendela 20 *epoch* | K2, K8, K9 |
| Arsitektur | 3 cabang CNN (dua skala untuk EEG/EOG) + Bi-LSTM 2 lapis; 1.089.477 parameter | K6 |
| *Loss* | *Cross-entropy* tanpa bobot kelas (rancangan awal: *focal loss*) | K6, K8 |
| Pelatihan | AdamW 0,001, *cosine*, penghentian dini pada MF1 validasi, 3 *seed* | K6, K7 |
| Evaluasi | Per subjek; MF1 dan κ; uji berpasangan dengan koreksi Holm | K5, K7 |

### 11.4 Satu kalimat untuk penutup presentasi

> Model CNN multimodal + Bi-LSTM mencapai MF1 78,0 pada 78 subjek dan 79,0 pada data eksternal tanpa penyetelan, unggul konsisten 1–2 poin atas *baseline* fitur manual. Kekuatannya terutama berasal dari konteks waktu, dan di bawah obat tidur model cenderung keliru membaca REM sebagai N2.

---

## 12. Keterbatasan dan pekerjaan lanjutan

### 12.1 Keterbatasan

| Keterbatasan | Dampak | Fase |
|---|---|---|
| Keunggulan atas *baseline* belum terbukti pada rerata per subjek | Klaim harus "lebih baik untuk kebanyakan subjek", bukan "lebih baik" | 3, 4, 6 |
| Tiga kegagalan besar di SC-78 belum diselidiki | Model belum andal untuk setiap orang | 4 |
| Ablasi hanya pada 20 subjek berusia 25–34 tahun; daya uji rendah | Efek di bawah sekitar 1 poin tidak terdeteksi | 5 |
| Pengaturan tidak disetel (jendela, laju belajar, dan lainnya) | Angka mungkin bukan yang terbaik yang bisa dicapai | 3–6 |
| Penghentian dini dengan 7–8 subjek validasi berisik | Titik henti sebagian kebetulan | 4, 6 |
| *Baseline* berbobot kelas, CNN tidak | Perbandingan N1/N3 tidak setara | 2, 4 |
| Normalisasi memakai statistik seluruh malam | Belum bisa dipakai waktu nyata | 1 |
| "Eksternal" hanya beda perangkat, kondisi, dan subjek | Pusat tidur lain mungkin memberi hasil lain | 6 |
| Tiruan *envelope* EMG ST tidak identik dengan perangkat asli | Skala EMG ST bergeser | 6 |
| Beberapa penjelasan masih dugaan (kebocoran pada model besar, REM → N2 lewat *spindle*) | Belum boleh disampaikan sebagai temuan | 5, 6 |

### 12.2 Pekerjaan lanjutan

1. Menyelidiki tiga subjek yang gagal: sinyal mentah, artefak, dan normalisasi.
2. Menjalankan ablasi konteks dan *loss* pada 78 subjek untuk konfirmasi.
3. Membuat titik henti lebih stabil, misalnya dengan merata-ratakan bobot beberapa putaran terakhir.
4. Menguji dugaan REM → N2: apakah *epoch* REM yang salah memang memuat aktivitas *spindle*?
5. Uji eksternal pada basis data lain (montase dan pakar berbeda).
6. Normalisasi yang bisa dipakai waktu nyata (statistik bergulir).

---

## 13. Antisipasi pertanyaan lintas fase

**"Kenapa tidak memakai semua 197 rekaman untuk melatih?"**
ST berbeda dalam perangkat, subjek, dan obat. Kalau dicampur, tidak ada lagi data yang bisa menguji generalisasi secara jujur.

**"Kenapa Macro-F1, bukan akurasi?"**
Kelas tidak seimbang. Akurasi bisa tinggi hanya dengan benar pada Wake dan N2, sedangkan Macro-F1 memberi bobot yang sama pada kelima tahap.

**"Kenapa hasilnya lebih rendah daripada makalah yang melaporkan MF1 di atas 80?"**
Angka di literatur bergantung pada berapa lama Wake yang disertakan, jumlah subjek, dan cara membagi data. Proyek ini memakai *trimming* 30 menit, 78 subjek termasuk lanjut usia, dan pembagian per subjek. Pembagian acak per *epoch* saja bisa menambah 7–10 poin (Fase 2 dan 5).

Angka di atas 80 umumnya berasal dari SC-20, yang subjeknya muda (MMASleepNet 82,65; proyek ini 80,1). Angka setinggi 92–94% berasal dari subjek sedikit tanpa validasi silang (Zhu dkk. 2025; Zhao dkk. 2022). Pada SC-78 dengan validasi per subjek, model-model terbitan berkumpul di 75–78 (3.3), dan proyek ini berada di 78,0.

**"Rancangan awal memakai *focal loss*. Kenapa akhirnya *cross-entropy*?"**
Desain 2×2 di Fase 5 menunjukkan *focal loss* tidak menambah mutu (−0,44, p = 0,23). CE lebih sederhana dan lebih stabil antar-*seed*.

**"Kalau keunggulan atas *baseline* belum terbukti, apa nilai *deep learning* di sini?"**
- CNN lebih baik untuk kebanyakan subjek di dua data.
- Keunggulannya konsisten di tiga data.
- CNN memberi hipnogram yang lebih mirip pakar (lebih sedikit pergantian tahap palsu).
- CNN lebih tahan terhadap hilangnya sinyal.

Yang belum terbukti hanya rerata selisih per subjek, karena ada beberapa kegagalan parah.

**"Apakah ada kebocoran data?"**
Tidak, karena tiga hal:
- subjek latih, validasi, dan uji dipisahkan dan diperiksa otomatis;
- jendela tidak melintasi rekaman;
- semua pemilihan (*loss*, titik henti) memakai data validasi.

Besarnya efek kebocoran juga diukur langsung (Fase 2 dan 5) sebagai pembanding.

**"Kenapa tiga *seed*?"**
Selisih antar-*seed* bisa mencapai 1,7 poin, sebesar selisih model dengan *baseline*. Tanpa pengulangan, selisih kecil tidak bisa ditafsirkan.

**"Apakah model bisa dipakai di klinik?"**
Belum. Model sesekali gagal parah pada subjek tertentu, belum diuji di pusat tidur lain, dan normalisasinya memerlukan rekaman satu malam penuh. Model ini paling cocok sebagai alat bantu yang hasilnya tetap diperiksa pakar.

---

## 14. Lampiran

### 14.1 Notebook dan keluaran

| Fase | Notebook | Grafik utama | Tabel utama | Waktu jalan |
|---|---|---|---|---|
| EDA | `01_eda.ipynb` | `01_*.png` (4) | `01_dataset_overview.csv` | ±20 detik |
| 1 | `02_preprocessing.ipynb` | `02_*.png` (7) | `02_cache_manifest.csv` | ±6 menit |
| 2 | `03_baseline.ipynb` | `03_*.png` (4) | `03_baseline_*.csv` | ±25 menit |
| 3 | `04_cnn_bilstm_sc20.ipynb` | `04_cnn_sc20_*.png` (4) | `04_cnn_sc20_*.csv` | ±2,8 jam GPU |
| 4 | `05_cnn_bilstm_sc78.ipynb` | `05_cnn_sc78_*.png` (3) | `05_cnn_sc78_*.csv` | ±2,8 jam GPU |
| 5 | `06_ablasi_sc20.ipynb` | `06_ablation_*.png` (3) | `06_ablation_*.csv` | ±13,6 jam GPU |
| 6 | `07_preprocessing_st.ipynb` | `07_st_vs_sc_spectra.png` | `07_st_manifest.csv` | ±2 menit |
| 6 | `08_uji_eksternal_st.ipynb` | `08_st_*.png` (2) | `08_*.csv` | ±45 menit GPU |

Kode bersama ada di `src/sleep_dl.py` dan dibuktikan setara dengan notebook 04 oleh `tests/test_sleep_dl.py`. Pembaca EDF ada di `scripts/edfx_eda.py`. Pembaca ini ditulis sendiri karena MNE mengubah EMG 1 Hz menjadi 100 Hz secara otomatis.

### 14.2 Keputusan desain

| Kode | Isi singkat |
|---|---|
| K1 | *Epoch* tanpa label di dalam jendela diberi −1: tetap sebagai konteks, tidak dinilai |
| K2 | Dua kanal EEG dipertahankan (kanal kedua +0,57, tidak terbukti) |
| K3 | Kebocoran pada model akhir: +10,2 poin |
| K4 | EMG: *robust scaling*, batas ±20, lalu `arcsinh` |
| K5 | Rancangan *baseline*: 33 fitur + konteks ±2, GBDT berbobot, validasi per subjek |
| K6 | Rancangan model Fase 3 dan koreksi pembandingan CE vs *focal* |
| K7 | Benchmark SC-78 dengan konfigurasi beku dan *fold* identik |
| K8 | Rancangan dan hasil ablasi |
| K9 | Uji eksternal ST: *zero-shot*, tiruan *envelope* EMG, pembanding EEG saja |

### 14.3 Istilah singkat

| Istilah | Arti |
|---|---|
| *Epoch* | Potongan sinyal 30 detik, satuan penilaian tahap tidur |
| Putaran latih | Satu kali lewat seluruh data latih |
| *Trimming* | Menyisakan periode tidur ±30 menit |
| *Robust scaling* | (x − median) / IQR, tahan terhadap artefak |
| Macro-F1 (MF1) | Rerata F1 lima tahap dengan bobot sama |
| κ (Cohen's kappa) | Kesepakatan dengan pakar, dikoreksi kebetulan |
| *Fold* | Satu pembagian data latih, validasi, dan uji |
| *Seed* | Angka awal pengacak; pelatihan diulang dengan *seed* berbeda |
| *Bootstrap* | Pengambilan ulang subjek secara acak untuk membuat interval kepercayaan |
| Wilcoxon | Uji berpasangan berbasis peringkat selisih |
| Koreksi Holm | Penyesuaian *p* bila ada beberapa perbandingan sekaligus |
| *Zero-shot* | Diuji pada data baru tanpa pelatihan atau penyetelan pada data itu |
| *Envelope* EMG | Naik-turunnya tegangan otot, satu nilai per detik |

### 14.4 Rujukan

Tanda di akhir setiap entri menunjukkan status verifikasi untuk catatan ini:
- **[B]** dibaca ulang dari sumber asli;
- **[U]** diverifikasi pada UTS AI706;
- **[A]** abstrak atau metadata saja;
- **[K]** dari tabel kelompok, belum dibaca ulang;
- **[S]** rujukan standar atau buku teks.

**Dataset dan standar penilaian**
- Kemp, B., Zwinderman, A. H., Tuk, B., Kamphuisen, H. A. C., & Oberyé, J. J. L. (2000). Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE Trans. Biomed. Eng.*, 47(9), 1185–1194. doi:10.1109/10.867928 [B]
- Kemp, B. (2013). Sleep-EDF Database Expanded (v1.0.0). PhysioNet. doi:10.13026/C2X676 [B]
- Mourtazaev, M. S., Kemp, B., Zwinderman, A. H., & Kamphuisen, H. A. C. (1995). Age and gender affect different characteristics of slow waves in the sleep EEG. *Sleep*, 18(7), 557–564. [A]
- van Sweden, B., Kemp, B., Kamphuisen, H. A. C., & van der Velde, E. A. (1990). Alternative electrode placement in (automatic) sleep scoring (Fpz-Cz/Pz-Oz versus C4-A1/C3-A2). *Sleep*, 13(3), 279–283. [A]
- Rechtschaffen, A., & Kales, A. (1968). *A manual of standardized terminology, techniques and scoring system for sleep stages of human subjects*. UCLA Brain Information Service. [S]
- Iber, C., Ancoli-Israel, S., Chesson, A., & Quan, S. F. (2007). *The AASM Manual for the Scoring of Sleep and Associated Events*. American Academy of Sleep Medicine. [S]
- Rosenberg, R. S., & Van Hout, S. (2013). The American Academy of Sleep Medicine inter-scorer reliability program: sleep stage scoring. *J. Clin. Sleep Med.*, 9(1), 81–87. doi:10.5664/jcsm.2350 [B]
- Ohayon, M. M., Carskadon, M. A., Guilleminault, C., & Vitiello, M. V. (2004). Meta-analysis of quantitative sleep parameters from childhood to old age in healthy individuals. *Sleep*, 27(7), 1255–1273. [S]

**Model *sleep staging***
- Supratak, A., Dong, H., Wu, C., & Guo, Y. (2017). DeepSleepNet: a model for automatic sleep stage scoring based on raw single-channel EEG. *IEEE TNSRE*, 25(11), 1998–2008. doi:10.1109/TNSRE.2017.2721116 [B]
- Phan, H., Andreotti, F., Cooray, N., Chén, O. Y., & De Vos, M. (2019). SeqSleepNet: end-to-end hierarchical recurrent neural network for sequence-to-sequence automatic sleep staging. *IEEE TNSRE*, 27(3), 400–410. doi:10.1109/TNSRE.2019.2896659 [A]
- Supratak, A., & Guo, Y. (2020). TinySleepNet: an efficient deep learning model for sleep stage scoring based on raw single-channel EEG. *Proc. IEEE EMBC*, 641–644. doi:10.1109/EMBC44109.2020.9176741 [A]
- Zhu, T., Luo, W., & Yu, F. (2020). Convolution- and attention-based neural network for automated sleep stage classification. *Int. J. Environ. Res. Public Health*, 17(11), 4152. doi:10.3390/ijerph17114152 [U]
- Eldele, E., Chen, Z., Liu, C., Wu, M., Kwoh, C.-K., Li, X., & Guan, C. (2021). An attention-based deep learning approach for sleep stage classification with single-channel EEG. *IEEE TNSRE*, 29, 809–818. doi:10.1109/TNSRE.2021.3076234 [B]
- Fu, M., dkk. (2021). Deep learning in automatic sleep staging with a single channel electroencephalography. *Front. Physiol.*, 12, 628502. doi:10.3389/fphys.2021.628502 [U]
- Jia, Z., Lin, Y., Wang, J., Wang, X., Xie, P., & Zhang, Y. (2021). SalientSleepNet: multimodal salient wave detection network for sleep staging. *Proc. IJCAI 2021*. [K]
- Duan, L., Li, M., Wang, C., Qiao, Y., Wang, Z., Sha, S., & Li, M. (2021). A novel sleep staging network based on data adaptation and multimodal fusion. *Front. Hum. Neurosci.*, 15, 727139. doi:10.3389/fnhum.2021.727139 [B]
- Pathak, S., Lu, C., Nagaraj, S. B., van Putten, M., & Seifert, C. (2021). STQS: interpretable multi-modal spatial-temporal-sequential model for automatic sleep scoring. *Artif. Intell. Med.*, 114, 102038. doi:10.1016/j.artmed.2021.102038 [K]
- Liu, C., Yin, Y., Sun, Y., & Ersoy, O. K. (2022). Multi-scale ResNet and BiGRU automatic sleep staging based on attention mechanism. *PLOS ONE*, 17(6), e0269500. doi:10.1371/journal.pone.0269500 [U]
- Zheng, Y., Luo, Y., Zou, B., Zhang, L., & Li, L. (2022). MMASleepNet: a multimodal attention network based on electrophysiological signals for automatic sleep staging. *Front. Neurosci.*, 16, 973761. doi:10.3389/fnins.2022.973761 [B]
- Zhao, D., Jiang, R., Feng, M., Yang, J., Wang, Y., Hou, X., & Wang, X. (2022). A deep learning algorithm based on 1D CNN-LSTM for automatic sleep staging. *Technol. Health Care*, 30(2), 323–336. doi:10.3233/THC-212847 [B]
- Li dkk. (2022). A deep learning method approach for sleep stage classification with EEG spectrogram. *Int. J. Environ. Res. Public Health*, 19(10), 6322. doi:10.3390/ijerph19106322 [K]
- Efe, E., & Özşen, S. (2023). CoSleepNet: automated sleep staging using a hybrid CNN-LSTM network on imbalanced EEG-EOG datasets. *Biomed. Signal Process. Control*, 80, 104299. doi:10.1016/j.bspc.2022.104299 [A]
- Satapathy, S. K., Brahma, B., Panda, B., Barsocchi, P., & Bhoi, A. K. (2024). Machine learning-empowered sleep staging classification using multi-modality signals. *BMC Med. Inform. Decis. Mak.*, 24. doi:10.1186/s12911-024-02522-2 [K]
- Zhang, Z., Lin, B.-S., Peng, C.-W., & Lin, B.-S. (2024). Multi-modal sleep stage classification with two-stream encoder-decoder. *IEEE TNSRE*, 32. doi:10.1109/TNSRE.2024.3394738 [K]
- Zhu dkk. (2025). Research on sleep stage classification of electroencephalogram signals based on CNN and LSTM. IEEE (konferensi), dokumen 10960449. [K]

**Tinjauan**
- Loh, H. W., dkk. (2020). Automated detection of sleep stages using deep learning techniques: a systematic review of the last decade (2010–2020). *Appl. Sci.*, 10(24), 8963. doi:10.3390/app10248963 [U]
- Liu dkk. (2024). Automatic sleep stage classification using deep learning: signals, data representation, and neural networks. *Artif. Intell. Rev.*, 57. doi:10.1007/s10462-024-10926-9 [K]
- Phan, H., & Mikkelsen, K. (2022). Automatic sleep staging of EEG signals: recent development, challenges, and future directions. *Physiol. Meas.*, 43(4), 04TR01. doi:10.1088/1361-6579/ac6049 [B]

**Metode, validasi, dan statistik**
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Comput.*, 9(8), 1735–1780. [S]
- Schuster, M., & Paliwal, K. K. (1997). Bidirectional recurrent neural networks. *IEEE Trans. Signal Process.*, 45(11), 2673–2681. [S]
- Lin, T.-Y., Goyal, P., Girshick, R., He, K., & Dollár, P. (2017). Focal loss for dense object detection. *Proc. ICCV*, 2980–2988. [S]
- Loshchilov, I., & Hutter, F. (2019). Decoupled weight decay regularization (AdamW). *Proc. ICLR*. [S]
- Hjorth, B. (1970). EEG analysis based on time domain properties. *Electroencephalogr. Clin. Neurophysiol.*, 29(3), 306–310. [S]
- Saeb, S., Lonini, L., Jayaraman, A., Mohr, D. C., & Kording, K. P. (2017). The need to approximate the use-case in clinical machine learning. *GigaScience*, 6(5), gix019. doi:10.1093/gigascience/gix019 [B]
- Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics*, 33(1), 159–174. [S]
- Efron, B. (1979). Bootstrap methods: another look at the jackknife. *Ann. Stat.*, 7(1), 1–26. [S]
- Wilcoxon, F. (1945). Individual comparisons by ranking methods. *Biometrics Bull.*, 1(6), 80–83. [S]
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scand. J. Stat.*, 6(2), 65–70. [S]

**Farmakologi (Fase 6)**
- Plante, D. T., Goldstein, M. R., Cook, J. D., Smith, R., Riedner, B. A., Rumble, M. E., Jelenchick, L., Roth, A., Tononi, G., Benca, R. M., & Peterson, M. J. (2015). Effects of oral temazepam on sleep spindles during non-rapid eye movement sleep: a high-density EEG investigation. *Eur. Neuropsychopharmacol.*, 25(10), 1600–1610. doi:10.1016/j.euroneuro.2015.06.005 [B]
- Plante, D. T., Goldstein, M. R., Cook, J. D., dkk. (2016). Efek temazepam oral pada gelombang lambat tidur NREM (EEG densitas tinggi, dataset yang sama dengan Plante dkk. 2015). *Int. J. Psychophysiol.*, 101, 25–32. doi:10.1016/j.ijpsycho.2016.01.003 [A]
