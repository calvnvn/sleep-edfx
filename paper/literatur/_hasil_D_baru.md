# Hasil penelusuran rujukan baru (topik a–f)

Diperbarui: 3 Desember 2026. Setiap rujukan terpilih memiliki catatan baca di `catatan_baca/<kunci>.md` (format `_FORMAT.md`). Metadata dicocokkan dengan Crossref (`api.crossref.org/works/<DOI>`); JMLR tanpa DOI dicocokkan dengan halaman resmi JMLR.

## 1. Rujukan terpilih

| Kunci | Topik | Status | DOI cocok? | Angka/klaim kunci + lokasi | Klaim makalah yang dilayani | Alasan dipilih |
|---|---|---|---|---|---|---|
| `phan2022xsleepnet` | (a) | [B] (F1-N1 tidak terbaca) | Sebagian: Crossref hanya rekaman *early access* 2021 (hlm. 1-1); vol. 44(9):5903–5915, 2022 dari Europe PMC | SC-78 ±30 menit, 10-*fold*: XSleepNet2 EEG·EOG MF1 78,7, κ 0,778; EEG saja 77,9 / 0,778 (Tabel 2, arXiv v4). Metrik *pooled*. 5,8 juta parameter (Diskusi) | Baris pembanding tabel SC-78; EOG hanya +0,8 MF1 (manfaat modalitas kecil); *trimming* menggeser hasil | Protokol paling mirip proyek (10-*fold*, ±30 menit, EEG+EOG); model acuan "mutakhir" yang sering dikutip |
| `phan2022sleeptransformer` | (a) | [B] | Ya | SC-78, Fpz-Cz, 10-*fold*, ±30 menit, CE tanpa bobot: MF1 74,3, κ 0,743, F1-N1 40,4; dengan pralatih SHHS 78,8 / 0,789 / 48,5 (Tabel I) | Baris pembanding; Transformer tidak otomatis unggul pada SC-78 (penulis sendiri, Bag. VI-C-1); pralatih data besar berpengaruh besar | Protokol sama dengan proyek kecuali kanal; F1-N1 tersedia |
| `pradeepkumar2024toward` | (a) | [B] | Ya | SC-78, EEG Fpz-Cz + EOG, 5-*fold* per subjek: Seq CMT-15 MF1 79,4, κ 0,785, F1-N1 54,3; *epoch* tunggal 74,7 / 0,736 / 45,3 (Tabel I, III) | Pembanding multimodal terbaru (2024); bukti konteks waktu pada SC-78 (+4,7 MF1, +9,0 F1-N1 dari 1 ke 15 *epoch*) | Satu-satunya karya 2023–2026 yang terverifikasi dengan SC-78 per subjek, EEG+EOG, dan F1-N1 |
| `perslev2021usleep` | (b) | [B] | Ya | 8 dataset *hold-out*: F1 rerata 0,73–0,82; SEDF-SC 0,79 dan SEDF-ST 0,76 (keduanya internal, dilatih) (Tabel 1, 2) | Generalisasi multikohort; kontras: U-Sleep melatih dengan ST, proyek zero-shot | Rujukan baku generalisasi lintas kohort; memuat SEDF-ST |
| `phan2021towards` | (b) | [B] | Ya | MASS → Sleep-EDF-ST (plasebo saja, *in-bed*), SeqSleepNet+ EEG·EOG·EMG: transfer langsung MF1 73,0; *scratch* 74,5; *finetuning* 76,2 (Tabel IV); akurasi turun 84,5 → 80,5 di luar domain (Tabel I) | Ketidakcocokan data menurunkan kinerja; konteks untuk uji eksternal ST | Sumber empiris primer *data mismatch* yang memakai Sleep-EDF-ST |
| `lee2022interrater` | (c) | [B] | Ya | κ antarpakar 0,76 (IK 95% 0,71–0,81); N1 0,24; W 0,70; N2 0,57; N3 0,57; REM 0,69 (Tabel 1, 2; Gambar 3, 6) | Plafon realistis; κ proyek 0,774 dalam selang antarpakar; N1 ambigu bahkan bagi pakar | Meta-analisis 2022 (11 studi), melengkapi persen kesepakatan Rosenberg dengan κ |
| `palagini2022pharmacotherapeutic` | (d) | [B] | Ya | Temazepam: SWS dan REM turun, NREM tahap 2 naik; durasi/amplitudo/densitas *spindle* naik (Hasil > Hypnotic benzodiazepines > Temazepam) | Penjelasan mekanistik REM → N2 pada malam temazepam (sensitivitas REM 85% → 77%) sebagai hipotesis | Tinjauan 2022 akses terbuka, terbaca penuh, memuat subbagian temazepam |
| `kapoor2023leakage` | (e) | [B] | Ya | Taksonomi 8 jenis; L3.2 nonindependensi latih-uji; 294 makalah di 17 bidang (Gambar 1); keunggulan model kompleks hilang setelah koreksi (studi kasus) | Pembagian per *epoch* = kebocoran L3.2; gelembung +10,2 (CNN) vs +7,0 (*baseline*) | Kerangka umum kebocoran yang paling banyak dirujuk |
| `demsar2006statistical` | (f) | [A] | Tidak berlaku (JMLR tanpa DOI; cocok dengan halaman JMLR) | Wilcoxon untuk dua *classifier*; Friedman + *post-hoc* untuk banyak *classifier* (Abstrak) | Dasar uji Wilcoxon berpasangan per subjek | Rujukan baku; PDF tidak terbaca di lingkungan ini, sehingga [A] |

### Ringkasan pembanding SC-78 (topik a)

Hanya angka yang dibaca sendiri dari tabel asal. Proyek: EEG Fpz-Cz + Pz-Oz, EOG, *envelope* EMG; 10-*fold* per subjek; ±30 menit; MF1 78,0 ± 0,6; κ 0,774; F1-N1 52,7.

| Model | Masukan | *Fold* | MF1 | κ | F1-N1 | Tabel asal | Catatan kesetaraan |
|---|---|---|---|---|---|---|---|
| XSleepNet2 | EEG Fpz-Cz + EOG | 10 | 78,7 | 0,778 | – (Lampiran C tidak terbaca) | Tabel 2 (arXiv v4), ±30 menit | Metrik *pooled*; tanpa EMG |
| XSleepNet2 | EEG Fpz-Cz | 10 | 77,9 | 0,778 | – | Tabel 2 | idem |
| SleepTransformer | EEG Fpz-Cz | 10 | 74,3 | 0,743 | 40,4 | Tabel I | Paling setara kecuali kanal |
| SleepTransformer* | EEG Fpz-Cz | 10 | 78,8 | 0,789 | 48,5 | Tabel I | Pralatih SHHS: **tidak setara** |
| Seq CMT-15 | EEG Fpz-Cz + EOG | 5 | 79,4 | 0,785 | 54,3 | Tabel I, III | 5-*fold*; CE tertimbang; ±30 menit (196.350 *epoch*) |
| U-Sleep | EEG + EOG (sembarang) | 1 pembagian | 0,79 (F1 rerata) | – | 0,57 | Tabel 2 | Multikohort, 23 rekaman uji: **tidak setara** |

## 2. Kandidat yang ditolak atau tidak dipilih

| Kandidat | Topik | Alasan |
|---|---|---|
| L-SeqSleepNet (Phan dkk., *IEEE JBHI* 27(10):4748–4757, 2023, doi 10.1109/JBHI.2023.3303197; Crossref cocok) | (a) | Diperiksa [B] lewat ar5iv: Sleep-EDF yang dipakai hanya **SC-20** dengan *leave-one-subject-out* (Tabel III: MF1 79,3, κ 0,813, F1-N1 45,3, inisialisasi acak). Protokol tidak setara untuk tabel SC-78. Bisa dipakai bila makalah butuh klaim kualitatif "konteks seluruh siklus tidur membantu", tetapi CMT sudah memberi bukti konteks langsung pada SC-78. |
| SleePyCo (Lee dkk., *Expert Syst. Appl.* 240:122551, 2024; Crossref cocok) | (a) | Teks lengkap hanya tersedia sebagai PDF arXiv yang tidak terbaca di lingkungan ini; angka hanya terlihat sebagai kutipan ulang di Tabel I CMT (tidak boleh dipakai). Tidak dapat diverifikasi. |
| MultiChannelSleepNet (Dai dkk., *IEEE JBHI* 27(9):4204–4215, 2023; Crossref cocok) | (a) | Teks lengkap tidak dibaca; repositori penulis (GitHub, menurut hasil pencarian) menyatakan kode hanya mendukung validasi silang per sampel (*sample-wise*), artinya berisiko bocor. Protokol tidak setara. |
| MultiScaleSleepNet (*Sensors* 25(20):6328, 2025) | (a) | Satu pembagian 80/10/10, bukan *k-fold*; himpunan data tidak dinyatakan sebagai SC-78; κ tidak konsisten (Tabel 4: 0,80; Tabel 6 dan abstrak: 0,84). |
| NeuroLingua (arXiv 2511.09773, 2025), MC2SleepNet (arXiv 2502.17470, 2025) | (a) | *Preprint*; protokol tidak diverifikasi. |
| Olesen dkk., *Sleep* 44(1):zsaa161, 2021 (Crossref cocok) | (b) | Tidak dipilih: topik *mixed-cohort* sudah dilayani U-Sleep yang juga memuat SEDF-SC dan SEDF-ST. Teks lengkap tidak dibaca. |
| Danker-Hopfe dkk., 2009 | (c) | Tidak dipilih: lebih lama; meta-analisis Lee dkk. (2022) sudah merangkum studi antarpakar dan mengutip Danker-Hopfe di Diskusi. Tidak diverifikasi. |
| de Mendonça dkk., "Benzodiazepines and sleep architecture: A systematic review", *CNS Neurol. Disord. Drug Targets*, 2023 | (d) | Hanya cuplikan abstrak dari hasil pencarian yang terlihat (teks lengkap tidak diakses); arah temuan sama (tahap 2 naik, tahap 3–4 dan REM turun) tetapi tidak membahas *spindle*. Palagini & Bianchini lebih spesifik untuk temazepam dan terbaca penuh. |
| Jupe dkk., *Eur. Psychiatry* 67(S1):S775, 2024 (PMC11862261) | (d) | Abstrak konferensi (e-poster), bukan artikel penuh. |
| Bastien dkk., 2003 ("Sleep EEG power spectra, insomnia, and chronic use of benzodiazepines") | (d) | Identitas bibliografis tidak terkonfirmasi (hasil pencarian menautkan DOI *J. Psychiatr. Res.* yang berbeda); tidak diverifikasi. |
| McKillop dkk., *Biochem. Pharmacol.* 191:114515, 2021 | (d) | Studi diazepam pada tikus (LFP), tidak membahas REM/N2 manusia. |
| Benavoli dkk., *JMLR* 18(77), 2017 | (f) | Tidak dipilih: mengusulkan analisis Bayes sebagai pengganti uji hipotesis, sedangkan proyek memakai Wilcoxon + Holm; tidak menambah dukungan langsung. |

## 3. Catatan proses

- Semua sumber dibaca lewat WebFetch (ar5iv/arXiv HTML, PMC, penerbit akses terbuka, Europe PMC REST) dan Crossref tanpa parameter identitas.
- Satu kali WebFetch ke PDF arXiv XSleepNet mengembalikan berkas biner yang otomatis disimpan oleh alat ke folder cache sesi (`C:\Users\calvin\.claude\projects\D--sleep-edfx\...\tool-results\`). Berkas itu tidak dibaca; sesudahnya hanya versi HTML yang dipakai.
- Galat dokumen kelompok yang ditemukan: `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md` menulis XSleepNet SC-78 ACC 83,9 dan F1-N1 49,9 (tidak ada di Tabel 2; F1-N1 belum terverifikasi), dan menyebut SleepTransformer "kompetitif" pada SC-78 (penulis menyatakan inferior tanpa pralatih).
