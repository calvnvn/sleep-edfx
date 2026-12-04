# Hasil verifikasi kelompok A: model pembanding (*benchmark*)

Diperbarui: 3 Desember 2026. Catatan rinci per rujukan ada di `catatan_baca/<kunci>.md`. Semua DOI dicocokkan dengan `api.crossref.org/works/<DOI>`. Angka dicatat hanya bila tabel asalnya dibaca langsung. Penanda "uji ulang" berarti angka itu hasil penulis lain yang menjalankan ulang model tersebut.

## Ringkasan per rujukan

| Kunci | Status | DOI cocok Crossref? | Angka kunci + lokasi | Klaim kelompok yang keliru dan koreksinya |
|---|---|---|---|---|
| eldele2021attention | [B] (PDF penerbit) | Ya (vol. 29, hlm. 809–818) | Tabel I: SC-78 W 65.951, N1 21.522, N2 69.132, N3 13.039, REM 25.835, total 195.479; SC-20 W 8.285, total 42.308. Tabel V: SC-20 78,1 / 0,79 / F1-N1 42,6; SC-78 75,1 / 0,74 / 42,0. Tabel II–III: F1-N1 42,8 / 42,1. Tabel VI (3 *epoch*): SC-20 80,9 / 0,80 / 47,9; SC-78 78,1 / 0,77 / 47,4. 20-*fold* per subjek. | **F1-N1:** CAT (42,6 / 42,0) dan UTS (42,8 / 42,1) sama-sama tercetak di makalah, tetapi di tabel berbeda. Sumbernya tidak konsisten secara internal; matriks konfusi Tabel II–III konsisten dengan dirinya (hitung ulang 42,75 / 42,06). Pakai Tabel V di tabel pembanding dan beri catatan kaki. Angka lain cocok. Tambahan: hiperparameter dipilih dari kinerja lintas *fold* uji. |
| supratak2017deepsleepnet | [B] (arXiv v2, versi akhir penulis) | Ya (25(11), hlm. 1998–2008) | Tabel I: W 7.927, total 41.950. Tabel IV: Fpz-Cz ACC 82,0, MF1 76,9, κ 0,76, F1-N1 46,6; Pz-Oz MF1 73,1 (ACC 79,8). 20-*fold*; *oversampling* saat pra-latih; kernel Fs/2 dan Fs × 4. | Tidak ada; semua klaim cocok. |
| phan2019seqsleepnet | [B] (arXiv v3, versi akhir penulis) | Ya (27(3), hlm. 400–410) | Tabel II: **MASS** 200 subjek, 20-*fold* per subjek, EEG + EOG + EMG (spektrogram), *L* = 10/20/30: ACC 87,1, κ 0,815, MF1 83,3. **Tidak ada hasil Sleep-EDF.** | CAT 3.2 "Spektrogram; 3 *epoch*" menggambarkan uji ulang AttnSleep, bukan model asli. Kolom validasi "–" seharusnya 20-*fold* (MASS). Angka Sleep-EDF harus diberi label "diuji ulang oleh Eldele dkk." |
| supratak2020tinysleepnet | Campuran: [B] untuk hasil (gambar tabel README penulis) dan bobot kelas (kode penulis); [A] untuk teks makalah (tidak ada versi terbuka) | Ya (EMBC 2020, hlm. 641–644) | README `img/compare_performance.png`: SC-20 20-*fold* ACC 85,4, MF1 80,5, κ 0,80, F1-N1 51,4; SC-78 10-*fold* ACC 83,1, MF1 78,1, κ 0,77, F1-N1 51,0. Kode: CE berbobot, N1 = 1,5. | F1-N1 SC-78 ≈ 51,0: **cocok**. "≈ 1,3 juta parameter" hanya ada di Tabel 1 SalientSleepNet, jadi tetap sekunder. CAT "ketimpangan –" → kode memakai CE berbobot (N1 1,5). CAT 3.3 tidak memuat TinySleepNet di tabel SC-78. |
| zheng2022mmasleepnet | [B] (PDF penerbit) | Ya (16, art. 973761); Crossref menyimpan nama terbalik (*family* "Yubo"), BibTeX dibetulkan manual | Tabel 3: SC-78 MF1 77,60, κ 0,7612, F1-N1 49,05; SC-20 82,65 / 0,8263 / 54,75. SalientSleepNet (uji ulang): SC-20 80,58 / 0,8102 / 49,86; SC-78 76,51 / 0,7592 / 50,52. Tabel 1: SC-78 33,74 / 11,01 / 35,37 / 6,67 / 13,22%, total 195.479; *k* = 20 (SC-20), 10 (SC-78). Masukan Fpz-Cz + Pz-Oz + EOG + EMG; CE berbobot {1,0; 1,80; 1,0; 1,25; 1,20}; 1,5 juta parameter. | Semua angka klaim cocok. CAT 3.3 tabel SC-20 menulis κ MMASleepNet "–"; seharusnya 0,826 (dicetak 82,63). "EEG" di CAT lebih tepat ditulis dua kanal EEG (sama dengan proyek). |
| jia2021salientsleepnet | [B] (PDF prosiding IJCAI) | Ya (hlm. 2614–2620) | Tabel 1 (hlm. 2619), laporan sendiri, 20-*fold*: SC-20 MF1 83,0, ACC 87,5, F1-N1 56,2; SC-78 MF1 79,5, ACC 84,1, F1-N1 54,2; κ tidak dilaporkan. Masukan Fpz-Cz + EOG (tanpa EMG); 0,9 juta parameter. | P3 Gap 3 "parameter sangat bengkak" **keliru**: 0,9 juta, terkecil di Tabel 1. CAT hanya memakai angka uji ulang MMASleepNet. Hasil laporan sendiri (lebih tinggi) tidak disebut. Kolom validasi "–" seharusnya 20-*fold*. |
| fu2021deep | [B] (PDF penerbit) | Ya (12, art. 628502) | Tabel 3: Fpz-Cz ACC 83,78, κ 0,766, MF1 82,14; Pz-Oz 80,79 / 0,731 / 79,27. 5-*fold* per subjek; 41.663 *epoch*. | Angka klaim cocok dengan Tabel 3, **tetapi** MF1 82,14 tidak dapat direkonstruksi dari Tabel 5 (hitung ulang ≈ 75,6; F1-N1 ≈ 32,8), dan hiperparameter disetel pada *fold* uji pertama. Jangan tempatkan sebagai pembanding SC-20 tanpa catatan (CAT 3.3). |
| zhu2020convolution | [B] (PDF penerbit) | Ya (17(11), art. 4152) | Tabel 3: sleep-edf 8 rekaman, per *epoch* 70/30, ACC 93,7, MF1 84,5. Tabel 4: sleep-edfx 20 subjek, LOSO, ACC 82,8, MF1 77,8, F1-N1 47,1. Bobot N1 = 4,0 (hlm. 6–7). κ tidak dilaporkan. | Angka klaim cocok. CAT "SC-8" **keliru**: 8 rekaman Sleep-EDF lama terdiri atas 4 subjek sehat dan 4 subjek gangguan tidur menurut penulis. Selisih 84,5 vs 77,8 mencampur skema pembagian, subset, dan populasi, jadi tidak boleh diatribusikan seluruhnya pada kebocoran. |

## Tabel perbandingan SC-78 per subjek

Semua angka di bawah sudah diverifikasi dari tabel asalnya. Semua model memakai validasi per subjek dan *trimming* Wake ±30 menit pada 78 subjek SC (TinySleepNet melaporkan 199.352 *epoch* uji, bukan 195.479, sehingga aturan *trimming*-nya sedikit berbeda). Jumlah *fold*, masukan, dan sumber angka (laporan sendiri vs uji ulang) berbeda antarbaris. Karena itu selisih di bawah sekitar 2 poin MF1 tidak dapat ditafsirkan sebagai keunggulan.

| Model | Masukan | *Fold* | MF1 | κ | F1-N1 | Sumber |
|---|---|---|---|---|---|---|
| DeepSleepNet (uji ulang) | Fpz-Cz, 1 *epoch* | 20 | 71,8 | 0,70 | 45,0 | Eldele dkk. 2021, Tabel V |
| AttnSleep (uji ulang) | EEG kanal tunggal (kanal tidak dinyatakan) | 10 | 73,80 | 0,738 | 36,98 | Zheng dkk. 2022, Tabel 3 |
| AttnSleep | Fpz-Cz, 1 *epoch* | 20 | 75,1 | 0,74 | 42,0 (Tabel III: 42,1) | Eldele dkk. 2021, Tabel V |
| SeqSleepNet (uji ulang) | Fpz-Cz, spektrogram, 3 *epoch* | 20 | 76,3 | 0,76 | 46,0 | Eldele dkk. 2021, Tabel VI |
| SalientSleepNet (uji ulang) | EEG + EOG (rincian kanal tidak dinyatakan) | 10 | 76,51 | 0,759 | 50,52 | Zheng dkk. 2022, Tabel 3 |
| MMASleepNet | Fpz-Cz + Pz-Oz + EOG + EMG | 10 | 77,60 | 0,761 | 49,05 | Zheng dkk. 2022, Tabel 3 |
| AttnSleep | Fpz-Cz, 3 *epoch* | 20 | 78,1 | 0,77 | 47,4 | Eldele dkk. 2021, Tabel VI |
| TinySleepNet | Fpz-Cz, urutan *epoch* | 10 | 78,1 | 0,77 | 51,0 | Supratak & Guo 2020; gambar tabel README penulis |
| SalientSleepNet | Fpz-Cz + EOG, 20 *epoch* | 20 | 79,5 | – | 54,2 | Jia dkk. 2021, Tabel 1 |

Implikasi untuk makalah:

1. **Tambahkan dua baris yang hilang di CAT 3.3.** TinySleepNet setara model proyek (78,1 vs 78,0). SalientSleepNet laporan sendiri lebih tinggi daripada model proyek pada MF1 (79,5 vs 78,0) dan F1-N1 (54,2 vs 52,7). Klaim "di jajaran yang sama" tetap tepat; klaim "sedikit di atas MMASleepNet" hanya benar terhadap sebagian pembanding.
2. **Jadikan selisih laporan sendiri vs uji ulang sebagai argumen.** AttnSleep 75,1 (laporan sendiri) vs 73,80 (uji ulang MMASleepNet), dan SalientSleepNet 79,5 vs 76,51. Ini mendukung sikap bahwa selisih kecil antarstudi tidak dapat ditafsirkan.
3. **Sebutkan tabel asal untuk F1-N1 AttnSleep** (Tabel V: 42,6 / 42,0; Tabel II–III: 42,8 / 42,1).
4. **Tabel SC-20.** Hapus Fu dkk. (82,14) atau beri catatan inkonsistensi. Isi κ MMASleepNet 0,826. Tambahkan SalientSleepNet laporan sendiri (83,0; F1-N1 56,2) dan TinySleepNet (80,5 / 0,80 / 51,4) bila tabel SC-20 dipertahankan.
