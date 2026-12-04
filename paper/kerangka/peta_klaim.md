# Peta klaim

Diperbarui: 3 Desember 2026 (Tahap 2). Setiap klaim yang akan ditulis di makalah (dan slide) tercantum di sini bersama buktinya. Kalimat di kolom "Klaim" adalah rumusan terkalibrasi: boleh dilemahkan saat menulis, tidak boleh dikuatkan.

**Kekuatan klaim:**
- **T** = terbukti: fakta data atau uji yang bermakna (setelah koreksi bila ada keluarga uji).
- **K** = konsisten tetapi belum bermakna, atau deskriptif tanpa uji formal; ditulis dengan "cenderung", "lebih baik pada sebagian besar", "tidak berbeda bermakna".
- **D** = dugaan atau penjelasan mekanisme yang belum diuji; ditulis eksplisit sebagai dugaan.
- **L** = latar dari literatur; kekuatan mengikuti sumber, angka hanya dari rujukan [B].

ID fakta merujuk `fakta_angka.md`; kunci rujukan merujuk `latex/refs.bib`; G = gambar, T = tabel (nomor sesuai `kerangka.md`).

## I. Pendahuluan

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-01 | Penilaian tahap tidur manual oleh klinisi menurut aturan AASM padat karya dan memakan waktu, sehingga tidak cocok untuk data berskala besar. | phan2022automatic (Bag. 1) | L |
| K-02 | Kesepakatan antarpakar terbatas: 82,6% keseluruhan dan 63,0% untuk N1; κ antarpakar 0,76 dan hanya 0,24 untuk N1. | LIT-01, LIT-02, LIT-03c; rosenberg2013aasm, lee2022interrater | L |
| K-03 | Data dinilai dengan R&K dan dipetakan ke lima kelas AASM (tahap 3 + 4 → N3). | rechtschaffen1968manual, iber2007aasm, kemp2013sleepedfx; P-02 | L |
| K-04 | Sebagian besar sistem *deep learning* memakai pengode per *epoch* (umumnya CNN) dan pengode urutan (umumnya RNN) yang dilatih *end-to-end*. | phan2022automatic (Bag. 3); supratak2017deepsleepnet, phan2019seqsleepnet, eldele2021attention | L |
| K-05 | Celah modalitas: mayoritas studi memakai EEG; hanya sekitar seperempat memakai campuran sinyal, dan pemakaian EEG + EOG + EMG sekaligus jarang. | LIT-14; loh2020automated, zheng2022mmasleepnet, pathak2021stqs | L |
| K-06 | Celah N1: F1-N1 tetap jauh di bawah MF1 pada semua model pembanding (40,4–54,3 pada SC-78), walaupun penanganan ketimpangan beragam (*oversampling*, CE berbobot, *focal loss*). | T6; LIT-07–LIT-10f; supratak2017deepsleepnet, eldele2021attention, duan2021novel, efe2023cosleepnet | L |
| K-07 | Celah arsitektur: model makin kompleks (*attention*, Transformer, *multi-view*), tetapi kontribusi komponen jarang diisolasi dengan protokol seragam; Transformer tidak otomatis unggul tanpa pralatih. | jia2021salientsleepnet, phan2022xsleepnet, phan2022sleeptransformer (LIT-10e), pradeepkumar2024toward | L |
| K-08 | Celah validasi: pembagian per *epoch* atau per rekaman menggelembungkan skor, dan sebagian studi *sleep staging* memilih titik henti dengan data uji atau tanpa validasi silang. | LIT-11, LIT-11b, LIT-11c, LIT-16; saeb2017need, kapoor2023leakage, li2022deep, zhao2022deep | L |
| K-09 | Celah generalisasi: studi lintas data umumnya melatih atau menyetel ulang model dengan data sasaran; dalam literatur yang ditinjau belum ditemukan uji *zero-shot* pada rekaman di bawah obat tidur dengan kontrol perangkat dan usia. | LIT-13; perslev2021usleep, phan2021towards | L (dirumuskan "dalam literatur yang ditinjau") |
| K-10 | Pertanyaan penelitian P1–P4. | CATATAN 1.2 | – |
| K-11 | Kontribusi: (1) evaluasi terkontrol komponen (2×2 *loss*, konteks, modalitas) dengan uji per subjek; (2) pengukuran kebocoran pada model yang sama dan *baseline*; (3) uji eksternal *zero-shot* pada ST dengan kontrol perangkat dan usia; (4) pelaporan per subjek, 3 *seed*, koreksi Holm. | S-05–S-14; T1 | T |

## II. Tinjauan Pustaka

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-12 | DeepSleepNet memperkenalkan CNN dua jalur (kernel pendek untuk waktu, panjang untuk frekuensi) + Bi-LSTM; TinySleepNet meringkasnya; SeqSleepNet merumuskan *sequence-to-sequence*; SleepTransformer memakai Transformer. | supratak2017deepsleepnet, supratak2020tinysleepnet, phan2019seqsleepnet, phan2022sleeptransformer | L |
| K-13 | AttnSleep, SalientSleepNet, dan CMT memakai *attention*; CMT menunjukkan konteks 15 *epoch* menaikkan MF1 SC-78 dari 74,7 ke 79,4. | eldele2021attention, jia2021salientsleepnet, pradeepkumar2024toward; LIT-10f | L |
| K-14 | Studi multimodal: MMASleepNet memakai masukan yang sama dengan penelitian ini; SalientSleepNet dan XSleepNet memakai EEG + EOG (EOG menambah 0,8 MF1 pada XSleepNet2); Duan dkk. melaporkan fusi +4,03 poin; STQS memakai EEG + EOG + EMG di luar Sleep-EDF; Satapathy dkk. memakai fitur buatan tangan. | LIT-09, LIT-10d, LIT-15; zheng2022mmasleepnet, jia2021salientsleepnet, phan2022xsleepnet, duan2021novel, pathak2021stqs, satapathy2024machine | L |
| K-15 | *Focal loss* sudah dipakai pada *sleep staging*, tetapi N1 tetap sulit (*recall* N1 28,9% pada Duan dkk.). | LIT-15; duan2021novel, efe2023cosleepnet, lin2017focal | L |
| K-16 | Angka antarstudi sulit dibandingkan: laporan sendiri dan uji ulang berbeda hingga 3 poin (SalientSleepNet 79,5 vs 76,51; AttnSleep 75,1 vs 73,80); sebagian studi memilih hiperparameter atau titik henti dengan data uji. | LIT-09b, LIT-09c, LIT-09d; jia2021salientsleepnet, zheng2022mmasleepnet, eldele2021attention, li2022deep | L |
| K-17 | Ketidakcocokan data antar-perangkat dan populasi adalah salah satu tantangan; transfer MASS → ST tanpa penyetelan turun ke MF1 73,0. | LIT-13; phan2022automatic (Bag. 4.7), phan2021towards, perslev2021usleep | L |
| K-18 | Temazepam menaikkan aktivitas *spindle* dan menurunkan aktivitas gelombang lambat tanpa mengubah porsi REM secara bermakna (dewasa muda sehat, 15 mg, *open-label*). | LIT-12, LIT-12b; plante2015effects, plante2016effects, palagini2022pharmacotherapeutic | L |
| K-19 | Posisi: penelitian ini tidak mengusulkan arsitektur baru, tetapi mengevaluasi rancangan CNN + Bi-LSTM multimodal secara terkontrol. | K-11 | – |

## III. Metode

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-20 | Data: SC-78 (153 rekaman, 78 subjek, 25–101 tahun), SC-20 (39 rekaman, 20 subjek, 25–34 tahun, bagian SC-78), ST (44 rekaman, 22 subjek, 18–79 tahun, plasebo dan temazepam, *crossover*); kesulitan ringan memulai tidur, dosis tidak disebut. | D-01–D-18; kemp2013sleepedfx, kemp2000analysis, pollard2026physionet; T2 | T |
| K-21 | *Trimming* ±30 menit mengikuti konvensi literatur; jumlah *epoch* N1–REM identik dengan literatur, selisih hanya 10 Wake (SC-78) dan 1 Wake (SC-20). | P-03, P-04, P-07, LIT-04, LIT-05; supratak2017deepsleepnet, eldele2021attention | T |
| K-22 | *Epoch* tak dinilai dan *movement time* (298 di SC-78) tetap di urutan sebagai konteks tetapi tidak dihitung dalam *loss* dan metrik. | P-06 | T |
| K-23 | EEG/EOG difilter Butterworth orde 4, 0,3–35 Hz, fase nol; normalisasi *robust* per rekaman dipotong ±20; EMG *robust* + `arcsinh` karena 4,2% nilai negatif (AUC Wake vs REM 0,850). | P-09–P-13 | T |
| K-24 | Tidak ada rekaman yang dibuang; 17 rekaman EMG bertanda (11 milik subjek ≥ 80 tahun) dipertahankan dan dianalisis terpisah. | P-14, E-15, E-16 | T |
| K-25 | ST diolah identik (dibuktikan pada SC4001E), ditambah tiruan *envelope* EMG dan aturan EEG datar; 42.405 *epoch* berlabel diuji. | P-16–P-20 | T |
| K-26 | *Baseline*: 33 fitur per *epoch* (daya relatif Welch, Hjorth, kurtosis, EOG, EMG) + konteks ±2 (165 kolom), GBDT histogram scikit-learn dengan bobot kelas seimbang. | B-01, B-02; welch1967use, hjorth1970eeg, pedregosa2011scikit | T |
| K-27 | Arsitektur: cabang dua skala EEG/EOG (kernel 50 dan 400 sampel), cabang EMG, fusi 224, Bi-LSTM 2 lapis (128 per arah), keluaran per *epoch* atas jendela 20 *epoch*; 1.089.477 parameter, 69,6% di Bi-LSTM. | C-01–C-04; G2; supratak2017deepsleepnet, hochreiter1997long, schuster1997bidirectional, phan2019seqsleepnet | T |
| K-28 | Pelatihan: CE tanpa bobot; AdamW (laju 0,001, *weight decay* 10⁻⁴), *cosine*, *clipping* 1,0, *dropout* 0,3; *early stopping* pada MF1 validasi (kesabaran 6, maks. 30 putaran latih); 3 *seed*. | C-05; loshchilov2019decoupled, lin2017focal | T |
| K-29 | Evaluasi: *fold* identik dengan *baseline*; ±10% subjek latih sebagai validasi; MF1 gabungan (rerata ± sd 3 *seed*) dibedakan dari selisih MF1 per subjek (IK *bootstrap* 95%, Wilcoxon, Holm). κ menurut Cohen, ditafsirkan dengan skala Landis–Koch. | DEF-01–DEF-05, S-10, S-14; cohen1960coefficient, landis1977measurement, efron1979bootstrap, wilcoxon1945individual, demsar2006statistical, holm1979simple | T |
| K-30 | Konfigurasi dibekukan dari SC-20 sebelum SC-78 dijalankan; ST tidak dipakai untuk keputusan apa pun. | KEPUTUSAN K7, K9 | T |
| K-31 | Ablasi: setiap lengan mengubah satu faktor; *loss* dalam desain 2×2 (γ × bobot kelas); tangga modalitas; jendela 10/20/30; tanpa Bi-LSTM. | A-01–A-10, A-20 | T |
| K-32 | Eksperimen kebocoran: pembagian acak per *epoch* 20 *fold* pada SC-20, satu *seed*. | L-06 | T |
| K-33 | Uji eksternal: model dilatih ulang pada 70 subjek SC (validasi 8), diuji *zero-shot*; pembanding EEG saja dan GBDT; pembanding seusia; lima perbandingan dikoreksi Holm. | ST-01–ST-04 | T |
| K-34 | Skala: 787 model dilatih (656 DL, 131 GBDT), 12 konfigurasi CNN, sekitar 20 jam GPU, 27 perbandingan berpasangan per subjek. | S-05–S-12; T1 | T |

## IV. Hasil

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-35 | Pada SC-78, CNN mencapai MF1 78,0 ± 0,6 dan κ 0,774, dibandingkan 76,5 dan 0,739 pada *baseline*; κ tergolong substansial. | E-02, B-05, E-04; T3; landis1977measurement | T (deskriptif gabungan) |
| K-36 | Per subjek, CNN lebih baik pada 48 dari 78 subjek dan bermakna menurut Wilcoxon (*p* = 0,005), tetapi IK rerata selisih [−0,26; 2,29] masih mencakup nol karena beberapa subjek gagal besar. | E-05; G5 | T (Wilcoxon) / K (rerata) |
| K-37 | Pada SC-20, selisih +0,64 (12 dari 20 subjek, *p* = 0,475) tidak berbeda bermakna. | C-11 | K |
| K-38 | Tiga subjek turun 15–25 poin di ketiga *seed*; penyebabnya belum diselidiki. | E-08 | K |
| K-39 | F1 CNN lebih tinggi pada Wake, N2, REM; sensitivitas N1 dan N3 lebih rendah tetapi *precision*-nya lebih tinggi. Perbedaan ini konsisten dengan bobot kelas *baseline* (porsi tebakan N1 14,9% vs sebenarnya 11,0%), sejalan dengan efek bobot kelas di ablasi. | E-03, E-10–E-12, B-12–B-14, A-22; G4 | K |
| K-40 | Kedua model kehilangan sekitar 10 poin MF1 dari kelompok 25–39 ke ≥ 80 tahun; keunggulan CNN tidak berkorelasi dengan usia (r = 0,07). | E-13, E-14, B-10 | K |
| K-41 | Pada 20 subjek SC-20, pelatihan dengan sekitar 63 subjek lebih baik daripada 17 subjek (+1,15; *p* = 0,030 tanpa koreksi); jumlah dan keragaman data tidak dapat dipisahkan. | E-17 | K (eksploratif) |
| K-42 | Konteks waktu adalah satu-satunya komponen yang terbukti: tanpa Bi-LSTM MF1 turun 2,34 poin [−3,43; −1,37], hanya 3 dari 20 subjek lebih baik, *p* Holm < 0,001. | A-05; T4; G6 | T |
| K-43 | Jendela 10, 20, dan 30 *epoch* tidak berbeda (selisih ≈ 0); dalam rentang yang diuji, 10 *epoch* (5 menit) sudah memberi manfaat yang sama dengan jendela lebih panjang. | A-09, A-10, A-16 | K |
| K-44 | Tanpa konteks, prediksi berganti tahap 19,5 kali per jam, dibandingkan 12,3 pada pakar dan 10,6–11,5 pada model dengan konteks. | A-16 | K (deskriptif) |
| K-45 | *Focal loss* tidak lebih baik daripada CE (−0,07, *p* = 0,927; efek γ −0,44 [−1,02; 0,13], *p* = 0,231); bobot kelas hanya menukar sensitivitas dengan *precision* (N1 50,5 → 60,4% vs 55,9 → 49,9%). | A-02, A-12–A-15, A-22; T4 | K (hasil negatif) |
| K-46 | Pada SC-20, model dengan sinyal lebih sedikit tidak terbukti lebih buruk setelah koreksi (Fpz-Cz saja −1,75, *p* = 0,044, *p* Holm 0,352); tangga CNN landai (78,3 → 80,1) dibandingkan GBDT tanpa konteks (68,4 → 76,6); EMG menaikkan F1-REM 1,8 poin. | A-06–A-08, A-18, A-19, B-08 | K |
| K-47 | Pembagian acak per *epoch* menaikkan MF1 CNN dari 80,4 ke 90,6 (+10,2; satu *seed*) dan GBDT dari 79,2 ke 86,2 (+7,0); F1-N1 CNN 54,2 → 75,4. Kenaikan ini semu. | L-01–L-05; T4 | T (efek besar; satu *seed* disebut) |
| K-48 | Tanpa penyetelan, CNN mencapai MF1 79,0 ± 0,5 dan κ 0,761 di ST; pada kelompok usia yang sama hasilnya setara dengan SC-78 (18–39 tahun: 80,4 vs 80,4), sehingga angka ST yang lebih tinggi berkaitan dengan usia subjek ST yang lebih muda (median 35 vs 57). | ST-05, ST-12, ST-13; T5 | K |
| K-49 | Semua sinyal lebih baik daripada EEG saja di ST: +3,17 [1,92; 4,45], 20 dari 22 subjek, *p* Holm < 0,001; terutama REM (F1 87,6 vs 79,8). | ST-19, ST-09, ST-11; G6 | T |
| K-50 | CNN vs GBDT di ST: +1,91 [0,41; 3,68], 14 dari 22, *p* = 0,036, tidak bermakna setelah koreksi Holm (0,144); arahnya sama dengan SC-78. | ST-18, E-05 | K |
| K-51 | Temazepam vs plasebo tidak berbeda bermakna (CNN +2,33, *p* Holm 0,529; EEG saja dan GBDT *p* Holm 1,000). | ST-15–ST-17 | K |
| K-52 | Di bawah temazepam, kesalahan bergeser: sensitivitas REM 85,3% → 76,9% dan REM terbaca N2 11,3% → 20,9%, sedangkan N3 80,8% → 88,8%; pola sama muncul pada model EEG saja dan GBDT. | ST-24–ST-29, ST-10; G7 | K (deskriptif, tanpa uji formal) |
| K-53 | Menurut pakar porsi REM hampir tidak berubah (+0,3 poin), tetapi model melaporkan −1,5 poin dan melebihkan kenaikan N2 (+5,9 vs +3,9). | ST-20–ST-22 | K (deskriptif) |
| K-54 | Pada SC-78 per subjek, model setara dengan model terbitan (rentang 71,8–79,5), tidak jelas unggul; F1-N1 52,7 termasuk kelompok atas tetapi bukan tertinggi. | T6; LIT-07–LIT-10f | K |

## V. Diskusi

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-55 | P1: keunggulan atas *baseline* konsisten arahnya di tiga data (+0,6, +1,1, +1,9 per subjek), bermakna menurut Wilcoxon hanya di SC-78; rerata per subjek belum terbukti. | C-11, E-05, ST-18 | K |
| K-56 | Dominannya konteks waktu konsisten dengan aturan penilaian yang memakai *epoch* tetangga dan dengan temuan independen CMT. | K-42, K-13; iber2007aasm, pradeepkumar2024toward | D (penjelasan) |
| K-57 | *Focal loss* diduga tidak membantu karena ketimpangan setelah *trimming* hanya sedang (N2 : N3 ≈ 5 : 1) dan kesulitan N1 berasal dari label yang ambigu, bukan dari banyaknya *epoch* mudah. | P-05, LIT-02, LIT-03c; lin2017focal | D |
| K-58 | Penggelembungan lebih besar pada CNN (+10,2) daripada GBDT (+7,0); dugaan: model besar menghafal ciri khas satu malam. Angka literatur dari pembagian per *epoch* tidak sebanding dengan hasil per subjek. | L-03, L-05, LIT-11c; kapoor2023leakage, saeb2017need | T (selisih) / D (penyebab) |
| K-59 | Selisih antarstudi di bawah sekitar 2 poin tidak dapat ditafsirkan karena *fold*, masukan, *trimming*, dan sumber angka berbeda; selisih laporan sendiri vs uji ulang mencapai 3 poin. | K-16; LIT-09b–LIT-09d | K |
| K-60 | Pergeseran REM → N2 konsisten dengan menguatnya aktivitas *spindle* di bawah temazepam (porsi daya sigma N2: 3,1% → 5,5%); mekanisme ini dugaan yang belum diuji. Implikasinya, model berisiko bias bila dipakai mengukur efek obat pada REM. | P-21, K-52, K-18; plante2015effects, palagini2022pharmacotherapeutic | D (mekanisme) / K (implikasi) |
| K-61 | Generalisasi *zero-shot* tanpa penurunan pada usia sama; "eksternal" terbatas pada perangkat, kondisi, dan subjek (basis data, montase, dan aturan R&K sama). | K-48; perslev2021usleep, phan2021towards | K |
| K-62 | Keterbatasan: tiga kegagalan belum diselidiki; ablasi hanya 20 subjek muda (daya uji rendah); tanpa penyetelan; *early stopping* berisik; *baseline* berbobot vs CNN tidak; normalisasi seluruh malam; tiruan EMG; kebocoran satu *seed*; ST 60–79 hanya 4 subjek. | E-08, A-*, E-18, ST-13, L-06 | – |
| K-63 | κ model (0,774 di SC-78, 0,761 di ST) sebanding besarnya dengan κ antarpakar 0,76, tetapi kedua angka tidak setara (model vs satu pakar, bukan antarpakar). | E-02, ST-05, LIT-03c; lee2022interrater | K |
| K-64 | Penurunan kinerja dengan usia sejalan dengan perubahan arsitektur tidur pada usia lanjut (N3 13,5% → 2,8% di SC). | E-13, D-19 | K |

## VI. Kesimpulan

| ID | Klaim | Bukti | Kekuatan |
|---|---|---|---|
| K-65 | Ringkasan P1–P4 (K-55, K-42/K-45, K-47, K-48/K-52) dan pekerjaan lanjutan. | – | mengikuti klaim asal |

## Revisi R1 (4 Desember 2026): klaim baru

Penomoran bab berubah: I → 1 (1.1 Latar Belakang memuat isi II lama), III → 2, IV → 3, V → 4, VI → 5. Klaim K-12–K-19 (Tinjauan Pustaka) kini dipakai di 1.1 langkah "kompilasi solusi". K-62 (keterbatasan) dirujuk dari subbab 4.2 yang baru.

| ID | Klaim | Bagian | Bukti | Kekuatan |
|---|---|---|---|---|
| K-66 | Penilaian tahap tidur adalah dasar penapisan, penilaian, dan diagnosis gangguan tidur, dari apnea tidur obstruktif sampai narkolepsi. | 1.1 masalah | phan2022automatic (Bag. 1) | L |
| K-67 | Penilaian manual memakan waktu sehingga mahal, dan tidak dapat diperluas untuk melayani jutaan penderita gangguan tidur. | 1.1 masalah, risiko | phan2022automatic (Bag. 1, Bag. 2 butir 1) | L |
| K-68 | Ketidaksepakatan penilai terbawa ke model yang dilatih dari label mereka. | 1.1 risiko | phan2022automatic (Bag. 4.9) | L |
| K-69 | Ketidakcocokan data antarinstitusi, demografi, dan perangkat menurunkan akurasi model pada data baru, bahkan bila model dilatih dengan data besar. | 1.1 perbandingan | phan2022automatic (Bag. 4.7) | L |
| K-70 | Skor yang menggelembung akibat kebocoran membuat model tampak lebih siap dipakai daripada kenyataannya. | 1.1 perbandingan | saeb2017need; L-01–L-05 (diukur di 3.4) | L |
| K-71 | Empat tujuan penelitian yang mencerminkan P1–P4. | 1.3 | – (pernyataan tujuan) | – |
| K-72 | Tiga kegagalan besar muncul pada ketiga *seed*, dan tidak satu pun subjeknya bertanda EMG bermasalah. | 4.2 | E-08, E-34; nb05 (kegagalan pada ketiga *seed*) | T (deskriptif) |
| K-73 | Pada subjek 36 dan 25, CNN hampir tidak pernah mengenali N3 (sensitivitas 3,5% dan 1,1%), sedangkan GBDT mengenalinya (79,2% dan 87,5%) dan median subjek lain 77,2%; 95,1% dan 98,9% *epoch* N3 dibaca N2. | 4.2 | E-30, E-31, E-33 | T (deskriptif) |
| K-74 | Dugaan penyebab N3 → N2: (a) CE tanpa bobot menggeser ambang menjauhi N3 (sensitivitas N3 keseluruhan 73,2 vs 84,6); (b) N3 dinilai dari amplitudo gelombang lambat, sedangkan normalisasi per rekaman menghapus amplitudo absolut, dan amplitudo gelombang lambat melemah dengan usia serta berbeda antarjenis kelamin. GBDT pada data olahan yang sama tetap mengenali N3, sehingga (b) saja tidak cukup. | 4.2 | E-10; rechtschaffen1968manual, iber2007aasm; mourtazaev1995age [A]; nb03 (GBDT memakai *cache* yang sama) | D |
| K-75 | Pada subjek 36, REM tidak pernah diprediksi dan 43,6% *epoch* REM dibaca N2. Dugaan: REM dengan sedikit gerak mata atau tonus otot sisa, atau masalah kanal yang tidak tertangkap pemeriksaan mutu (yang hanya memeriksa EMG dan EEG datar). | 4.2 | E-31; Metode 2.2 (pemeriksaan mutu) | T (fakta) + D (penyebab) |
| K-76 | Pada subjek 17 (31 tahun), hanya 36,8% Wake dikenali dan 36,9% dibaca REM, pada kedua malam; kegagalan sudah tampak pada model SC-20 (MF1 63,8). Dugaan: Wake tenang dengan gerak mata dan tonus otot rendah menyerupai REM pada EOG dan EMG. | 4.2 | E-32, E-35 | T (fakta) + D (penyebab) |
| K-77 | MF1 per subjek kedua model turun sekitar 10 poin dari 25–39 ke ≥ 80 tahun, tetapi keunggulan CNN tidak berkorelasi dengan usia; komposisi tahap bergeser (N3 13,5% → 2,8%, N1 6,6% → 12,6%, Wake 19,6% → 48,0%). | 4.2 | E-13, E-14, D-19 | T (deskriptif) |
| K-78 | Dugaan penyebab penurunan dengan usia: N1 (kelas tersulit) membesar dan N3 menyusut sehingga F1 kelas kecil tidak stabil padahal berbobot sama dalam MF1; gelombang lambat melemah dengan usia. | 4.2 | D-19, DEF-02; mourtazaev1995age [A] | D |
| K-79 | Kegagalan terpusat pada kebingungan kelas tertentu, bukan penurunan menyeluruh; langkah berikut adalah memeriksa sinyal mentah dan melatih ulang dengan bobot kelas. | 4.2, 5 | E-31–E-33 | D (rencana) |
| K-80 | Definisi formal F1 per kelas, MF1, κ, dan *focal loss* berbobot. | 2.5, 2.6 | DEF-01, DEF-05; lin2017focal | – (definisi) |

Rujukan yang dipulihkan: **mourtazaev1995age** [A] (dihapus dari `_dikeluarkan.txt`), hanya untuk klaim kualitatif K-74 dan K-78 tanpa angka dari sumber. Total rujukan menjadi 32 (audit sitasi: 32 dikutip = 32 entri).

### Revisi R1, sesudah tinjauan R1R2 dan R3 (4 Desember 2026)

| ID | Perubahan | Bukti |
|---|---|---|
| K-74 | Dugaan "CE tanpa bobot menjauhi N3" diperlemah: porsi tebakan N3 CNN ≈ porsi sebenarnya; bobot kelas di SC-20 hanya +3,7 poin sensitivitas N3. Ditulis "kurang meyakinkan" | E-36, A-22 |
| K-75 | Dugaan normalisasi dipertahankan sebagai kemungkinan; argumen *baseline* direvisi (fitur GBDT sebagian besar tak bergantung skala). Argumen usia/jenis kelamin untuk subjek 36 dan 25 dihapus (usia di sekitar median; subjek 25 perempuan) | D-05, E-13, E-32 |
| K-76 | Subjek 17: klaim "sudah gagal di SC-20" dihapus (salah); kegagalan khas W → REM baru muncul di SC-78; REM terpusat di malam kedua | E-37, E-38 |
| K-81 | Subjek 36: sebaran amplitudo EOG terkecil dari 153 rekaman (sejalan dengan dugaan masalah kanal, belum bukti) | E-39 |
| K-82 | Diskusi P2: kemungkinan penyebab modalitas tak bermakna di SC-20 tetapi bermakna di ST (daya uji; REM) | A-06, ST-09, ST-28 |
| K-83 | Diskusi temazepam: \MF{} tidak turun kemungkinan karena F1-REM turun diimbangi F1-N3 naik | ST-10 |
| K-84 | Diskusi P1: ST tidak bermakna sesudah Holm kemungkinan karena daya uji (22 subjek, 5 perbandingan) | ST-18 |

## Cakupan rujukan

Setiap entri `refs.bib` (45) melayani minimal satu klaim:

| Kunci | Klaim |
|---|---|
| rosenberg2013aasm | K-02, K-57 |
| lee2022interrater | K-02, K-57, K-63 |
| phan2022automatic | K-01, K-04, K-17 |
| rechtschaffen1968manual, iber2007aasm | K-03, K-56 |
| kemp2013sleepedfx, kemp2000analysis, pollard2026physionet | K-03, K-20 |
| supratak2017deepsleepnet | K-04, K-06, K-12, K-21, K-27 |
| phan2019seqsleepnet | K-04, K-12, K-27 |
| eldele2021attention | K-04, K-06, K-13, K-16, K-21 |
| supratak2020tinysleepnet | K-12, K-54 |
| phan2022sleeptransformer | K-07, K-12 |
| jia2021salientsleepnet | K-07, K-13, K-14, K-16 |
| pradeepkumar2024toward | K-07, K-13, K-56 |
| phan2022xsleepnet | K-07, K-14 |
| zheng2022mmasleepnet | K-05, K-14, K-16 |
| pathak2021stqs | K-05, K-14 |
| loh2020automated | K-05 |
| duan2021novel | K-06, K-14, K-15 |
| efe2023cosleepnet | K-06, K-15 |
| satapathy2024machine | K-14 |
| li2022deep | K-08, K-16 |
| zhao2022deep | K-08 |
| saeb2017need, kapoor2023leakage | K-08, K-58 |
| perslev2021usleep, phan2021towards | K-09, K-17, K-61 |
| plante2015effects, plante2016effects, palagini2022pharmacotherapeutic | K-18, K-60 |
| welch1967use, hjorth1970eeg, pedregosa2011scikit | K-26 |
| hochreiter1997long, schuster1997bidirectional | K-27 |
| loshchilov2019decoupled | K-28 |
| lin2017focal | K-15, K-28, K-57 |
| cohen1960coefficient, landis1977measurement | K-29, K-35 |
| efron1979bootstrap, wilcoxon1945individual, demsar2006statistical, holm1979simple | K-29 |

Rujukan [A] (kemp2000analysis, pollard2026physionet, efe2023cosleepnet, pathak2021stqs, ohayon2004meta, demsar2006statistical) hanya melayani klaim tanpa angka dari sumber itu.

## Kalimat klaim yang dilemahkan dari dokumen sebelumnya

| Dokumen | Kalimat lama | Kalimat di makalah | Alasan |
|---|---|---|---|
| Runbook §3, CATATAN 3.3 | F1-N1 52,7 "termasuk yang tertinggi" | "termasuk kelompok atas" | CMT 54,3 dan SalientSleepNet 54,2 (⏸2) |
| CATATAN 9.3 | "Lima menit konteks sudah cukup" | "jendela 10, 20, dan 30 *epoch* tidak berbeda" | Tidak ada uji di bawah 10 *epoch* selain 1 |
| CATATAN 10.4 | "Model menggeneralisasi" | "tidak ada penurunan pada kelompok usia yang sama; eksternal terbatas pada perangkat, kondisi, dan subjek" | Basis data dan aturan penilaian sama |
| CATATAN 2.11 | "REM berkurang adalah artefak model" | "model melaporkan penurunan REM yang tidak tercatat pakar" | Pergeseran deskriptif, tanpa uji formal |
| CATATAN 2.7 / Runbook B5 | "Bobot kelas hanya menukar sensitivitas dengan *precision*" | dipertahankan, dengan angka A-22 | Terverifikasi dari `.npz` |
