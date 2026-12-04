# R2: Telaah kebenaran isi

Penelaah: R2 (independen). Tanggal: 3 Desember 2026.

Bahan yang diperiksa: `latex/bagian/00–07*.tex`, `latex/tabel/*.tex`, ketujuh berkas gambar di `latex/gambar/` (dirender ke PNG karena `main.pdf` terkunci kata sandi dan tidak dapat dibaca), `fakta_angka.md`, `kerangka/peta_klaim.md`, `literatur/matriks_literatur.md`, dan semua catatan baca yang dirujuk naskah. Pemeriksaan ulang ke sumber primer: `results/tables/08_st_metrics.csv`, `05_cnn_sc78_per_subject.csv`, `05_cnn_sc78_age_groups.csv`, `08_st_age_groups.csv`, `04_cnn_sc20_metrics.csv`, `data/processed/cnn_sc78_runs/ce_seed{0,1,2}.npz`, `src/sleep_dl.py`, serta `_ekstrak/nb04.md` dan `nb06.md`. Tidak ada berkas lain yang diubah.

Ringkasan: semua angka di prosa dan tabel cocok dengan ID fakta, termasuk pembulatan dan satuan. Tidak ditemukan angka yang salah. Temuan berikut menyangkut makna dan konteks: satu klaim metode yang keliru (kritis), sepuluh ketidakkonsistenan atau ambiguitas (sedang), dan tujuh belas perbaikan kecil.

## Temuan

### R2-01
- **Tingkat:** kritis.
- **Lokasi:** `04_hasil.tex`, §Uji Eksternal: "EOG dan EMG ST diolah dengan tiruan perangkat dan skalanya bergeser, tetapi keduanya tetap menambah informasi."
- **Masalah:** Hanya EMG ST yang diolah dengan tiruan perangkat (*envelope* 1 Hz). EOG ST diolah dengan fungsi yang sama seperti SC, tanpa langkah tambahan. Kalimat ini bertentangan dengan Metode §Sleep Telemetry ("Satu langkah ditambahkan untuk EMG").
- **Bukti:** P-19, P-20, D-18; `03_metode.tex` §Sleep Telemetry; KEPUTUSAN_DESAIN K9 butir 2 dan 4 (EOG "bergeser" berdasarkan pemeriksaan kesetaraan, bukan karena ditiru); P-23, P-24 (pergeseran distribusi EMG dan EOG).
- **Perbaikan:** "EMG ST diolah dengan tiruan perangkat, dan distribusi EOG maupun EMG ST bergeser dari SC, tetapi keduanya tetap menambah informasi."

### R2-02
- **Tingkat:** sedang.
- **Lokasi:** `01_pendahuluan.tex`, Kontribusi butir 2: "Penggelembungan skor akibat pembagian per \eng{epoch} diukur langsung pada model akhir dan pada \eng{baseline}".
- **Masalah:** Di Metode §Uji Eksternal, "model akhir" berarti model yang dilatih ulang pada 70 subjek SC untuk uji ST. Eksperimen kebocoran justru memakai konfigurasi referensi pada SC-20 dengan satu *seed*. Istilah yang sama dipakai untuk dua hal berbeda.
- **Bukti:** L-01–L-06; `03_metode.tex` §Desain Ablasi ("mengulang model referensi (satu \eng{seed})") dan §Uji Eksternal ("model akhir dilatih ulang ...").
- **Perbaikan:** "Penggelembungan skor akibat pembagian per \eng{epoch} diukur langsung pada konfigurasi model yang sama dan pada \eng{baseline} di SC-20, dengan data dan protokol yang sama."

### R2-03
- **Tingkat:** sedang.
- **Lokasi:** `01_pendahuluan.tex` ("Sembilan lengan ablasi, masing-masing mengubah satu faktor, termasuk desain 2×2 ...") dan `03_metode.tex` §Desain Ablasi ("Setiap lengan mengubah satu hal saja").
- **Masalah:** Lengan *focal loss* berbobot berbeda dari referensi pada dua faktor sekaligus (γ = 2 dan bobot kelas). Karena itu desain 2×2 diperlukan. Lengan "EEG Fpz-Cz saja" juga membuang tiga kanal sekaligus (Pz-Oz, EOG, EMG); ini satu faktor hanya bila faktornya didefinisikan sebagai "himpunan masukan". Klaim "satu faktor" tidak berlaku harfiah untuk semua lengan.
- **Bukti:** A-02 (CE tanpa bobot → *focal* berbobot), A-04, A-06, A-15; tabel `tab_ablasi`.
- **Perbaikan (Pendahuluan):** "Sembilan lengan ablasi atas empat faktor (konteks waktu, panjang jendela, \eng{loss}, dan himpunan sinyal masukan), termasuk desain 2×2 yang memisahkan efek \eng{focal loss} dari efek bobot kelas, ..." **(Metode):** "Setiap lengan mengubah satu faktor terhadap referensi, kecuali sel \eng{focal loss} berbobot, yang mengubah γ dan bobot kelas sekaligus dan karena itu dianalisis dalam desain 2×2: ..."

### R2-04
- **Tingkat:** sedang.
- **Lokasi:** `01_pendahuluan.tex`: "Kebanyakan sistem memakai pengode per \eng{epoch}, umumnya CNN, dan pengode urutan, umumnya RNN, yang dilatih \eng{end-to-end}~\cite{phan2022automatic}. Contohnya DeepSleepNet, SeqSleepNet, dan AttnSleep."
- **Masalah:** Model utama AttnSleep memakai satu *epoch* masukan; *temporal context encoder*-nya bekerja di dalam *epoch* itu, bukan di atas deretan *epoch*. AttnSleep bukan contoh pasangan pengode *epoch* dan pengode urutan. DeepSleepNet juga dilatih dua tahap (pra-latih CNN, lalu *fine-tuning*), padahal Phan & Mikkelsen menilai pelatihan dua tahap terpisah suboptimal dibanding *end-to-end*.
- **Bukti:** `catatan_baca/eldele2021attention.md` (Masukan: "Model utama memakai 1 *epoch*"); `supratak2017deepsleepnet.md` (Ketimpangan kelas: pelatihan dua tahap); `phan2022automatic.md` (Bagian 3).
- **Perbaikan:** "... yang dioptimalkan bersama~\cite{phan2022automatic}, misalnya DeepSleepNet~\cite{supratak2017deepsleepnet} dan SeqSleepNet~\cite{phan2019seqsleepnet}. Model lain, seperti AttnSleep~\cite{eldele2021attention}, memakai \eng{attention} di dalam satu \eng{epoch}."

### R2-05
- **Tingkat:** sedang.
- **Lokasi:** `01_pendahuluan.tex`: "F1 untuk N1 tetap jauh di bawah \MF{} pada semua model pembanding, walaupun penanganan ketimpangan beragam, dari \eng{oversampling} dan \eng{cross-entropy} berbobot sampai \eng{focal loss}~\cite{supratak2017deepsleepnet,eldele2021attention,duan2021novel,efe2023cosleepnet}."
- **Masalah:** Kelompok sitasi di akhir kalimat terbaca sebagai bukti bahwa F1-N1 rendah. Duan dkk. tidak melaporkan F1-N1 (hanya *recall* N1 28,9%), dan Efe dkk. berstatus [A] tanpa F1-N1. Kedua rujukan hanya mendukung bagian "*focal loss* sudah dipakai". Bukti F1-N1 yang rendah adalah tabel pembanding SC-78.
- **Bukti:** `catatan_baca/duan2021novel.md` ("F1-N1 tidak dilaporkan"); `efe2023cosleepnet.md` ([A], "F1-N1 ... tidak tersedia"); K-06 (bukti T6, LIT-07–LIT-10f).
- **Perbaikan:** "F1 untuk N1 tetap jauh di bawah \MF{} pada semua model pembanding (\cref{tab:literatur}), walaupun penanganan ketimpangan beragam: \eng{oversampling}~\cite{supratak2017deepsleepnet}, \eng{cross-entropy} berbobot~\cite{eldele2021attention}, dan \eng{focal loss}~\cite{duan2021novel,efe2023cosleepnet}."

### R2-06
- **Tingkat:** sedang.
- **Lokasi:** `02_tinjauan.tex` ("temazepam ... menaikkan aktivitas pita \eng{spindle} dan menurunkan aktivitas gelombang lambat tanpa mengubah porsi REM secara bermakna pada dewasa muda sehat~\cite{plante2015effects,plante2016effects}. Tinjauan farmakoterapi juga mencatat bahwa benzodiazepin hipnotik menaikkan N2 dan aktivitas \eng{spindle}~\cite{palagini2022pharmacotherapeutic}") dan `05_diskusi.tex` §REM → N2 ("Pada dewasa muda sehat, temazepam juga tidak mengubah porsi REM secara bermakna (16,0\% ke 15,6\%)").
- **Masalah:** Palagini dkk. dikutip untuk kenaikan N2 dan *spindle*, tetapi catatan baca menyebut bahwa tinjauan yang sama menyatakan temazepam menekan SWS **dan REM**. Bagian ini dihilangkan, sehingga literatur tampak seragam menyatakan REM tidak berubah. Kesimpulan naskah tetap sah, karena pembandingnya adalah label pakar pada malam yang sama (+0,3 poin), tetapi literatur perlu disajikan berimbang. Rincian Plante dkk. (15 mg, *open-label*) juga tidak disebut, padahal peta klaim K-18 mencantumkannya.
- **Bukti:** `catatan_baca/palagini2022pharmacotherapeutic.md` (Hasil: "menurunkan tidur gelombang lambat (SWS) dan REM serta menaikkan NREM tahap 2"); `plante2015effects.md`; K-18; ST-20.
- **Perbaikan (Tinjauan):** "Pada dewasa muda sehat, temazepam 15 mg (\eng{open-label}) menaikkan aktivitas pita \eng{spindle} dan menurunkan aktivitas gelombang lambat tanpa mengubah porsi REM secara bermakna~\cite{plante2015effects,plante2016effects}. Tinjauan farmakoterapi merangkum bahwa benzodiazepin hipnotik umumnya menaikkan N2 dan aktivitas \eng{spindle} serta menekan tidur gelombang lambat dan REM, dengan bukti yang sebagian besar berasal dari studi kecil~\cite{palagini2022pharmacotherapeutic}." **(Diskusi):** "Literatur tidak seragam mengenai REM: Plante dkk. tidak menemukan perubahan bermakna pada dewasa muda sehat (16,0\% ke 15,6\%)~\cite{plante2015effects}, sedangkan tinjauan farmakoterapi menyebut penekanan REM~\cite{palagini2022pharmacotherapeutic}. Pada data ST sendiri, porsi REM menurut pakar hampir tidak berubah (+0,3 poin)."

### R2-07
- **Tingkat:** sedang.
- **Lokasi:** `03_metode.tex` §Protokol Evaluasi: "Bila beberapa perbandingan diuji bersama, nilai $p$ dikoreksi dengan metode Holm~\cite{holm1979simple}."
- **Masalah:** Kalimat ini menyatakan aturan umum yang tidak dijalankan. Tiga kontras 2×2, tiga perbandingan SC-20 (CE − *baseline*, *focal* − *baseline*, *focal* − CE), dan empat kelompok usia diuji bersama tetapi dilaporkan tanpa koreksi. Pengecualian kontras 2×2 baru disebut di §Desain Ablasi, sedangkan pengecualian lainnya tidak disebut sama sekali. Tabel skala ("27 (IK \eng{bootstrap} ..., Wilcoxon, Holm)") juga memberi kesan bahwa ke-27 perbandingan dikoreksi.
- **Bukti:** DEF-04 (dua keluarga Holm: 9 lengan ablasi dan 5 perbandingan ST); S-12, S-13; C-11–C-13; E-13; A-12–A-14.
- **Perbaikan:** "Koreksi Holm~\cite{holm1979simple} diterapkan pada dua keluarga perbandingan: sembilan lengan ablasi dan lima perbandingan pada ST. Perbandingan lain (kontras 2×2, perbandingan antar-\eng{loss} pada SC-20, dan kelompok usia) dilaporkan tanpa koreksi dan diperlakukan sebagai eksploratif." Di `tab_skala`: "27 (IK \eng{bootstrap} 10.000 ulangan, Wilcoxon; Holm pada 2 keluarga)".

### R2-08
- **Tingkat:** sedang.
- **Lokasi:** `05_diskusi.tex` P1: "Keunggulan ini bermakna menurut uji Wilcoxon hanya di SC-78".
- **Masalah:** Di ST, CNN − GBDT memberi *p* = 0,036. Nilai ini bermakna pada taraf 0,05 sebelum koreksi dan baru tidak bermakna setelah koreksi Holm (0,144). Tanpa keterangan koreksi, kalimat ini tidak konsisten dengan definisi "bermakna" di Metode dan dengan §Hasil ST.
- **Bukti:** ST-18 (*p* 0,035875; Holm 0,143501); E-05; C-11.
- **Perbaikan:** "Keunggulan ini bermakna hanya di SC-78 ($p$ = 0,005); di ST perbedaannya bermakna sebelum koreksi ($p$ = 0,036), tetapi tidak sesudah koreksi Holm ($p$ = 0,144), dan di SC-20 tidak bermakna ($p$ = 0,475)."

### R2-09
- **Tingkat:** sedang.
- **Lokasi:** `05_diskusi.tex` §Mengapa \eng{Focal Loss} Tidak Membantu: "Setelah \eng{trimming}, ketimpangan pada SC-78 hanya sedang: kelas terbesar (N2, 35,4\%) sekitar lima kali kelas terkecil (N3, 6,7\%)."
- **Masalah:** Semua eksperimen *focal loss* (C-10, A-02–A-04, A-12–A-15) dijalankan pada SC-20, bukan SC-78. Pada SC-20, kelas terkecil adalah N1 (6,6%) dan rasionya terhadap N2 (42,1%) sekitar 6,4 kali. Argumen ini memakai data yang bukan data eksperimennya.
- **Bukti:** `tab_data` baris SC-20 (19,6 / 6,6 / 42,1 / 13,5 / 18,2); P-07 (N1 2.804 dan N2 17.799 dari 42.307); P-05 (SC-78).
- **Perbaikan:** "Setelah \eng{trimming}, ketimpangan hanya sedang: pada SC-20, tempat \eng{focal loss} diuji, kelas terbesar (N2, 42,1\%) sekitar enam kali kelas terkecil (N1, 6,6\%), dan pada SC-78 rasionya sekitar lima kali (N2 35,4\% vs N3 6,7\%)."

### R2-10
- **Tingkat:** sedang.
- **Lokasi:** `05_diskusi.tex` §Kebocoran: "Angka laporan sendiri dan angka uji ulang oleh penulis lain dapat berbeda hingga 3 poin, misalnya SalientSleepNet 79,5 vs 76,51 dan AttnSleep 75,1 vs 73,80".
- **Masalah:** "Hingga 3 poin" hanya benar untuk SC-78. Pada SC-20, uji ulang AttnSleep oleh Zheng dkk. memberi MF1 71,35, sedangkan laporan sendiri 78,1, sehingga selisihnya 6,75 poin. Sebagai batas atas umum, angka 3 poin terlalu kecil.
- **Bukti:** `catatan_baca/zheng2022mmasleepnet.md` (AttnSleepNet uji ulang SC-20: MF1 71,35); LIT-07b (78,1); LIT-09b, LIT-09c, LIT-09d.
- **Perbaikan:** "Pada SC-78, angka laporan sendiri dan angka uji ulang oleh penulis lain berbeda hingga 3 poin, misalnya SalientSleepNet 79,5 vs 76,51 dan AttnSleep 75,1 vs 73,80~\cite{...}; pada SC-20, selisih AttnSleep bahkan hampir 7 poin (78,1 vs 71,35)~\cite{eldele2021attention,zheng2022mmasleepnet}." (Bila angka SC-20 dipakai, tambahkan ID baru di `fakta_angka.md`.)

### R2-11
- **Tingkat:** sedang.
- **Lokasi:** `tab_literatur.tex`, catatan kaki: hanya EEGSNet yang diberi tanda c ("Titik henti dipilih dengan data uji").
- **Masalah:** Diskusi menyatakan "Sebagian studi juga memilih titik henti atau hiperparameter dengan bantuan data uji~\cite{li2022deep,eldele2021attention}", tetapi di tabel AttnSleep (kedua baris) tidak diberi tanda. CMT juga menyetel hiperparameter dan arsitektur pada skema 5-*fold* yang sama dengan uji, tanpa himpunan validasi terpisah. Penandaan tabel tidak konsisten dengan teks dan catatan baca.
- **Bukti:** `catatan_baca/eldele2021attention.md` ("hiperparameter dipilih berdasarkan kinerja lintas *fold* ..., yaitu *fold* yang juga dipakai sebagai uji"); `pradeepkumar2024toward.md` ("Skema 5-*fold* yang sama juga dipakai untuk menyetel hiperparameter dan arsitektur"); `matriks_literatur.md` baris eldele2021attention.
- **Perbaikan:** Ubah catatan kaki c menjadi "Titik henti atau hiperparameter dipilih dengan \eng{fold} uji", lalu terapkan pada EEGSNet, kedua baris AttnSleep, dan CMT. Tambahkan `pradeepkumar2024toward` pada sitasi kalimat Diskusi tersebut.

### R2-12
- **Tingkat:** kecil.
- **Lokasi:** `00_abstrak.tex`: "kesepakatan antarpakar pada tahap N1 hanya 63\%" (juga versi Inggris "inter-scorer agreement on stage N1 is only 63%").
- **Masalah:** 63,0% adalah kesepakatan penilai dengan skor mayoritas, bukan kesepakatan antarpasangan pakar. Pendahuluan sudah menulisnya dengan benar.
- **Bukti:** LIT-01, LIT-02; `catatan_baca/rosenberg2013aasm.md` ("Acuan kesepakatan adalah skor mayoritas per *epoch*").
- **Perbaikan:** "... dan kesepakatan penilai dengan skor mayoritas pada tahap N1 hanya 63\%" / "agreement with the majority score on stage N1 is only 63%".

### R2-13
- **Tingkat:** kecil.
- **Lokasi:** `00_abstrak.tex` ("Pembagian data acak per \eng{epoch} menambah 10,2 poin semu") dan `06_kesimpulan.tex` ("menambah 10,2 poin \MF{} semu").
- **Masalah:** Angka ini berlaku untuk CNN pada SC-20 dengan satu *seed*. Karena kalimat sebelumnya membahas SC-78, pembaca abstrak dapat mengira angka ini berasal dari SC-78.
- **Bukti:** L-01–L-03, L-06.
- **Perbaikan (abstrak):** "Pada SC-20, pembagian data acak per \eng{epoch} menambah 10,2 poin \eng{macro}-F1 semu pada model ini (satu \eng{seed})."

### R2-14
- **Tingkat:** kecil.
- **Lokasi:** `00_abstrak.tex`: "lebih baik pada 48 dari 78 subjek ($p$ = 0,005)".
- **Masalah:** Nilai *p* berasal dari uji Wilcoxon atas besarnya selisih, bukan dari uji tanda atas hitungan 48/78. Penempatan dalam kurung menyiratkan uji tanda.
- **Bukti:** E-05; DEF-03.
- **Perbaikan:** "... dan lebih baik pada 48 dari 78 subjek (uji Wilcoxon, $p$ = 0,005)".

### R2-15
- **Tingkat:** kecil.
- **Lokasi:** `04_hasil.tex` §Hasil Utama: "Uji Wilcoxon memakai peringkat, sehingga tiga kegagalan itu hanya dihitung sebagai tiga peringkat negatif".
- **Masalah:** Ketiga kegagalan mendapat peringkat mutlak 78, 76, dan 75 dari 78, yaitu peringkat negatif terbesar. Intinya benar (bobotnya dibatasi oleh peringkat), tetapi "hanya ... tiga peringkat negatif" dapat dibaca seolah bobotnya kecil. Hasil hitung ulang mendukung klaim kausal di sekitarnya: tanpa tiga subjek ini, rerata selisih +1,84 dengan IK [0,94; 2,81].
- **Bukti:** `05_cnn_sc78_per_subject.csv` (selisih −24,97 / −15,41 / −15,30; peringkat |selisih| 78 / 76 / 75; dihitung ulang).
- **Perbaikan:** "Uji Wilcoxon memakai peringkat, sehingga tiga kegagalan itu tercatat sebagai peringkat negatif terbesar, tetapi bobotnya dibatasi oleh peringkat, sedangkan \eng{bootstrap} atas rerata ikut terseret oleh besarnya selisih."

### R2-16
- **Tingkat:** kecil.
- **Lokasi:** `04_hasil.tex`: "keunggulan CNN tidak hilang pada rekaman dengan EMG bertanda (+3,3 poin, 11 subjek) dibandingkan rekaman tanpa tanda (+1,1 poin, 26 subjek)".
- **Masalah:** Satuan analisisnya subjek (kolom `flag_emg` per subjek), tetapi kalimat menyebut "rekaman". Satuan dalam satu kalimat bercampur.
- **Bukti:** E-15; `05_cnn_sc78_per_subject.csv` (≥ 60 tahun: bertanda 11 subjek, rerata +3,28; tidak bertanda 26 subjek, +1,12).
- **Perbaikan:** "... tidak hilang pada subjek dengan EMG bertanda (+3,3 poin, 11 subjek) dibandingkan subjek tanpa tanda (+1,1 poin, 26 subjek)."

### R2-17
- **Tingkat:** kecil.
- **Lokasi:** `04_hasil.tex` ("80,4 vs 80,4 pada usia 18--39 tahun") dan `tab_st.tex` (baris "18--39 tahun", subjek SC/ST 20/12).
- **Masalah:** Subjek SC dalam kelompok ini berusia 25–39 tahun karena SC tidak memiliki subjek di bawah 25 tahun. Label "18–39" untuk kolom SC tidak tepat.
- **Bukti:** ST-13 (catatan: "Kelompok '18–39' di SC berisi usia 25–39"); D-05.
- **Perbaikan:** Teks: "80,4 vs 80,4 pada kelompok usia termuda (SC 25--39, ST 18--39 tahun)". Tabel: ganti label menjadi "≤ 39 tahun" dan tambahkan pada keterangan "SC: 25–39 tahun".

### R2-18
- **Tingkat:** kecil.
- **Lokasi:** `03_metode.tex` §Sleep Telemetry: "Sebanyak 1.260 \eng{epoch} dengan EEG datar diberi label −1, dan hanya 62 di antaranya semula berlabel Wake."
- **Masalah:** Kalimat ini dapat dibaca seolah sisa 1.198 *epoch* semula berlabel tahap lain. Menurut sumber, hanya 62 yang semula berlabel (semuanya Wake), sedangkan sisanya memang sudah tak berlabel.
- **Bukti:** P-16 (42.467 berlabel sebelum aturan), P-17 ("1.260, di antaranya 62 berlabel (Wake)"), P-18 (42.405 = 42.467 − 62).
- **Perbaikan:** "Sebanyak 1.260 \eng{epoch} dengan EEG datar diberi label −1; hanya 62 di antaranya semula berlabel, semuanya Wake, dan sisanya memang tidak dinilai."

### R2-19
- **Tingkat:** kecil.
- **Lokasi:** `03_metode.tex` §Data: "Studi Sleep Telemetry (ST) merekam 22 subjek berusia 18--79 tahun ..." di bawah sitasi `kemp2013sleepedfx`.
- **Masalah:** Halaman dataset tidak menyebut usia subjek ST. Rentang 18–79 berasal dari lembar kerja subjek (ST-subjects.xls), sedangkan *header* EDF memberi 18–78. Atribusi sumbernya perlu jelas.
- **Bukti:** `catatan_baca/kemp2013sleepedfx.md` ("Usia subjek ST tidak disebutkan di halaman"); D-11.
- **Perbaikan:** "... merekam 22 subjek berusia 18--79 tahun (menurut lembar data subjek yang menyertai basis data) ...".

### R2-20
- **Tingkat:** kecil.
- **Lokasi:** `03_metode.tex` §Protokol Evaluasi (tidak ada definisi); dipakai di `04_hasil.tex` §Kinerja per Kelas dan §Uji Eksternal ("sensitivitas", "\eng{precision}", "porsi tebakan").
- **Masalah:** Sensitivitas hanya didefinisikan di keterangan Gambar 4, \eng{precision} dan porsi tebakan tidak didefinisikan, dan cara agregasi atas *seed* (rerata matriks per *seed*, DEF-06) tidak disebut di Metode. Pembaca tidak dapat membedakan nilai ini dari versi *ensemble* (ST-30 memberi angka berbeda, misalnya REM 86,0 → 77,4).
- **Bukti:** DEF-06; E-10–E-12; ST-24, ST-30.
- **Perbaikan:** Tambahkan di §Protokol Evaluasi: "Sensitivitas per kelas adalah diagonal matriks konfusi yang dinormalkan per baris, \eng{precision} adalah diagonal matriks yang dinormalkan per kolom, dan porsi tebakan adalah porsi \eng{epoch} yang diprediksi sebagai kelas itu. Untuk CNN, ketiganya dihitung per \eng{seed} lalu dirata-ratakan."

### R2-21
- **Tingkat:** kecil.
- **Lokasi:** `tab_hasil_utama.tex`, keterangan tabel (kolom "Lebih baik" tidak dijelaskan); `tab_data.tex` (kolom "Durasi (jam)").
- **Masalah:** Kolom "Lebih baik" tidak didefinisikan di keterangan `tab_hasil` (di `tab_ablasi` dan `tab_st` didefinisikan). Kolom "Durasi (jam)" berisi rerata per rekaman sebelum *trimming*, bukan total durasi.
- **Bukti:** DEF-03; D-07, D-09, D-14.
- **Perbaikan:** Tambahkan pada keterangan `tab_hasil`: "Lebih baik: jumlah subjek dengan \MF{} CNN > GBDT." Ganti judul kolom `tab_data` menjadi "Durasi rerata per rekaman (jam)".

### R2-22
- **Tingkat:** kecil.
- **Lokasi:** `tab_literatur.tex`, baris "SeqSleepNet\textsuperscript{a} ... Fpz-Cz ... 76,3".
- **Masalah:** Uji ulang SeqSleepNet oleh Eldele dkk. memakai masukan 3 *epoch* (Tabel VI). Baris AttnSleep sudah membedakan 1 dan 3 *epoch*, tetapi baris SeqSleepNet tidak. Penandaan tabel menjadi tidak konsisten.
- **Bukti:** LIT-08 ("SeqSleepNet (3 *epoch*)"); `matriks_literatur.md` (tabel pembanding: "Fpz-Cz, 3 *epoch*"); `catatan_baca/phan2019seqsleepnet.md`.
- **Perbaikan:** "SeqSleepNet, 3 \eng{epoch}\textsuperscript{a}".

### R2-23
- **Tingkat:** kecil.
- **Lokasi:** `tab_skala.tex`: "656 (12 konfigurasi; 3 \eng{seed}; 10--20 \eng{fold})" dan "per subjek: ..., validasi bersarang".
- **Masalah:** (a) Eksperimen kebocoran memakai satu *seed*, dan enam model akhir ST tidak berbasis *fold*. (b) "Validasi bersarang" lazim berarti validasi silang bersarang untuk penyetelan hiperparameter, padahal yang dilakukan adalah penyisihan subjek validasi di dalam setiap *fold* untuk penghentian dini.
- **Bukti:** S-05, S-09; `03_metode.tex` §Protokol Evaluasi.
- **Perbaikan:** "656 (12 konfigurasi; umumnya 3 \eng{seed} × 10--20 \eng{fold}; rincian di teks)" dan "... subjek validasi terpisah di setiap \eng{fold} untuk penghentian dini".

### R2-24
- **Tingkat:** kecil.
- **Lokasi:** `02_tinjauan.tex`: "TinySleepNet~\cite{supratak2020tinysleepnet} meringkas rancangan itu menjadi CNN kecil dan LSTM satu arah" dan "SleepTransformer ... \MF{}-nya 74,3, lebih rendah daripada pendahulunya".
- **Masalah:** (a) Status TinySleepNet [B\*]/[A]: "LSTM satu arah" berasal dari kode penulis (jenis sel tidak diperiksa), bukan dari teks makalah. (b) Phan dkk. menyatakan kinerjanya di bawah *pesaing* pada SleepEDF-78. Kata "pendahulunya" mengandaikan garis model yang sama, dan hal itu tidak dinyatakan sumber.
- **Bukti:** `catatan_baca/supratak2020tinysleepnet.md`; `phan2022sleeptransformer.md` (Bag. VI-C-1).
- **Perbaikan:** "TinySleepNet meringkas rancangan itu menjadi CNN kecil dengan satu lapis RNN" dan "... 74,3, yang menurut penulisnya sendiri di bawah model pesaing".

### R2-25
- **Tingkat:** kecil.
- **Lokasi:** `01_pendahuluan.tex`: "Pemakaian EEG, EOG, dan EMG sekaligus masih jarang~\cite{zheng2022mmasleepnet,pathak2021stqs}, padahal EOG dan EMG adalah penentu REM."
- **Masalah:** Kedua rujukan adalah contoh studi yang memakai ketiga sinyal, bukan bukti bahwa pemakaiannya jarang; bukti kelangkaannya adalah Loh dkk. Klaim "EOG dan EMG adalah penentu REM" tidak diberi rujukan. Selain itu, Loh dkk. tidak konsisten secara internal: teks Bagian 6.3 menyebut 25%, sedangkan Gambar 8 menghitung 14 dari 36 studi (39%). "Sekitar seperempat" mengikuti pernyataan penulis dan dapat dipertahankan.
- **Bukti:** `catatan_baca/loh2020automated.md` (Gambar 8 dan Bagian 6.3); `pathak2021stqs.md` ([A]); K-05.
- **Perbaikan:** "Pemakaian EEG, EOG, dan EMG sekaligus baru ditemukan pada sedikit studi, misalnya~\cite{zheng2022mmasleepnet,pathak2021stqs}, padahal gerak mata cepat dan tonus otot yang rendah adalah penanda REM~\cite{iber2007aasm}."

### R2-26
- **Tingkat:** kecil.
- **Lokasi:** `02_tinjauan.tex`: "EEGSNet melaporkan \MF{} 87,78 pada data delapan subjek yang dibagi per \eng{epoch}, tetapi 77,26 pada SC-78 dengan pembagian per subjek".
- **Masalah:** Kedua angka berasal dari himpunan data yang berbeda (EDF-8 vs SC-78), sehingga selisihnya bukan ukuran kebocoran. Kalimat ini ditempatkan sebagai "gejala" kebocoran tanpa keterangan bahwa perbandingannya tidak terkontrol.
- **Bukti:** LIT-11c ("himpunan data berbeda"); `catatan_baca/li2022deep.md` ("bukan perbandingan terkontrol").
- **Perbaikan:** Tambahkan: "... (himpunan datanya berbeda, sehingga selisih ini bukan ukuran langsung kebocoran)".

### R2-27
- **Tingkat:** kecil.
- **Lokasi:** `02_tinjauan.tex` ("Tanpa penyetelan, \MF{} turun menjadi 73,0, dan penyetelan menaikkannya ke 76,2") dan `05_diskusi.tex` ("transfer dari MASS ke ST tanpa penyetelan menurunkan \MF{} menjadi 73,0").
- **Masalah:** Titik acuan penurunannya tidak disebut, dan catatan baca tidak memuat MF1 *in-domain* untuk konfigurasi EEG·EOG·EMG. Pembanding yang tersedia di sumber adalah pelatihan dari nol pada ST (74,5) dan *finetuning* (76,2).
- **Bukti:** LIT-13; `catatan_baca/phan2021towards.md` (Tabel IV).
- **Perbaikan:** "Transfer langsung tanpa penyetelan memberi \MF{} 73,0, lebih rendah daripada model yang dilatih dari nol pada ST (74,5) maupun yang disetel ulang (76,2)~\cite{phan2021towards}."

### R2-28
- **Tingkat:** kecil.
- **Lokasi:** `05_diskusi.tex` §Mengapa Konteks Waktu Dominan: "konteks 15 \eng{epoch} menaikkan \MF{} model berbasis Transformer dari 74,7 menjadi 79,4~\cite{pradeepkumar2024toward}" dan "manfaat konteks dalam rentang yang diuji sudah tercapai pada 5 menit"; `04_hasil.tex` §Hasil Utama: "Penurunan berasal dari subjek uji SC-78 yang lebih sulit."
- **Masalah:** (a) Pada CMT, kenaikan konteks dibarengi kenaikan parameter (sekitar 0,32 juta → 4,05 juta) dan penyetelan pada *fold* uji, sehingga hasilnya tidak sepenuhnya "independen" dan terisolasi. (b) "Sudah tercapai pada 5 menit" adalah klaim kesetaraan, padahal yang diuji adalah tidak adanya perbedaan bermakna. Peta klaim K-43 sengaja melemahkan klaim ini. (c) Kalimat kausal "Penurunan berasal dari ..." lebih kuat daripada bukti eksploratif E-17 (K-41: jumlah dan keragaman data tidak dapat dipisahkan).
- **Bukti:** `catatan_baca/pradeepkumar2024toward.md`; K-43, K-41; E-17; tabel "kalimat yang dilemahkan" di peta klaim (CATATAN 9.3).
- **Perbaikan:** (a) "... dari 74,7 menjadi 79,4, walaupun model berurutan itu juga jauh lebih besar". (b) "... jendela 10 \eng{epoch} (5 menit) tidak terbukti lebih buruk daripada jendela yang lebih panjang." (c) "Jadi \MF{} gabungan SC-78 yang lebih rendah kemungkinan mencerminkan subjek uji tambahan yang lebih sulit, bukan model yang memburuk."

### Catatan tambahan (bukan temuan isi)

- Label panel bawah Gambar 6 ("Semua sinyal − EEG saja") berbeda dari istilah di teks dan Tabel 5 ("CNN + Bi-LSTM − CNN EEG saja"). Sebaiknya istilahnya diseragamkan.
- Pada Gambar 5, label "S36" menimpa teks legenda "GBDT lebih baik (30)". Isinya benar (48 + 30 = 78), tetapi tata letaknya perlu dirapikan.
- `main.pdf` terlindung kata sandi, sehingga tidak dapat dibaca alat telaah. Gambar diperiksa dari `latex/gambar/*.pdf`.

## Yang sudah diperiksa dan ternyata benar

**Angka dan konteks (prosa dan tabel):**
- Data: 197 rekaman, 100 subjek; SC-78 153/78, 25–101 tahun, 22,7 jam; SC-20 39/20, subjek 0–19, 25–34 tahun, 22,9 jam; ST 44/22, 18–79 tahun, 8,6 jam, median 35 vs 57 tahun (D-01–D-14).
- Porsi kelas di `tab_data`: SC-78 (P-05); SC-20 dihitung ulang dari P-07 (19,58 / 6,63 / 42,07 / 13,48 / 18,24); ST (P-25).
- *Pre-processing*: 298 *epoch* −1 (0,15%); 68,8% Wake; 285.433 → 65.941; 195.469 berlabel; selisih 10 Wake terhadap Eldele dkk.; filter; rasio IQR 7,9 dan 73,5; EMG 4,2% negatif di 119/153 rekaman; kemiringan −0,874 paling simetris dan AUC 0,850 tertinggi dari empat cara; 17 rekaman EMG bertanda, 11 milik subjek ≥ 80 tahun; 0,0078; 42.405 = 21.157 + 21.248 (P-01–P-20).
- *Baseline*: 33 fitur (2 × 12 + 5 + 4), 165 kolom, hiperparameter (B-01, B-02).
- Arsitektur: kernel 50/6 dan 400/50; tiga blok konvolusi per jalur (diperiksa di `src/sleep_dl.py`); 128 + 64 + 32 = 224; parameter Bi-LSTM 757.760 dihitung ulang dari 2 lapis × 2 arah × 128 unit; total 1.089.477; 69,6%; jumlah komponen Gambar 2 (C-01–C-04).
- Pelatihan dan protokol: AdamW, kesabaran 6, maks. 30, 32 × 20 = 640, *batch* lengan jendela 10 dan 30 (64 dan 21 jendela, `nb06.md`), uji γ = 0 sama dengan CE (`nb04.md`), MF1 validasi 82,5 vs 82,4 (C-05–C-10).
- Hasil utama SC-20 dan SC-78, termasuk seluruh isi `tab_hasil` (B-03–B-06, C-09, C-11, E-02–E-05, A-17).
- Tiga kegagalan muncul pada ketiga *seed*: MF1 subjek 36 = 43,8 / 41,5 / 41,1; subjek 17 = 46,9 / 57,3 / 58,0; subjek 25 = 64,0 / 65,4 / 64,6, dibandingkan *baseline* 67,1 / 69,5 / 80,0 (dihitung ulang dari `ce_seed*.npz`).
- Klaim "IK mencakup nol karena beberapa subjek gagal besar": tanpa tiga subjek itu, rerata +1,84 [0,94; 2,81] (dihitung ulang).
- Usia: 79,0 → 68,7 dan 80,4 → 71,2; r = 0,07; EMG bertanda +3,3 (11) vs +1,1 (26) (E-13–E-15, CSV).
- Sensitivitas, *precision*, dan porsi tebakan SC-78 serta pergeseran akibat bobot kelas di SC-20 (B-12–B-14, E-10–E-12, A-22).
- Seluruh isi `tab_ablasi` dan prosa ablasi: −2,34 [−3,43; −1,37], 3/20, Holm < 0,001; F1 per kelas tanpa Bi-LSTM; pergantian tahap 19,5 / 12,3 / 15,1 / 10,6–11,5; kontras 2×2; tangga modalitas CNN dan GBDT (A-01–A-22, B-08).
- Kebocoran: 80,4 → 90,6, 79,2 → 86,2, F1-N1, dan κ (L-01–L-05).
- Seluruh isi `tab_st`, termasuk simpangan baku plasebo/temazepam model EEG saja (±1,2, dicocokkan dengan `08_st_metrics.csv`) dan κ GBDT ST 0,739, yang kebetulan sama dengan SC-78 (diperiksa di CSV).
- Prosa ST: sensitivitas dan konfusi REM/N3, F1 plasebo → temazepam, komposisi tahap pakar vs model, perbandingan Holm, dan kelompok usia (ST-05–ST-29).
- `tab_literatur` dan prosa perbandingan literatur: semua MF1/κ/F1-N1 cocok dengan LIT-07–LIT-10f; rentang 71,8–79,5; urutan baris sesuai MF1.
- `tab_skala`: 237.874; 656 / 131; 27 perbandingan; ≈ 20 jam (S-03–S-12).

**Definisi metrik:**
- MF1 gabungan (DEF-01) dan MF1 per subjek (DEF-02) dibedakan dengan benar di Metode dan dipakai konsisten di Hasil ("selisih per subjek", "\MF{} per subjek", "\MF{} gabungan").
- "Lebih baik pada *n* subjek" sesuai DEF-03 di `tab_hasil`, `tab_ablasi`, `tab_st`, dan prosa.
- Holm pada dua keluarga sesuai DEF-04 (lihat R2-07 untuk kalimat Metode); κ sesuai DEF-05; inferensi jendela setengah tumpang-tindih sesuai DEF-08.

**Sitasi (klaim didukung catatan baca, status sesuai):** rosenberg2013aasm, lee2022interrater, phan2022automatic, loh2020automated (kualitatif), supratak2017deepsleepnet (kernel, *oversampling*, *trimming* ±30 menit, 76,9/46,6), eldele2021attention (75,1/78,1, bobot N1 tertinggi, jumlah *epoch* Tabel I, hiperparameter dari *fold* uji), zheng2022mmasleepnet (masukan sama, bobot N1 1,80, uji ulang), jia2021salientsleepnet, phan2022xsleepnet (+0,8 EOG), pradeepkumar2024toward (15 *epoch*, 74,7 → 79,4), phan2022sleeptransformer (74,3 → 78,8), duan2021novel (fusi ≈ 4 poin, *recall* N1 28,9%), satapathy2024machine (63 fitur, AdaBoost + RF), pathak2021stqs dan efe2023cosleepnet ([A], dipakai tanpa angka), saeb2017need, kapoor2023leakage (8 jenis), li2022deep (titik henti dengan data uji), zhao2022deep (89,91, 9 subjek latih), perslev2021usleep (ST ikut dilatih), phan2021towards (malam plasebo, 73,0/76,2), plante2015effects, plante2016effects, dan kemp2013sleepedfx (deskripsi SC/ST, "kesulitan ringan memulai tidur", dosis tidak disebut, EMG *envelope* 1 Hz, R&K oleh teknisi, ODC-By 1.0). Semua kunci `\cite` ada di `refs.bib`. Tidak ada rujukan [A] yang memberi angka.

**Konsistensi antarbagian dan gambar:**
- Abstrak, Hasil, Diskusi, dan Kesimpulan memakai angka yang sama (78,0 ± 0,6; 0,774; 76,5; 0,739; 48/78; *p* = 0,005; −2,34; 10,2; 79,0; 3,17 ≈ 3,2). Abstrak bahasa Indonesia dan Inggris setara isinya.
- Rujukan `\cref` ke tabel dan gambar menunjuk isi yang benar.
- Keterangan Gambar 1–7 sesuai isi gambar: alur dan angka (Gambar 1); komponen dan parameter (Gambar 2); 414.961 → 195.469 dan porsi kelas (Gambar 3); konfusi SC-78 dengan diagonal 92 / 51 / 87 / 73 / 86 dan pola N1 → N2/W serta N3 → N2 (Gambar 4); legenda 48 vs 30 dan rerata +1,06 (Gambar 5); penanda terisi hanya untuk tanpa Bi-LSTM dan semua sinyal − EEG saja (Gambar 6); REM 85 → 77, REM → N2 11 → 21, N3 81 → 89, serta warna biru naik dan merah turun (Gambar 7).
