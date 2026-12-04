# Matriks literatur

Diperbarui: 3 Desember 2026 (akhir Tahap 1). Semua rujukan di bawah telah diperiksa terhadap sumber aslinya oleh empat penelaah terpisah. Rincian setiap rujukan (lokasi angka, BibTeX, perbedaan dengan dokumen kelompok) ada di `catatan_baca/<kunci>.md`; ringkasan per kelompok di `_hasil_A_benchmark.md`, `_hasil_B_kelompok.md`, `_hasil_C_dasar.md`, dan `_hasil_D_baru.md`.

## Kode status

- **[B]** dibaca ulang dari sumber asli; angka hanya diambil dari tabel yang dibaca. Hanya rujukan [B] yang boleh memberi angka di makalah.
- **[A]** abstrak atau metadata saja; boleh untuk klaim kualitatif atau sitasi wajib, tidak untuk angka.
- **[S]** rujukan standar atau buku teks; metadata diverifikasi (Crossref, Europe PMC, JMLR, arXiv, JSTOR).
- **[B\*]** TinySleepNet: angka hasil dibaca dari gambar tabel di repositori penulis dan bobot kelas dari kode penulis; teks makalah hanya abstrak.

## Ringkasan

- **Di `paper/latex/refs.bib`:** 45 entri (31 dari catatan baca, 14 standar). Rincian status: 26 [B], 1 [B\*], 6 [A], 12 [S] + 1 [A] metode (Demšar 2006).
- **Audit sitasi (`paper/tools/audit_sitasi.py`):** 38 DOI cocok dengan Crossref; DOI dataset PhysioNet terdaftar di DataCite; 6 entri tanpa DOI (2 buku standar, JMLR ×2, ICLR, JSTOR) diverifikasi lewat halaman resmi. Satu catatan: XSleepNet tercatat 2021 di Crossref (versi *early access*); terbitan akhir vol. 44(9), 2022 (Europe PMC).
- **Dikeluarkan:** 10 rujukan terverifikasi tidak dimasukkan (bagian D, `_dikeluarkan.txt`).
- **Baru (Tahap 1.2):** 9 rujukan (XSleepNet, SleepTransformer, CMT 2024, U-Sleep, transfer MASS→ST, meta-analisis antarpakar, tinjauan farmakoterapi, kebocoran ML, Demšar) ditambah Pollard dkk. 2026.

## A. Model *sleep staging* (pembanding dan latar)

Singkatan hasil: MF1 / κ / F1-N1; "uji ulang" = dijalankan oleh penulis lain.

| Kunci | Data dan protokol | Masukan | Arsitektur | Ketimpangan | Validasi | Hasil (lokasi) | Status | Klaim di makalah yang dilayani |
|---|---|---|---|---|---|---|---|---|
| supratak2017deepsleepnet | SC-20 (41.950 *epoch*, ±30 menit) | Fpz-Cz mentah (Pz-Oz terpisah) | CNN dua jalur (kernel Fs/2 dan 4·Fs) + Bi-LSTM + *shortcut* | *Oversampling* saat pra-latih | 20-*fold* per subjek | SC-20 76,9 / 0,76 / 46,6 (Tabel IV); SC-78 uji ulang 71,8 / 0,70 / 45,0 (Eldele Tabel V) | [B] | Asal rancangan cabang dua skala (Metode); pembanding SC-20/SC-78; *trimming* ±30 menit konvensi literatur |
| phan2019seqsleepnet | MASS 200 subjek; **tanpa** hasil Sleep-EDF sendiri | EEG+EOG+EMG, spektrogram | RNN hierarkis + *attention*, *sequence-to-sequence* | – | 20-*fold* per subjek (MASS) | MASS 83,3 MF1 (Tabel II); SC-78 uji ulang 3 *epoch* 76,3 / 0,76 / 46,0 dan SC-20 78,0 / 0,79 / 43,8 (Eldele Tabel VI) | [B] | Paradigma *many-to-many* (Metode); pembanding (uji ulang) |
| supratak2020tinysleepnet | SC-20 dan SC-78 (199.352 *epoch* uji; aturan *trimming* sedikit berbeda) | Fpz-Cz | CNN ringkas + LSTM satu arah | CE berbobot (N1 1,5; kode penulis) | 20-*fold* (SC-20), 10-*fold* (SC-78) | SC-20 80,5 / 0,80 / 51,4; SC-78 78,1 / 0,77 / 51,0 (gambar tabel README penulis) | [B\*] | Pembanding SC-78 setara protokol (10-*fold*) |
| eldele2021attention | SC-20 dan SC-78; Tabel I jumlah *epoch* = proyek (selisih 10 Wake) | Fpz-Cz | MRCNN + AFR + *multi-head attention* | CE berbobot (N1 tertinggi) | 20-*fold* per subjek | SC-20 78,1 / 0,79 / 42,6; SC-78 75,1 / 0,74 / 42,0 (Tabel V; Tabel II–III: F1-N1 42,8 / 42,1); 3 *epoch*: 80,9 / 0,80 / 47,9 dan 78,1 / 0,77 / 47,4 (Tabel VI) | [B] | Kesetaraan data (Tabel I); pembanding utama; catatan: hiperparameter dipilih dari kinerja lintas *fold* uji |
| jia2021salientsleepnet | SC-20 dan SC-78 | Fpz-Cz + EOG | U²-Net dua aliran + *multimodal attention*; 0,9 juta parameter | – | 20-*fold* | Laporan sendiri: SC-20 83,0 / – / 56,2; SC-78 79,5 / – / 54,2 (Tabel 1). Uji ulang MMASleepNet: 80,58 / 0,810 / 49,86 dan 76,51 / 0,759 / 50,52 | [B] | Pembanding SC-78 tertinggi yang terverifikasi; contoh selisih laporan sendiri vs uji ulang (79,5 vs 76,51) |
| zheng2022mmasleepnet | SC-20 dan SC-78; Tabel 1 porsi kelas = proyek | Fpz-Cz + Pz-Oz + EOG + EMG (sama dengan proyek) | CNN multi-cabang dua aliran + fusi *attention*; 1,5 juta parameter | CE berbobot {1,0; 1,80; 1,0; 1,25; 1,20} | *k* = 20 (SC-20), 10 (SC-78) | SC-20 82,65 / 0,826 / 54,75; SC-78 77,60 / 0,761 / 49,05 (Tabel 3) | [B] | Pembanding multimodal paling setara (masukan dan *fold* sama); multimodal penuh jarang |
| li2022deep | SC-20 (LOSO), SC-78 (20 kelompok per subjek), SHHS; EDF-8 per *epoch* | Fpz-Cz, spektrogram 76×60×3 | 2D-CNN residual + Bi-LSTM + *auxiliary classifier*; 0,6 juta | Tidak ada | Lihat data; **titik henti dipilih memakai data uji** (Bag. 2.5) | SC-20 81,57 / 0,82 / 52,41 (Tabel 8); SC-78 77,26 / 0,77 / 50,03 (Tabel 9); SHHS 78,54 / 0,79 / 47,26; EDF-8 per *epoch* 87,78 / 0,91 / 70,16 | [B] | Pembanding SC-78 dengan catatan; F1-N1 turun saat data membesar; angka per *epoch* jauh lebih tinggi |
| phan2022xsleepnet | SC-78, ±30 menit | Fpz-Cz + EOG (raw + TF) | *Multi-view* CNN-RNN; 5,8 juta parameter | – | 10-*fold* per subjek | EEG+EOG 78,7 / 0,778; EEG saja 77,9 / 0,778 (Tabel 2); F1-N1 tidak terbaca | [B] | Pembanding paling setara protokol; tambahan EOG hanya +0,8 MF1 |
| phan2022sleeptransformer | SC-78, ±30 menit | Fpz-Cz | Transformer dua tingkat | CE tanpa bobot | 10-*fold* | 74,3 / 0,743 / 40,4; dengan pralatih SHHS 78,8 / 0,789 / 48,5 (Tabel I) | [B] | Transformer tidak otomatis unggul pada SC-78; pralatih data besar berpengaruh |
| pradeepkumar2024toward | SC-78, ±30 menit (196.350 *epoch*) | Fpz-Cz + EOG | *Cross-modal Transformer* (CMT), urutan 15 *epoch* | CE berbobot | 5-*fold* per subjek | 79,4 / 0,785 / 54,3; *epoch* tunggal 74,7 / 0,736 / 45,3 (Tabel I, III) | [B] | Pembanding 2024; bukti independen bahwa konteks waktu membantu pada SC-78 (+4,7 MF1) |
| duan2021novel | Sleep-EDF; LOSO 15 subjek, dievaluasi pada 10 subjek uji | Fpz-Cz + Pz-Oz + EOG | HHT + 3D-CNN + LSTM + DBN | *Focal loss* (subjaringan) | LOSO (lihat data) | ACC 87,5, κ 0,83 (Tabel 4); *recall* N1 28,9%; fusi +4,03 poin vs EEG saja | [B] | *Focal loss* sudah dipakai dan N1 tetap sulit; fusi EEG+EOG membantu |
| efe2023cosleepnet | 4 basis data tak disebut | EEG + EOG | CNN-LSTM + DCT | *Focal loss* | *k-fold* per subjek | Abstrak saja; angka tidak dipakai | [A] | Contoh *focal loss* dalam *sleep staging* (kualitatif) |
| zhao2022deep | Sleep-EDF; 9 subjek latih, 5 rekaman uji; tanpa validasi silang | Fpz-Cz + EOG, *wavelet* | 4 lapis 1D-CNN + 3 lapis LSTM satu arah; 2,45 juta | Tidak ada | Pembagian tunggal | ACC rerata 89,91 (terbaik 94,15) (Tabel 4); κ 0,94 non-standar (κ Cohen ≈ 0,86) | [B] | Contoh angka tinggi dari protokol longgar (Tinjauan Pustaka, Diskusi) |
| satapathy2024machine | Sleep-EDF lama 8 subjek (4 SC + 4 ST) | EEG + EOG + EMG, 63 fitur | ReliefF → AdaBoost (*base* RF) | – | "Per subjek" 10-*fold* (ambigu) dan per *epoch* | Per subjek ACC 91,08, κ 0,87; per *epoch* 94,18 (Tabel 23, 32) | [B] | Pendekatan fitur buatan tangan multimodal (latar *baseline*); pengakuan penulis bahwa uji *subject-dependent* optimistis |
| pathak2021stqs | SHHS dan data internal | EEG + EOG + EMG | CNN spasial-temporal + Bi-LSTM | – | – | Abstrak saja | [A] | Multimodal penuh dengan CNN + Bi-LSTM sudah ada di luar Sleep-EDF (kualitatif) |
| perslev2021usleep | 16 kohort (termasuk SEDF-SC dan SEDF-ST dalam pelatihan) | EEG + EOG sembarang kanal | U-Net konvolusional penuh | – | Kohort *hold-out* | F1 rerata 0,73–0,82 pada 8 kohort *hold-out* (Tabel 2) | [B] | Generalisasi lintas kohort; kontras: U-Sleep melatih dengan ST, proyek *zero-shot* |
| phan2021towards | MASS → Sleep-EDF-ST (malam plasebo) | EEG + EOG + EMG | SeqSleepNet+ | – | Transfer | Transfer langsung MF1 73,0; dari nol 74,5; *finetuning* 76,2 (Tabel IV) | [B] | Ketidakcocokan data menurunkan kinerja; konteks uji eksternal ST |

### Tabel pembanding SC-78 per subjek (bahan Tabel literatur di makalah)

Hanya angka [B]/[B\*]. Selisih di bawah sekitar 2 poin MF1 tidak dapat ditafsirkan karena jumlah *fold*, masukan, aturan *trimming*, dan sumber angka (laporan sendiri vs uji ulang) berbeda.

| Model | Masukan | *Fold* | MF1 | κ | F1-N1 | Sumber |
|---|---|---|---|---|---|---|
| DeepSleepNet (uji ulang) | Fpz-Cz | 20 | 71,8 | 0,70 | 45,0 | Eldele dkk. 2021, Tabel V |
| SleepTransformer | Fpz-Cz | 10 | 74,3 | 0,743 | 40,4 | Phan dkk. 2022b, Tabel I |
| AttnSleep | Fpz-Cz | 20 | 75,1 | 0,74 | 42,0 | Eldele dkk. 2021, Tabel V |
| SeqSleepNet (uji ulang) | Fpz-Cz, 3 *epoch* | 20 | 76,3 | 0,76 | 46,0 | Eldele dkk. 2021, Tabel VI |
| *Baseline* GBDT proyek | EEG ×2 + EOG + EMG, ±2 *epoch* | 10 | 76,5 | 0,739 | 51,0 | B-05, B-06 |
| EEGSNet | Fpz-Cz, spektrogram | 20 kelompok | 77,26 | 0,77 | 50,03 | Li dkk. 2022, Tabel 9 (titik henti memakai data uji) |
| MMASleepNet | EEG ×2 + EOG + EMG | 10 | 77,60 | 0,761 | 49,05 | Zheng dkk. 2022, Tabel 3 |
| **CNN + Bi-LSTM proyek** | **EEG ×2 + EOG + EMG, 20 *epoch*** | **10** | **78,0 ± 0,6** | **0,774** | **52,7** | E-02, E-03 |
| AttnSleep, 3 *epoch* | Fpz-Cz | 20 | 78,1 | 0,77 | 47,4 | Eldele dkk. 2021, Tabel VI |
| TinySleepNet | Fpz-Cz | 10 | 78,1 | 0,77 | 51,0 | Supratak & Guo 2020 (repositori penulis) |
| XSleepNet2 | Fpz-Cz + EOG | 10 | 78,7 | 0,778 | – | Phan dkk. 2022a, Tabel 2 |
| CMT (*cross-modal Transformer*) | Fpz-Cz + EOG | 5 | 79,4 | 0,785 | 54,3 | Pradeepkumar dkk. 2024, Tabel I |
| SalientSleepNet | Fpz-Cz + EOG | 20 | 79,5 | – | 54,2 | Jia dkk. 2021, Tabel 1 |

**Implikasi untuk klaim (Lampiran B no. 9 runbook):** model proyek berada di tengah jajaran model terbitan pada protokol per subjek (rentang 71,8–79,5), setara dengan AttnSleep 3 *epoch*, TinySleepNet, dan XSleepNet2. Tiga model melaporkan 0,7–1,5 poin lebih tinggi dengan protokol berbeda. F1-N1 52,7 termasuk kelompok atas tetapi **bukan tertinggi** (CMT 54,3; SalientSleepNet 54,2). Kalimat runbook §3 "F1-N1 52,7 termasuk yang tertinggi" perlu dilemahkan menjadi "termasuk kelompok atas".

## B. Data, standar, kesepakatan antarpakar, farmakologi

| Kunci | Jenis | Isi yang dipakai (lokasi) | Status | Klaim di makalah yang dilayani |
|---|---|---|---|---|
| kemp2000analysis | Publikasi asli data | 22 subjek × 2 malam, temazepam satu malam; efek usia dan temazepam pada gelombang lambat (abstrak) | [A] | Sitasi wajib penyedia data; asal studi ST |
| kemp2013sleepedfx | Halaman dataset (DataCite 10.13026/C2X676) | 197 PSG; SC 25–101 tahun sehat tanpa obat, ~20 jam di rumah; ST 22 subjek "kesulitan ringan memulai tidur, selain itu sehat", ~9 jam di rumah sakit, temazepam vs plasebo, **dosis tidak disebut**; EEG/EOG 100 Hz, EMG *envelope* 1 Hz; R&K oleh teknisi; ODC-By 1.0 | [B] | Metode 3.1 (data); pernyataan ketersediaan data |
| pollard2026physionet | Sitasi platform PhysioNet | Diminta halaman dataset | [A] | Sitasi wajib platform |
| rechtschaffen1968manual | Buku standar | Aturan R&K | [S] | Pemetaan R&K → AASM |
| iber2007aasm | Buku standar | Aturan AASM 2007 | [S] | Lima kelas AASM |
| rosenberg2013aasm | Program reliabilitas AASM | Kesepakatan 82,6%; W 84,1%; N1 63,0%; N3 67,4%; N1→N2 21,7%, N1→W 10,9%, N3→N2 32,3%; > 2.500 penilai, 1.800 *epoch*, 3.296.905 keputusan (Abstrak, Hasil). REM hanya kualitatif (Tabel 3 berupa gambar) | [B] | Pendahuluan (plafon antarpakar); Diskusi (pola kesalahan model meniru pakar) |
| lee2022interrater | Meta-analisis 11 studi | κ antarpakar 0,76 (IK 95% 0,71–0,81); N1 0,24; W 0,70; N2 0,57; N3 0,57; REM 0,69 (Tabel 1–2) | [B] | κ proyek 0,774 sebanding dengan κ antarpakar; N1 ambigu |
| ohayon2004meta | Meta-analisis 65 studi | Pada dewasa %SWS turun dan %tahap 1 naik dengan usia (abstrak) | [A] | Pengaruh usia (EDA, analisis kelompok usia) |
| mourtazaev1995age | Studi kuantitatif EEG frekuensi rendah, 74 subjek 26–101 tahun, dua malam | Amplitudo 0,2–2,0 Hz dan kontinuitas gelombang lambat turun dengan usia; amplitudo perempuan ~40% lebih besar (Abstrak) | [A] | Diskusi 4.2: dugaan penyebab N3 → N2 dan penurunan kinerja dengan usia (tanpa angka dari sumber; dipulihkan pada Revisi R1) |
| plante2015effects | Studi temazepam hdEEG (256 kanal; analisis global 173 kanal) | 18 dewasa sehat 18–29 tahun, 15 mg oral, *open-label*, urutan plasebo→temazepam; daya 10,33–13,83 Hz naik; arsitektur (Tabel 1): N1 12,6 → 8,3%, N2 61,2 → 64,3%, N3 10,2 → 11,8%, REM 16,0 → 15,6%, semua tidak bermakna; durasi *spindle* 0,89 → 0,98 s | [B] | Diskusi: REM tidak berubah menurut literatur; *spindle* meningkat |
| plante2016effects | Dataset sama | SWA 1–4,5 Hz 21,2 → 17,2 µV²/Hz, *p* = 0,002 (Tabel 1); penurunan paling jelas di akhir periode tidur | [B] | Diskusi: delta N2 turun di ST temazepam |
| palagini2022pharmacotherapeutic | Tinjauan farmakoterapi | Temazepam: N2 dan aktivitas *spindle* naik, SWS dan REM turun (subbagian temazepam) | [B] | Hipotesis mekanisme REM → N2 (ditulis sebagai dugaan) |

## C. Validasi, statistik, tinjauan, dan metode

| Kunci | Isi yang dipakai (lokasi) | Status | Klaim di makalah yang dilayani |
|---|---|---|---|
| saeb2017need | CV per rekaman: galat 2%; per subjek 27% (2 subjek) → 7–9% (Gambar 2); 28 dari 62 studi memakai CV per rekaman. Konteks: data aktivitas sensor ponsel | [B] | Kebocoran umum; alasan validasi per subjek |
| kapoor2023leakage | Taksonomi 8 jenis kebocoran; L3.2 nonindependensi latih-uji; 294 makalah di 17 bidang (Gambar 1) | [B] | Pembagian acak per *epoch* = kebocoran L3.2 (Diskusi) |
| loh2020automated | 36 studi; hanya 25% memakai campuran sinyal; mayoritas satu basis data (Bagian 6.3) | [B] | Multimodal masih jarang (Pendahuluan, Tinjauan) |
| phan2022automatic | Adopsi klinis belum luas; kerangka *epoch encoder* + *sequence encoder*; *data mismatch* sebagai salah satu tantangan (Bagian 3, 4.7) | [B] | Pendahuluan; Diskusi generalisasi |
| demsar2006statistical | Uji Wilcoxon untuk dua *classifier* (abstrak) | [A] | Pemilihan uji Wilcoxon (Metode 3.6) |
| wilcoxon1945individual, holm1979simple, efron1979bootstrap | Uji peringkat bertanda; koreksi Holm; *bootstrap* | [S] | Metode 3.6 |
| cohen1960coefficient, landis1977measurement | Definisi κ; skala tafsiran | [S] | Metode 3.6; Hasil |
| hochreiter1997long, schuster1997bidirectional | LSTM; Bi-RNN | [S] | Metode 3.4 |
| lin2017focal | *Focal loss* | [S] | Metode 3.5, 3.7 |
| loshchilov2019decoupled | AdamW | [S] | Metode 3.5 |
| welch1967use, hjorth1970eeg, pedregosa2011scikit | Spektrum Welch; parameter Hjorth; scikit-learn (`HistGradientBoostingClassifier`) | [S] | Metode 3.3 (*baseline*) |

## D. Rujukan terverifikasi yang dikeluarkan (usulan, ditinjau pada ⏸2)

| Kunci | Alasan |
|---|---|
| zhu2025research | Identitas pasti (*IEEE Access* 13:75351–75362), tetapi klaim kelompok (13 subjek, 92,07, F1-N1 0,45, tanpa validasi silang) tidak terverifikasi; abstrak saja |
| goldberger2000physiobank | Halaman dataset kini meminta Pollard dkk. 2026 sebagai sitasi platform |
| liu2022multiscale | Tidak melayani klaim tersendiri; κ dilaporkan tidak konsisten; MF1 tidak ada |
| fu2021deep | MF1 82,14 tidak dapat direkonstruksi dari tabelnya sendiri (≈ 75,6); hiperparameter disetel pada *fold* uji |
| zhang2024multimodal | Abstrak saja; angka tidak boleh dipakai |
| zhu2020convolution | Selisih 84,5 vs 77,8 mencampur pembagian, subset, dan populasi; tidak dapat dipakai sebagai bukti kebocoran |
| liu2024automatic | Rentang "F1-N1 40–56%" tidak ada di sumber; peran tinjauan dilayani Loh dkk. dan Phan & Mikkelsen |
| vansweden1990alternative | Montase cukup dirujuk ke halaman dataset; abstrak saja |
| friedman2001greedy | Implementasi *baseline* cukup dirujuk ke scikit-learn |
| ohayon2004meta | Tidak dikutip di draf (Tahap 4); klaim usia didukung data proyek sendiri |

Kandidat baru yang ditolak penelaah (L-SeqSleepNet, SleePyCo, MultiChannelSleepNet, MultiScaleSleepNet, NeuroLingua, MC2SleepNet, Olesen dkk. 2021, Danker-Hopfe dkk. 2009, de Mendonça dkk. 2023, Jupe dkk. 2024, Bastien dkk. 2003, McKillop dkk. 2021, Benavoli dkk. 2017) beserta alasannya tercatat di `_hasil_D_baru.md` bagian 2.

## E. Galat dokumen kelompok (jangan diulang di makalah atau slide)

Sumber: P3 = proposal (3); X3 = tabel *research gap* (3); UTS = peta literatur UTS; CAT = CATATAN_PRESENTASI_MENYELURUH; OVL = draf Overleaf teman; ANL = `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md`.

1. **X3, CoSleepNet:** DOI 10.1109/TNSRE.2021.3076234 adalah DOI AttnSleep; yang benar 10.1016/j.bspc.2022.104299.
2. **X3/P3, Zhao dkk. 2022:** 94,15% adalah kelompok uji terbaik (rerata 89,91); "mengacak seluruh *epoch*" tidak didukung teks; κ 0,94 memakai rumus non-standar.
3. **P3:** REM "gelombang beta" keliru; "N1 < 5%, N2 > 50%" hanya untuk rekaman utuh; EMG di-*upsample* atau `log(clip)` tidak dilakukan; ST "pasien insomnia" dan "temazepam 20 mg" tidak bersumber; *focal loss* dinyatakan menyelesaikan N1; pita *spindle* tidak konsisten; "483.428 *epoch*" bertentangan dengan 461.870.
4. **P3:** SalientSleepNet "parameter sangat bengkak" keliru (0,9 juta, terkecil di tabelnya). Duan dkk. "akurasi > 90%" keliru (tertinggi 87,5). Satapathy dkk. "ReliefF + RF" keliru (AdaBoost dengan *base* RF), dan 91,08 berasal dari Sleep-EDF lama 8 subjek. Li dkk. "dievaluasi per *epoch*" hanya untuk EDF-8.
5. **CAT 3.2–3.3:** SeqSleepNet "3 *epoch*" adalah pengaturan uji ulang AttnSleep (asli: MASS, tanpa hasil Sleep-EDF). Zhu dkk. 2020 "SC-8" keliru (4 sehat + 4 gangguan tidur). κ MMASleepNet SC-20 tertulis "–", seharusnya 0,826. MF1 Fu dkk. tidak konsisten secara internal. TinySleepNet dan SalientSleepNet (laporan sendiri) tidak ada di tabel SC-78. TSEDSleepNet bukan "Transformer murni". (Plante dkk. 2015: 256 kanal direkam, nilai global dari 173 kanal kulit kepala; CAT "173 kanal" tidak salah, tetapi lebih tepat disebut lengkap.)
6. **CAT 14.4 / OVL, Zhu dkk. 2025:** "konferensi IEEE dok. 10960449" keliru (artikel *IEEE Access* yang sama); halaman akhir 75362, bukan 75358.
7. **UTS vs CAT, AttnSleep F1-N1:** keduanya tercetak di makalah asli (Tabel V: 42,6 / 42,0; Tabel II–III: 42,8 / 42,1). Pakai Tabel V di tabel pembanding dengan catatan kaki.
8. **X3/P3/CAT, Liu dkk. 2024:** "F1-N1 mayoritas model 40–56%" tidak ada di sumber.
9. **UTS/CAT, Loh dkk. 2020:** "rentan *overfitting* karena satu basis data" tidak ada di sumber; yang ada: perbandingan sulit karena satu basis data (Bagian 6.3).
10. **CAT 2.11, Phan & Mikkelsen 2022:** *data mismatch* adalah "salah satu tantangan", bukan "tantangan utama".
11. **Judul van Sweden dkk. 1990:** "...versus C4-A1", bukan "...versus C4-A1/C3-A2".
12. **ANL:** XSleepNet SC-78 "ACC 83,9, F1-N1 49,9" tidak ada di Tabel 2; SleepTransformer bukan "kompetitif" pada SC-78 tanpa pralatih.
13. **UTS:** kalimat *research gap* "tidak ada studi multimodal + *focal loss* + per subjek" hanya benar untuk tujuh sumber UTS; kebaruan proyek dirumuskan sebagai isolasi komponen terkontrol, pengukuran kebocoran pada model yang sama, dan uji eksternal *zero-shot* dengan kontrol perangkat dan usia.
