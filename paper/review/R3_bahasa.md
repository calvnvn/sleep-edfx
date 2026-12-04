# R3 — Telaah Bahasa dan Keterbacaan

## Pengantar

Telaah ini mencakup `bagian/00_abstrak.tex`–`07_pernyataan.tex` (termasuk abstrak Inggris) dan keterangan tabel di `tabel/*.tex`. Sebagai pembanding, teks hasil kompilasi `main.pdf` juga diperiksa. Sudut pandang yang dipakai adalah pembaca yang paham dasar *machine learning* tetapi tidak ikut proyek.

Secara umum, naskah sudah rapi. Kalimatnya pendek dan langsung, angka konsisten memakai format Indonesia, tidak ada frasa terlarang, tidak ada kata ganti orang pertama, dan tidak ada kode internal proyek pada teks yang tercetak (kode hanya muncul di komentar LaTeX). Pemiringan istilah asing juga hampir lengkap. Masalah yang tersisa terutama menyangkut lima hal:

1. urutan definisi: beberapa singkatan dan istilah dipakai sebelum didefinisikan;
2. beberapa paragraf yang terlalu panjang;
3. abstrak Inggris;
4. sejumlah kata ragam lisan dan terjemahan kaku;
5. beberapa istilah glosarium yang belum disertai padanan Inggrisnya.

Catatan teknis: keterangan dan isi tabel dibangkitkan oleh skrip pembangkit tabel (lihat komentar baris 1 tiap berkas tabel). Karena itu, perbaikan untuk `tabel/*.tex` harus dilakukan di skrip tersebut, bukan langsung di berkas `.tex`.

Nomor baris mengacu pada berkas sumber saat telaah ini ditulis. Bila beberapa temuan menyentuh kalimat yang sama, hal itu disebutkan di temuan yang bersangkutan.

---

## R3-01 — \MF{} dipakai jauh sebelum didefinisikan

- **Tingkat:** sedang
- **Lokasi:** `01_pendahuluan.tex` b.8 "F1 untuk N1 tetap jauh di bawah \MF{}"; `02_tinjauan.tex` b.6, 10, 18, 22 (MF1 dipakai berulang). Definisinya baru muncul di `03_metode.tex` b.70 "\eng{macro}-F1 (\MF{})" dan b.79.
- **Masalah:** Pembaca bertemu "MF1" di Pendahuluan dan di seluruh Tinjauan Pustaka tanpa tahu kepanjangannya.
- **Perbaikan:**
  - `01_pendahuluan.tex` b.8 (atau di dalam teks pengganti R3-04): ganti `F1 untuk N1 tetap jauh di bawah \MF{} pada semua model pembanding,` menjadi
    `F1 untuk N1 tetap jauh di bawah \eng{macro-F1} (\MF{}, rerata F1 kelima kelas dengan bobot sama) pada semua model pembanding,`
  - `03_metode.tex` b.70: karena singkatan sudah didefinisikan di Pendahuluan, kalimat ini cukup memakai \MF{} (teks pengganti lengkapnya ada di R3-05).

## R3-02 — SC, ST, SC-20, dan SC-78 dipakai di Tinjauan Pustaka sebelum didefinisikan

- **Tingkat:** sedang
- **Lokasi:** `02_tinjauan.tex` b.6 "Pada SC-20 model ini mencapai…", "Pada SC-78 tanpa pralatih…", b.10 "pada SC-78", b.18 "77,26 pada SC-78". Definisinya baru ada di `03_metode.tex` b.16 dan b.20.
- **Masalah:** Glosarium menetapkan bahwa SC dan ST didefinisikan saat pertama kali muncul. Pembaca di luar proyek belum tahu bahwa SC-20 dan SC-78 adalah himpunan baku dalam literatur.
- **Perbaikan:** di `01_pendahuluan.tex` b.10, ganti `pada PhysioNet Sleep-EDF Expanded. Empat pertanyaan penelitian dirumuskan:` menjadi
  `pada PhysioNet Sleep-EDF Expanded, yang memuat studi Sleep Cassette (SC) dan Sleep Telemetry (ST). Dalam literatur, data SC lazim dipakai dalam dua himpunan, yaitu SC-20 (20 subjek pertama) dan SC-78 (seluruh 78 subjek). Empat pertanyaan penelitian dirumuskan sebagai berikut.`

## R3-03 — Singkatan lain belum dijabarkan saat pertama kali muncul

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**

  | Lokasi | Teks sekarang | Teks pengganti |
  |---|---|---|
  | `01_pendahuluan.tex` b.4 | `Meta-analisis terbaru memperkirakan κ antarpakar 0,76` | `Meta-analisis terbaru memperkirakan koefisien κ Cohen antarpakar sebesar 0,76` |
  | `01_pendahuluan.tex` b.6 | `umumnya CNN, dan pengode urutan, umumnya RNN,` | `umumnya \eng{convolutional neural network} (CNN), dan pengode urutan, umumnya \eng{recurrent neural network} (RNN),` |
  | `01_pendahuluan.tex` b.8 | `Sebagian besar studi memakai EEG saja` … `Pemakaian EEG, EOG, dan EMG sekaligus` | `Sebagian besar studi memakai elektroensefalogram (EEG) saja` … `Pemakaian EEG, elektrookulogram (EOG), dan elektromiogram (EMG) sekaligus` (sudah tercakup dalam R3-04) |
  | `01_pendahuluan.tex` b.10 | `yang digabung dengan Bi-LSTM,` | `yang digabung dengan \eng{bidirectional long short-term memory} (Bi-LSTM),` |
  | `01_pendahuluan.tex` b.25 | `IK \eng{bootstrap}` | `interval kepercayaan \eng{bootstrap}` (singkatan IK baru didefinisikan di Metode b.81) |
  | `02_tinjauan.tex` b.22 | `dari basis data MASS` | `dari basis data Montreal Archive of Sleep Studies (MASS)` |
  | `03_metode.tex` b.49 | `Sebagai pembanding tanpa \eng{deep learning}, setiap \eng{epoch} diringkas menjadi 33 fitur yang mengikuti ciri penilaian tahap tidur.` | `Sebagai pembanding tanpa \eng{deep learning}, dipakai \eng{gradient-boosted decision trees} (GBDT) dengan fitur buatan tangan. Setiap \eng{epoch} diringkas menjadi 33 fitur yang mengikuti ciri penilaian tahap tidur.` |
  | `03_metode.tex` b.40 | `Dari empat cara yang dibandingkan, cara ini memberi distribusi paling simetris (kemiringan −0,874) dan daya pisah Wake–REM tertinggi (AUC 0,850, dibandingkan 0,842 pada data mentah).` | `Dari empat cara yang dibandingkan (data mentah, logaritma, \eng{robust scaling}, serta \eng{robust scaling} dengan $\operatorname{arcsinh}$), cara terakhir memberi distribusi paling simetris (kemiringan atau \eng{skewness} −0,874) dan daya pisah Wake–REM tertinggi (luas di bawah kurva ROC atau AUC 0,850, dibandingkan 0,842 pada data mentah).` |

- **Masalah:** GBDT tidak pernah dijabarkan; di abstrak hanya disebut "\eng{gradient boosting}". "Empat cara" disebut tanpa dirinci. κ dan IK juga dipakai sebelum didefinisikan.

## R3-04 — Paragraf "lima celah" terlalu panjang dan memuat lima gagasan

- **Tingkat:** sedang
- **Lokasi:** `01_pendahuluan.tex` b.8 "Pertama, \textit{celah modalitas}. … yang mengendalikan perbedaan perangkat dan usia." (13 kalimat)
- **Masalah:** Paragraf ini melanggar aturan "satu gagasan pokok per paragraf, 3–6 kalimat" dan berat dibaca. Di dalamnya juga ada beberapa masalah lain:
  - \MF{} dan EEG/EOG/EMG belum didefinisikan;
  - kebocoran data belum disertai padanan Inggrisnya;
  - "titik henti" belum dijelaskan;
  - anak kalimat pada kalimat terakhir ambigu: "rekaman … yang mengendalikan" seolah-olah rekamannya yang mengendalikan.

  Karena pertanyaan penelitian sudah disajikan sebagai daftar, celah juga lebih jelas bila disajikan sebagai daftar.
- **Perbaikan:** di b.6, ganti kalimat terakhir `Meskipun banyak model telah diusulkan, literatur yang ditinjau masih menyisakan lima celah.` menjadi `Meskipun banyak model telah diusulkan, literatur yang ditinjau masih menyisakan lima celah berikut.` Lalu ganti seluruh b.8 dengan teks di bawah. Teks ini sudah memuat perbaikan R3-01, R3-03, dan R3-05 untuk bagian ini.

```latex
\begin{itemize}
\item \textit{Celah modalitas.} Sebagian besar studi memakai elektroensefalogram (EEG) saja; dalam satu tinjauan sistematis, hanya sekitar seperempat studi yang memakai campuran sinyal~\cite{loh2020automated}. Pemakaian EEG, elektrookulogram (EOG), dan elektromiogram (EMG) sekaligus masih jarang~\cite{zheng2022mmasleepnet,pathak2021stqs}, padahal EOG dan EMG menjadi penentu utama tahap REM.
\item \textit{Celah kelas minoritas.} F1 untuk N1 tetap jauh di bawah \eng{macro-F1} (\MF{}, rerata F1 kelima kelas dengan bobot sama) pada semua model pembanding, walaupun cara penanganan ketimpangan kelas beragam, mulai dari \eng{oversampling} dan \eng{cross-entropy} berbobot sampai \eng{focal loss}~\cite{supratak2017deepsleepnet,eldele2021attention,duan2021novel,efe2023cosleepnet}.
\item \textit{Celah arsitektur.} Model makin kompleks~\cite{jia2021salientsleepnet,phan2022xsleepnet,pradeepkumar2024toward}, tetapi kontribusi tiap komponen jarang diisolasi dengan protokol yang seragam, dan Transformer tidak otomatis unggul tanpa pralatih pada data besar~\cite{phan2022sleeptransformer}.
\item \textit{Celah validasi.} Kebocoran data (\eng{data leakage}), yaitu terbawanya informasi data uji ke dalam pelatihan, menggelembungkan skor, misalnya bila data dibagi per \eng{epoch} atau per rekaman~\cite{saeb2017need,kapoor2023leakage}. Sebagian studi \eng{sleep staging} juga memilih titik penghentian pelatihan berdasarkan data uji atau tidak memakai validasi silang~\cite{li2022deep,zhao2022deep}.
\item \textit{Celah generalisasi.} Studi lintas data umumnya melatih atau menyetel ulang model dengan data sasaran~\cite{perslev2021usleep,phan2021towards}. Dalam literatur yang ditinjau, belum ditemukan uji \eng{zero-shot}, yaitu pengujian tanpa pelatihan atau penyetelan ulang pada data sasaran, yang memakai rekaman di bawah pengaruh obat tidur sekaligus mengendalikan perbedaan perangkat dan usia.
\end{itemize}
```

## R3-05 — Istilah glosarium belum disertai padanan atau belum konsisten

- **Tingkat:** sedang
- **Lokasi dan perbaikan:**
  1. **Kebocoran data (\eng{data leakage}).** Padanan Inggrisnya tidak pernah muncul di naskah Indonesia. Perbaikan untuk kemunculan pertama ada di R3-04 (Celah validasi). Selain itu, di `01_pendahuluan.tex` b.14 (P3), ganti `Seberapa besar skor menggelembung bila data dibagi dengan cara yang bocor?` menjadi `Seberapa besar skor menggelembung bila data dibagi per \eng{epoch} sehingga terjadi kebocoran data?`
  2. **Penghentian dini (\eng{early stopping}).** Padanan Inggrisnya tidak pernah muncul. Di `03_metode.tex` b.70, ganti `Pelatihan berlangsung paling lama 30 putaran latih dan dihentikan dini bila \eng{macro}-F1 (\MF{}) pada subjek validasi tidak membaik selama 6 putaran; bobot dengan \MF{} validasi terbaik yang dipakai.` menjadi
     `Pelatihan berlangsung paling lama 30 putaran latih dengan penghentian dini (\eng{early stopping}): pelatihan dihentikan bila \MF{} pada subjek validasi tidak membaik selama 6 putaran, dan bobot dengan \MF{} validasi terbaik yang dipakai.`
  3. **Validasi silang per subjek.** Beberapa tempat masih memakai bentuk pendek "validasi per subjek":
     - `04_hasil.tex` b.86: ganti `yang memakai validasi per subjek` menjadi `yang memakai validasi silang per subjek`.
     - `06_kesimpulan.tex` b.4: ganti `dengan validasi per subjek dan statistik berpasangan` menjadi `dengan validasi silang per subjek dan uji statistik berpasangan`.
     - Keterangan `tab_literatur.tex`: ganti `dengan validasi per subjek` menjadi `dengan validasi silang per subjek`.
  4. **Pralatih.** Penulisannya tidak seragam ("pralatih" di b.6, "pra-latih" di b.14). Di `02_tinjauan.tex` b.14, ganti `saat pra-latih` menjadi `saat pralatih`.
  5. **Titik henti.** Istilah ini belum dikaitkan dengan penghentian dini. Perbaikannya:
     - `02_tinjauan.tex` b.18: ganti `dan titik hentinya dipilih dengan data uji` menjadi `dan titik penghentian pelatihannya dipilih berdasarkan data uji`.
     - `05_diskusi.tex` b.26: ganti `memilih titik henti atau hiperparameter` menjadi `memilih titik penghentian pelatihan atau hiperparameter`.
     - Catatan kaki c `tab_literatur.tex`: ganti `Titik henti dipilih dengan data uji` menjadi `Titik penghentian pelatihan dipilih berdasarkan data uji`.
- **Masalah:** Glosarium baku menetapkan bentuk "kebocoran data (\eng{data leakage})", "penghentian dini (\eng{early stopping})", dan "validasi silang per subjek". Bentuk yang tidak seragam membuat pembaca ragu apakah yang dimaksud adalah konsep yang berbeda.

## R3-06 — "Beberapa subjek gagal besar": pelaku kegagalan keliru

- **Tingkat:** sedang
- **Lokasi:**
  - `00_abstrak.tex` b.2 "karena beberapa subjek gagal besar";
  - `05_diskusi.tex` b.6 "karena beberapa subjek mengalami kegagalan besar";
  - `06_kesimpulan.tex` b.4 "karena beberapa subjek gagal besar".
- **Masalah:** Yang gagal adalah model pada subjek tertentu, bukan subjeknya. Kalimat sekarang dapat dibaca seolah-olah subjek atau rekamannya yang rusak.
- **Perbaikan:**
  - `00_abstrak.tex` dan `06_kesimpulan.tex`: ganti `karena beberapa subjek gagal besar` menjadi `karena model gagal besar pada beberapa subjek`.
  - `05_diskusi.tex` b.6: ganti `karena beberapa subjek mengalami kegagalan besar` menjadi `karena model mengalami kegagalan besar pada beberapa subjek`.

## R3-07 — Abstrak Inggris: beberapa frasa tidak idiomatis dan satu klaim tidak tepat

- **Tingkat:** sedang
- **Lokasi:** `00_abstrak.tex` b.11
- **Masalah:**
  - "inter-scorer agreement on stage N1 is only 63%" tidak tepat. Angka 63% adalah kesepakatan dengan skor mayoritas (lihat Pendahuluan b.4), bukan kesepakatan antarpenilai.
  - "…and Holm correction, against a gradient-boosting baseline" menggantung tanpa kata kerja.
  - "a few subjects fail badly" mengulang masalah R3-06.
  - "contributes demonstrably" dan "is better for" kurang idiomatis.
  - "under temazepam REM is more often read as N2" sulit diurai (*garden path*), dan "read as" tidak lazim untuk kesalahan klasifikasi.
- **Perbaikan:** ganti isi abstrak Inggris dengan teks berikut.

```latex
Manual sleep staging is labor-intensive, and scorers agree with the majority score on only 63\% of stage N1 epochs. This study presents a controlled evaluation of a multi-branch CNN for EEG, EOG, and EMG combined with a Bi-LSTM on the PhysioNet Sleep-EDF Expanded database. The main dataset comprises 78 Sleep Cassette subjects (195,469 epochs); the external test set comprises 22 Sleep Telemetry subjects (42,405 epochs), half of whose nights were recorded under temazepam. The evaluation uses subject-wise cross-validation, three random seeds, bootstrap confidence intervals, Wilcoxon signed-rank tests, and Holm correction, and compares the model with a gradient-boosting baseline built on handcrafted features. On Sleep Cassette, the model reaches a macro-F1 of 78.0 ± 0.6 and a κ of 0.774, compared with 76.5 and 0.739 for the baseline, and outperforms the baseline in 48 of 78 subjects ($p$ = 0.005); however, the mean per-subject gain is not statistically established because the model fails badly on a few subjects. Ablation shows that only temporal context makes a demonstrable contribution (−2.34 points without the Bi-LSTM, Holm-adjusted $p$ < 0.001), whereas focal loss is no better than cross-entropy. A random epoch-wise split inflates macro-F1 by 10.2 points. Without any tuning, the model reaches a macro-F1 of 79.0 on Sleep Telemetry, comparable to Sleep Cassette within the same age groups, but on temazepam nights REM is more often misclassified as N2. The model performs on par with published models; its main value lies in the controlled evaluation and the external test.
```

## R3-08 — Abstrak Indonesia: kalimat tanpa predikat, makna kabur, dan *garden path*

- **Tingkat:** kecil
- **Lokasi dan perbaikan** (`00_abstrak.tex` b.2):
  1. Ganti `Penilaian tahap tidur secara manual padat karya, dan kesepakatan antarpakar pada tahap N1 hanya 63\%.` menjadi
     `Penilaian tahap tidur secara manual bersifat padat karya, dan kesepakatan penilai dengan skor mayoritas pada tahap N1 hanya 63\%.`
     Alasannya, predikat kalimat ini kabur dan klaimnya tidak tepat (lihat R3-07).
  2. Ganti `dengan \eng{baseline} \eng{gradient boosting} berfitur buatan tangan.` menjadi `dengan pembanding berupa \eng{baseline} \eng{gradient boosting} dengan fitur buatan tangan.`
  3. Ganti `Pembagian data acak per \eng{epoch} menambah 10,2 poin semu.` menjadi `Pembagian data acak per \eng{epoch} menggelembungkan \eng{macro-F1} secara semu sebesar 10,2 poin.`
  4. Ganti `tetapi di bawah temazepam REM lebih sering terbaca N2.` menjadi `tetapi pada malam temazepam, REM lebih sering salah diklasifikasikan sebagai N2.`
  5. Ganti dua kemunculan `\eng{macro}-F1` menjadi `\eng{macro-F1}` (lihat R3-10).

## R3-09 — Label penulis "P1–P3" bertabrakan dengan label pertanyaan penelitian "P1–P4"

- **Tingkat:** sedang
- **Lokasi:** `07_pernyataan.tex` b.3 "\textbf{P1}: [peran menyusul]. \textbf{P2}: … \textbf{P3}: …"
- **Masalah:** Di seluruh naskah, P1–P4 berarti pertanyaan penelitian, misalnya di Diskusi 5.1 dan di Kesimpulan. Pembaca akan bingung. Teks pengisi "[peran menyusul]" juga masih tercetak di PDF.
- **Perbaikan:** ganti b.3 dengan `\textbf{J.F.C.}: [peran]. \textbf{A.V.A.}: [peran]. \textbf{R.H.P.H.}: [peran]. Semua penulis membaca dan menyetujui naskah akhir.` Isi "[peran]" dengan data peran dari kelompok sebelum naskah diserahkan.

## R3-10 — Istilah asing yang belum dimiringkan atau dimiringkan sebagian

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**
  1. **kernel** (5 kemunculan):
     - `02_tinjauan.tex` b.6: "kernel pendek", "kernel panjang";
     - `03_metode.tex` b.63: "kernel 50 sampel", "kernel 400 sampel", "(kernel 5 dan 3)".

     Ganti setiap `kernel` menjadi `\eng{kernel}`.
  2. **macro-F1** (3 kemunculan): hanya "macro" yang dimiringkan.
     - `00_abstrak.tex` b.2 (2×) dan `03_metode.tex` b.70: ganti `\eng{macro}-F1` menjadi `\eng{macro-F1}`. Untuk Metode b.70, kalimat penggantinya sudah ada di R3-05 butir 2.
  3. **dataset**: `03_metode.tex` b.16 "Halaman dataset tidak menyebut dosis temazepam". Ganti dengan `Dokumentasi basis data tidak menyebutkan dosis temazepam`. Dengan begitu, istilah Indonesia "basis data" yang sudah dipakai di kalimat sebelumnya tetap konsisten.
  4. **staging**: `05_diskusi.tex` b.30 "Untuk \eng{staging} umum". Ganti dengan `Untuk penilaian tahap tidur umum`, sesuai istilah yang dipakai di Pendahuluan.
  5. **GroupKFold**: `03_metode.tex` b.77 "SC-78 dengan 10 \eng{fold} \eng{GroupKFold}". Ini nama kelas pustaka, bukan istilah. Ganti dengan `SC-78 dengan 10 \eng{fold} yang dibentuk per kelompok subjek (\texttt{GroupKFold} dari scikit-learn)`.
- **Masalah:** Aturan gaya mewajibkan setiap istilah asing dicetak miring di setiap kemunculan. Selain butir di atas, pemindaian tidak menemukan istilah asing lain yang tidak miring.

## R3-11 — Penulisan bentuk terikat "antar"

- **Tingkat:** kecil
- **Lokasi:** `02_tinjauan.tex` b.22 "antar-institusi"; `03_metode.tex` b.38 "antar-rekaman".
- **Masalah:** Menurut EYD V, "antar" adalah bentuk terikat dan ditulis serangkai dengan kata dasar Indonesia, seperti "antarpakar" dan "antarsubjek" yang sudah benar di naskah. Tanda hubung hanya dipakai bila bentuk ini diikuti unsur asing. Jadi "antar-\eng{epoch}" dan "antar-\eng{seed}" sudah benar.
- **Perbaikan:** ganti `antar-institusi` menjadi `antarinstitusi`, dan `antar-rekaman` menjadi `antarrekaman`.

## R3-12 — Kata ragam lisan dan tanda baca

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**

  | Lokasi | Teks sekarang | Teks pengganti |
  |---|---|---|
  | `02_tinjauan.tex` b.10 | `Pendekatan ini sekeluarga dengan` | `Pendekatan ini serumpun dengan` |
  | `02_tinjauan.tex` b.14 | `sampel yang sudah mudah ditebak` | `sampel yang sudah mudah diklasifikasikan` |
  | `03_metode.tex` b.11 | `baru disentuh pada uji akhir` | `baru dipakai pada uji akhir` |
  | `03_metode.tex` b.51 | `Selain itu tidak ada penyetelan hiperparameter.` | `Hiperparameter lain tidak disetel.` |
  | `03_metode.tex` b.86 | `γ ∈ \{0, 2\} dikali bobot kelas \{tidak, ya\}` | `γ ∈ \{0, 2\} disilangkan dengan bobot kelas \{tanpa, dengan\}` |
  | `03_metode.tex` b.88 | `Pada pembagian ini \eng{epoch} latih,` | `Pada pembagian ini, \eng{epoch} latih,` |
  | `04_hasil.tex` b.11 | `sehingga bukan kebetulan pelatihan.` | `sehingga kegagalan itu bukan akibat keacakan pelatihan.` |
  | `04_hasil.tex` b.11 | `Jadi model lebih baik untuk subjek tipikal,` | `Dengan demikian, model lebih baik untuk subjek tipikal,` |
  | `04_hasil.tex` b.36 | `dan menebak N1 pada 14,9\% \eng{epoch}` | `dan memprediksi N1 pada 14,9\% \eng{epoch}` |
  | `04_hasil.tex` b.36 | `Porsi tebakan CNN tanpa bobot` | `Porsi prediksi CNN tanpa bobot` |
  | `04_hasil.tex` b.52 | `porsi tebakan N1` | `porsi prediksi N1` |
  | `05_diskusi.tex` b.6 | `ternyata pembanding yang kuat.` | `merupakan pembanding yang kuat.` |
  | `05_diskusi.tex` b.16 | `harus menebak tanpa informasi itu` | `harus memutuskan tanpa informasi itu` |
  | `05_diskusi.tex` b.42 | `subjek validasi berisik. Angka yang dilaporkan karena itu mungkin` | `subjek validasi rentan terhadap derau. Karena itu, angka yang dilaporkan mungkin` |

- **Masalah:** Kata "tebak/tebakan", "disentuh", "berisik", "sekeluarga", "dikali", "Jadi", dan "ternyata" termasuk ragam lisan. "Selain itu" di awal kalimat juga memerlukan koma; teks penggantinya menghindari bentuk itu sekaligus.

## R3-13 — Terjemahan kaku dan susunan kalimat yang berbelit

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**

  | Lokasi | Teks sekarang | Teks pengganti |
  |---|---|---|
  | `01_pendahuluan.tex` b.6 | `Contohnya DeepSleepNet` | `Contohnya adalah DeepSleepNet` |
  | `01_pendahuluan.tex` b.10 | `Penelitian ini tidak mengusulkan arsitektur baru. Penelitian ini mengevaluasi secara terkontrol satu rancangan yang lazim,` | `Penelitian ini tidak mengusulkan arsitektur baru, tetapi mengevaluasi secara terkontrol satu rancangan yang lazim,` |
  | `01_pendahuluan.tex` b.13 | `konteks waktu, jenis \eng{loss}, bobot kelas, atau jumlah sinyal?` | `konteks waktu, jenis fungsi \eng{loss}, bobot kelas, atau jumlah sinyal?` |
  | `02_tinjauan.tex` b.18 | `melebih-lebihkan kinerja secara besar dibandingkan validasi per subjek` | `jauh melebih-lebihkan kinerja dibandingkan validasi silang per subjek` |
  | `02_tinjauan.tex` b.22 | `temazepam, golongan benzodiazepin, menaikkan` | `temazepam, obat golongan benzodiazepin, menaikkan` |
  | `03_metode.tex` b.16 | `dengan kesulitan ringan memulai tidur tetapi selain itu sehat,` | `yang sehat, kecuali mengalami kesulitan ringan untuk memulai tidur,` |
  | `03_metode.tex` b.63 | `Cabang terpisah membiarkan setiap sinyal memiliki filter sendiri dan memungkinkan cabang tertentu dimatikan pada ablasi.` | `Dengan cabang terpisah, setiap sinyal memiliki filter sendiri, dan cabang tertentu dapat dimatikan pada ablasi.` |
  | `03_metode.tex` b.65 | `Total parameter 1.089.477, dan 757.760 di antaranya (69,6\%) berada di Bi-LSTM.` | `Jumlah parameter seluruhnya 1.089.477; sebanyak 757.760 di antaranya (69,6\%) berada di Bi-LSTM.` |
  | `03_metode.tex` b.93 | `Validasi silang hanya menyimpan prediksi, sehingga model akhir dilatih ulang` | `Karena validasi silang hanya menyimpan prediksi, bukan model, model akhir dilatih ulang` |
  | `04_hasil.tex` b.36 | `Perbedaan sensitivitas ini karena itu konsisten dengan bobot kelas pada \eng{baseline}, bukan dengan kelemahan arsitektur;` | `Karena itu, perbedaan sensitivitas ini lebih sesuai dijelaskan oleh bobot kelas pada \eng{baseline} daripada oleh kelemahan arsitektur;` |
  | `04_hasil.tex` b.77 | `Pergeseran ini deskriptif dan tidak diuji secara formal.` | `Pergeseran ini hanya dilaporkan secara deskriptif dan tidak diuji secara formal.` |
  | `05_diskusi.tex` b.6 | `Keunggulan ini bermakna menurut uji Wilcoxon hanya di SC-78,` | `Menurut uji Wilcoxon, keunggulan ini hanya bermakna di SC-78,` |
  | `05_diskusi.tex` b.6 | `variasi antarsubjek, yang mencakup \MF{} sekitar 42 sampai 88 pada SC-78.` | `variasi antarsubjek pada SC-78, dengan \MF{} per subjek berkisar sekitar 42--88.` |
  | `05_diskusi.tex` b.16 | `pada SC-78, di mana konteks 15 \eng{epoch} menaikkan` | `pada SC-78 yang menunjukkan bahwa konteks 15 \eng{epoch} menaikkan` |
  | `05_diskusi.tex` b.16 | `sudah tercapai pada 5 menit.` | `sudah tercapai dengan jendela 10 \eng{epoch} (5 menit).` |
  | `05_diskusi.tex` b.20 | `ketika latar belakang yang mudah jauh melebihi objek yang dicari` | `ketika contoh latar belakang yang mudah dikenali jauh lebih banyak daripada objek yang dicari` |
  | `05_diskusi.tex` b.20 | `Penjelasan yang diduga lebih penting adalah sumber kesulitan N1.` | `Faktor yang diduga lebih menentukan adalah sumber kesulitan N1 itu sendiri.` |
  | `05_diskusi.tex` b.24 | `Dugaan penyebabnya, model yang lebih besar lebih mampu menghafal ciri khas satu malam rekaman; dugaan ini belum diuji.` | `Penyebabnya diduga adalah kapasitas CNN yang lebih besar, sehingga model lebih mampu menghafal ciri khas satu malam rekaman; dugaan ini belum diuji.` |
  | `05_diskusi.tex` b.24 | `Implikasinya untuk membaca literatur cukup langsung:` | `Implikasinya bagi pembacaan literatur jelas:` |
  | `05_diskusi.tex` b.28 | `\subsection{REM → N2 di Bawah Temazepam}` | `\subsection{Pergeseran REM ke N2 di Bawah Temazepam}` |
  | `05_diskusi.tex` b.34 | `tidak menunjukkan penurunan pada usia yang sama.` | `tidak menunjukkan penurunan pada kelompok usia yang sama.` |
  | `05_diskusi.tex` b.38 | `Beberapa keterbatasan membatasi kesimpulan ini.` | `Kesimpulan di atas perlu dibaca dengan memperhatikan keterbatasan berikut.` |

- **Masalah:** Kalimat-kalimat ini terdengar seperti terjemahan dari bahasa Inggris. Contohnya "di mana" sebagai kata ganti penghubung (dari *where*), "karena itu" yang diselipkan di tengah kalimat (dari *therefore*), "membiarkan" (dari *lets*), "secara besar" (dari *substantially*), dan "keterbatasan membatasi" yang berulang makna. Ada juga dua kalimat dengan subjek berulang.

## R3-14 — "Terbaca N2" tidak seragam dan bernuansa lisan

- **Tingkat:** kecil
- **Lokasi:**
  - `04_hasil.tex` b.11 "N3 terbaca N2", "Wake terbaca REM dan N1";
  - keterangan Gambar 7 (b.73) "REM yang terbaca N2";
  - b.77 "porsi REM yang terbaca N2", "(REM terbaca N2: …)";
  - `06_kesimpulan.tex` b.4 "REM lebih sering terbaca N2";
  - b.6 "salah terbaca N2".

  Di `05_diskusi.tex` b.30 tertulis "terbaca sebagai N2".
- **Masalah:** Bentuknya tidak seragam (dengan dan tanpa "sebagai"). Selain itu, "terbaca" untuk kesalahan klasifikasi bernuansa lisan.
- **Perbaikan:** di setiap lokasi, pakai bentuk seragam `terbaca sebagai`, misalnya `N3 terbaca sebagai N2` dan `REM lebih sering terbaca sebagai N2`. Pada kemunculan pertama (`04_hasil.tex` b.11), ganti `REM hampir tidak dikenali dan N3 terbaca N2` menjadi `REM hampir tidak dikenali dan N3 salah diklasifikasikan sebagai N2`. Di `06_kesimpulan.tex` b.6, ganti `salah terbaca N2` menjadi `salah diklasifikasikan sebagai N2`. Untuk abstrak, lihat R3-08 butir 4.

## R3-15 — Kalimat yang ambigu atau kurang informatif

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**
  1. `04_hasil.tex` b.22: "rekaman dengan EMG bertanda". Kata "bertanda" dapat dibaca sebagai "bernilai bertanda (*signed*)", apalagi Metode b.40 membahas nilai EMG negatif. Ganti `keunggulan CNN tidak hilang pada rekaman dengan EMG bertanda (+3,3 poin, 11 subjek) dibandingkan rekaman tanpa tanda (+1,1 poin, 26 subjek).` menjadi
     `keunggulan CNN tidak hilang pada rekaman yang EMG-nya ditandai bermasalah (+3,3 poin, 11 subjek) dibandingkan rekaman lain (+1,1 poin, 26 subjek).`
  2. `03_metode.tex` b.44: ganti `Kesetaraannya dibuktikan dengan memproses ulang satu rekaman SC:` menjadi `Kesetaraan pengolahan diperiksa dengan memproses ulang satu rekaman SC:`. Kata "dibuktikan" terlalu kuat untuk pemeriksaan pada satu rekaman. Pada kalimat yang sama, ganti `akibat pembulatan presisi setengah.` menjadi `akibat pembulatan ke presisi setengah (16 bit).`
  3. `03_metode.tex` b.27: "di dalam jendela analisis (0,15\%)". "Jendela analisis" belum dijelaskan pada titik ini. Ganti dengan `di dalam rentang rekaman yang dianalisis (0,15\%)`.
  4. `04_hasil.tex` b.68: kalimat "EOG dan EMG ST diolah dengan tiruan perangkat" tidak tepat, karena yang ditiru hanya rantai EMG. Ganti `EOG dan EMG ST diolah dengan tiruan perangkat dan skalanya bergeser, tetapi keduanya tetap menambah informasi.` menjadi
     `EMG ST dibuat dengan meniru rantai perangkat kaset, dan skala EOG serta EMG ST bergeser dari SC, tetapi keduanya tetap menambah informasi.`
  5. `03_metode.tex` b.27: hipnogram belum dijelaskan. Ganti `Anotasi hipnogram dipecah` menjadi `Anotasi hipnogram (urutan tahap tidur sepanjang malam) dipecah`.
  6. `01_pendahuluan.tex` b.22: ganti `Sembilan lengan ablasi, masing-masing mengubah satu faktor,` menjadi `Sembilan lengan ablasi, yaitu varian model yang masing-masing mengubah satu faktor,`.
  7. `03_metode.tex` b.86: ganti `(d) tangga modalitas EEG Fpz-Cz saja, EEG dua kanal, dan EEG + EOG.` menjadi `(d) tangga modalitas, yaitu pengurangan sinyal masukan secara bertahap: EEG Fpz-Cz saja, EEG dua kanal, dan EEG + EOG.`

## R3-16 — Paragraf yang memuat lebih dari satu gagasan pokok

- **Tingkat:** kecil
- **Lokasi dan perbaikan** (sisipkan baris kosong untuk memisahkan paragraf; teks lain tetap):
  1. `02_tinjauan.tex` b.10 (11 kalimat). Paragraf baru mulai di `Di luar \eng{deep learning}, Satapathy dkk.…` karena pembanding non-*deep learning* adalah gagasan tersendiri.
  2. `03_metode.tex` b.70 (9 kalimat). Paragraf baru mulai di `Istilah putaran latih dipakai untuk…`, sehingga konfigurasi optimasi terpisah dari jadwal pelatihan dan inferensi.
  3. `03_metode.tex` b.81. Kalimat kedua sekitar 55 kata. Ganti `Untuk setiap perbandingan dilaporkan rerata selisih … pada banyak kasus~\cite{demsar2006statistical}.` menjadi
     `Untuk setiap perbandingan dilaporkan tiga besaran: rerata selisih \MF{} per subjek dengan interval kepercayaan (IK) 95\% dari \eng{bootstrap} persentil atas subjek (\num{10000} ulangan)~\cite{efron1979bootstrap}, jumlah subjek dengan selisih positif, dan nilai $p$ uji peringkat bertanda Wilcoxon~\cite{wilcoxon1945individual}. Uji Wilcoxon dianjurkan untuk membandingkan dua \eng{classifier} pada banyak himpunan data~\cite{demsar2006statistical}.`
  4. `04_hasil.tex` b.20. Paragraf baru mulai di `\MF{} yang lebih rendah pada SC-78 tidak menandakan…`, karena hasil SC-20 dan penjelasan penurunan di SC-78 adalah dua gagasan.
  5. `05_diskusi.tex` b.20 (10 kalimat). Paragraf baru mulai di kalimat `Yang terukur adalah efek bobot kelas:`. Ganti awal kalimat itu dengan `Berbeda dengan dugaan tersebut, efek bobot kelas terukur langsung:`.
  6. `05_diskusi.tex` b.30 (11 kalimat). Paragraf baru mulai di `Pola yang sama pada GBDT dan model EEG saja…`, sehingga mekanisme dan implikasi praktis terpisah.

## R3-17 — Kesimpulan: kalimat terlalu panjang dan saran berupa frasa tanpa subjek

- **Tingkat:** kecil
- **Lokasi:** `06_kesimpulan.tex` b.4, kalimat ketiga (sekitar 45 kata), dan b.6 "Pertama, menyelidiki sinyal… Kedua, mengulang ablasi…", yang berupa frasa kerja tanpa subjek.
- **Perbaikan:**
  - b.4: ganti `tetapi rerata keunggulannya per subjek belum terbukti karena beberapa subjek gagal besar, dan kinerjanya setara dengan model terbitan, bukan jelas unggul (P1).` menjadi
    `tetapi rerata keunggulannya per subjek belum terbukti karena model gagal besar pada beberapa subjek. Kinerjanya setara dengan model terbitan, bukan jelas unggul (P1).`
  - Pada baris yang sama, ganti `dan EOG serta EMG tetap menambah 3,2 poin.` menjadi `dan EOG serta EMG tetap menambah \MF{} sebesar 3,2 poin.`
  - b.6: ganti seluruh paragraf dengan teks berikut.

```latex
Beberapa pekerjaan lanjutan dapat memperkuat temuan ini. Pertama, sinyal dan artefak pada tiga subjek yang gagal perlu diselidiki. Kedua, ablasi konteks dan \eng{loss} perlu diulang pada 78 subjek untuk menaikkan daya uji. Ketiga, dugaan bahwa \eng{epoch} REM yang salah diklasifikasikan sebagai N2 di bawah temazepam memuat aktivitas \eng{spindle} yang lebih kuat perlu diuji secara langsung. Keempat, model perlu diuji pada basis data dari pusat tidur lain dengan montase dan penilai yang berbeda. Kelima, normalisasi seluruh malam dapat diganti dengan statistik bergulir agar model dapat dipakai selama rekaman berlangsung.
```

## R3-18 — Tanda petik lurus pada teks tercetak

- **Tingkat:** kecil
- **Lokasi:** `05_diskusi.tex` b.34 `"eksternal"`; b.41 `"tidak bermakna"`
- **Masalah:** Di LaTeX, `"` tercetak sebagai tanda petik lurus (terlihat di PDF), bukan petik buka dan petik tutup.
- **Perbaikan:** ganti menjadi ``` ``eksternal'' ``` dan ``` ``tidak bermakna'' ```.

## R3-19 — Konsistensi satuan dan penulisan perbandingan

- **Tingkat:** kecil
- **Lokasi dan perbaikan:**
  1. **"poin persentase" vs "poin".** Di `04_hasil.tex` b.79, "poin persentase" hanya dipakai sekali, lalu berganti menjadi "poin", padahal "poin" di bagian lain berarti poin \MF{}. Ganti `dan porsi N2 naik 3,9 poin. Menurut CNN, porsi REM turun 1,5 poin dan porsi N2 naik 5,9 poin;` menjadi `dan porsi N2 naik 3,9 poin persentase. Menurut CNN, porsi REM turun 1,5 poin persentase dan porsi N2 naik 5,9 poin persentase;`
  2. **Akurasi tanpa persen.** `02_tinjauan.tex` b.18 menulis "akurasi rata-rata 89,91", sedangkan `05_diskusi.tex` b.24 menulis "89\%" untuk angka yang sama. Ganti `akurasi rata-rata 89,91` menjadi `akurasi rata-rata 89,91\%`.
  3. **"vs" dalam kalimat.** "vs" muncul di `04_hasil.tex` b.27 (5×), b.36 (4×), b.66 (3×), b.68, dan `05_diskusi.tex` b.26 (2×). Di dalam tanda kurung dan tabel, bentuk ini dapat dipertahankan. Bila ingin baku, pakai "berbanding", misalnya `Wake (93,2 berbanding 91,8)`. Sebaiknya dipilih satu bentuk untuk seluruh naskah.

## R3-20 — Keterangan dan judul kolom tabel

- **Tingkat:** kecil (diperbaiki di skrip pembangkit tabel)
- **Lokasi dan perbaikan:**
  1. `tab_ablasi.tex`, keterangan: ganti `$n_{+}$: jumlah subjek (dari 20) yang lebih baik; $p$: Wilcoxon; Holm: 9 lengan.` menjadi `$n_{+}$: jumlah subjek (dari 20) yang lebih baik daripada referensi; $p$: uji Wilcoxon; $p$ Holm: dikoreksi untuk sembilan lengan.`
  2. `tab_ablasi.tex`, kolom bawah: "\MF{} benar" dan "\MF{} bocor" tidak jelas. Ganti dengan `\MF{} per subjek` dan `\MF{} acak per \eng{epoch}`.
  3. `tab_hasil_utama.tex`: kolom `ACC` adalah singkatan Inggris, padahal teks memakai "akurasi". Ganti dengan `Akurasi`. Kolom `Lebih baik` diganti dengan `CNN lebih baik`.
  4. `tab_data.tex`: ganti `Usia (th)` menjadi `Usia (tahun)`, dan `Durasi (jam)` menjadi `Rerata durasi (jam)`, karena nilainya adalah rerata.
  5. `tab_literatur.tex`: ganti `(ini)` (2×) menjadi `(penelitian ini)`.
  6. `tab_skala.tex`: ganti `\eng{Epoch} berlabel dinilai` menjadi `\eng{Epoch} berlabel yang dinilai`, `Model \eng{deep learning} dilatih` menjadi `Model \eng{deep learning} yang dilatih`, dan `Model GBDT dilatih` menjadi `Model GBDT yang dilatih`. Istilah "validasi bersarang" tidak pernah muncul di teks, jadi ganti `validasi bersarang` menjadi `subjek validasi terpisah di setiap \eng{fold}`.
  7. Semua keterangan tabel tidak diakhiri titik, sedangkan semua keterangan gambar diakhiri titik. Pilih satu konvensi; disarankan keduanya diakhiri titik.
