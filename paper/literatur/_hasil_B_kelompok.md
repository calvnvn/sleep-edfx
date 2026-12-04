# Hasil verifikasi B: rujukan tabel *research gap* kelompok

Diperbarui: 3 Desember 2026. Sembilan rujukan dari tabel *research gap* kelompok (X3), proposal (P3), dan CATATAN 14.4 (CAT) diperiksa terhadap sumber aslinya. Metadata dicocokkan dengan Crossref (`api.crossref.org/works/<DOI>`). Rincian setiap rujukan ada di `catatan_baca/<kunci>.md`.

## Ringkasan

| Kunci | Status | DOI cocok Crossref? | Angka kunci + lokasi | Klaim kelompok yang keliru dan koreksinya |
|---|---|---|---|---|
| li2022deep | [B] (PMC9141573) | Ya; *IJERPH* 19(10), art. 6322 | SC-20 (LOSO): ACC 86,82 / MF1 81,57 / κ 0,82 / F1-N1 52,41 (Tabel 8). SC-78 (20 kelompok per subjek): 83,02 / 77,26 / 0,77 / 50,03 (Tabel 9). SHHS: 85,12 / 78,54 / 0,79 / 47,26 (Tabel 10). EDF-8 per *epoch*: 94,17 / 87,78 / 0,91 / 70,16 (Tabel 7). 0,6 M parameter (Tabel 8) | P3: "Li et al. mengevaluasi pada level *epoch*" hanya benar untuk EDF-8; SC-20 memakai LOSO dan SC-78/SHHS memakai 20 kelompok per subjek. Belum dicatat: hasil terbaik dipilih dengan menguji himpunan uji setiap 3 sesi (Bagian 2.5), sehingga angka berpotensi optimistis. |
| efe2023cosleepnet | [A] (abstrak; teks lengkap berbayar) | Ya; *BSPC* 80, art. 104299, Feb. 2023 | ACC 87,11 / κ 0,818 / MF1 79,83 untuk EEG-EOG (abstrak); basis data penghasil angka tidak disebut | X3: DOI salah (DOI AttnSleep); yang benar 10.1016/j.bspc.2022.104299. Klaim lain sesuai abstrak. |
| satapathy2024machine | [B] (PMC11071240) | Ya; *BMC MIDM* 24(1), art. 119 | Sleep-EDF lama 8 subjek, *subject-wise*: ACC 91,08, κ 0,87 (Tabel 32); F1 per kelas rerata 86,34, F1-N1 76,59 (Tabel 29). *Epoch-wise*: ACC 94,18, κ 0,90 (Tabel 23); F1-N1 46,12 (Tabel 20) | X3: "S-EDF" bukan SC-20/SC-78, melainkan Sleep-EDF lama 8 subjek (4 SC + 4 ST); skema "per subjek" dideskripsikan sebagai 10-*fold* (ambigu, mustahil per subjek dengan 8 subjek). P3: klasifikatornya AdaBoost dengan *Random Forest* sebagai *base classifier*, bukan "ReliefF + RF". Banyak inkonsistensi internal (kanal di Tabel 3, jumlah subjek S-EDF-78, judul Tabel 31). |
| zhang2024multimodal | [A] (abstrak; teks CC BY diblokir untuk akses otomatis) | Ya; *IEEE TNSRE* 32, hlm. 2096–2105 | Sleep-EDF-39: ACC 88,9 / MF1 84,8; Sleep-EDF-153: ACC 85,2 / MF1 79,7 (abstrak). κ, F1-N1, protokol tidak diketahui | Angka X3 cocok. CAT: TSEDSleepNet bukan "Transformer murni", melainkan *encoder-decoder* dua aliran dengan fusi *self-attention* dan modul Transformer. |
| zhu2025research | [A] (identitas pasti; abstrak saja) | Ya; *IEEE Access* 13, hlm. **75351–75362** | Akurasi 87% (LSTM) dan 92% (LSTM + CNN), dibulatkan (abstrak) | CAT: "konferensi IEEE, dokumen 10960449" keliru; dokumen 10960449 adalah artikel *IEEE Access* yang sama. Draf Overleaf: halaman akhir 75358 keliru, yang benar 75362. Klaim 13 subjek, Fpz-Cz, CNN 4 lapis + Bi-LSTM 2 lapis, 92,07, F1-N1 0,45, tanpa validasi silang: **belum terverifikasi** (abstrak menyebut "LSTM+CNN", bukan Bi-LSTM). P3 mengaitkan contoh ini dengan akurasi ≈ 85%; abstrak 92%. |
| pathak2021stqs | [A] (abstrak; teks CC BY diblokir untuk akses otomatis) | Ya; *Artif. Intell. Med.* 114, art. 102038 | SHHS: ACC 85, MF1 79; *in-house*: ACC 77, MF1 73 (abstrak, dibulatkan) | Tidak ada yang keliru; angka X3 sesuai abstrak, tetapi berstatus [A] sehingga tidak boleh dipakai sebagai pembanding. |
| duan2021novel | [B] (PMC8531206) | Ya; *Front. Hum. Neurosci.* 15, art. 727139 | Fpz-Cz + Pz-Oz + EOG: ACC 87,5 / κ 0,83 / F1 0,86 (Tabel 4; Kesimpulan 86,3). Fpz-Cz + EOG: 85,9 / 0,81 / 0,86 (Tabel 3, 6). *Recall* N1 28,9% (teks, Gambar 5). Fusi +4,03 poin vs EEG saja (teks, Gambar 4) | P3: "akurasi > 90%" keliru untuk Duan dkk. (tertinggi 87,5). CAT "SC-20, per subjek (kurang jelas)": protokol sebenarnya LOSO pada 15 subjek dengan evaluasi pada 10 subjek uji acak; teks juga menyebut 20 subjek (tidak konsisten). 87,5 berasal dari dua kanal EEG + EOG. |
| zhao2022deep | [B] (PMC9028677) | Ya; *Technol. Health Care* 30(2), hlm. 323–336 | Fpz-Cz + EOG: per uji 87,39 / 89,31 / 89,45 / 94,15 / 89,58; rerata 89,91 (Tabel 4). κ 0,94 dengan rumus non-standar; κ Cohen dari Tabel 5 sekitar 0,86 (dihitung ulang). 2.450.418 parameter (Tabel 2) | X3: 94,15% adalah kelompok uji terbaik, bukan akurasi keseluruhan (rerata 89,91). P3: "mengacak seluruh *epoch* sebelum dibagi" tidak didukung teks; yang pasti hanya tidak ada validasi silang dan independensi subjek uji tidak dinyatakan. Jangan kutip κ 0,94 sebagai κ Cohen. |
| liu2022multiscale | [B] (PMC9202858) | Ya; *PLOS ONE* 17(6), e0269500 | ACC 84,24; *recall* S1 67,2 (Tabel 2). κ 0,78 (abstrak) / 0,79 ± 0,03 (Tabel 6) / 0,7855 (Bagian 5). MF1 tidak dilaporkan | Klaim UTS/CAT cocok. Tambahan: peningkatan terhadap ResNet ditulis 0,24% di abstrak tetapi 22,04 poin di teks (Tabel 2 mendukung 22,04). |

Catatan akses: halaman PMC untuk Satapathy dkk., Duan dkk., dan Liu dkk. menolak akses otomatis, sehingga teks lengkapnya dibaca melalui layanan teks lengkap Europe PMC (salinan PMC yang sama). IEEE Xplore, ScienceDirect, CORE, dan repositori universitas menolak akses otomatis; tidak ada pemblokiran yang diakali.

## Rekomendasi pemakaian di makalah

**Layak dipakai, dengan angka dan catatan protokol:**

1. **li2022deep**: pembanding SC-20 (LOSO) dan SC-78 (per subjek) untuk MF1, κ, dan F1-N1; juga bukti bahwa F1-N1 turun saat data membesar (52,41, 50,03, 47,26). Sebutkan bahwa hasil terbaik dipilih dengan himpunan uji.
2. **duan2021novel**: bukti bahwa fusi EEG + EOG lebih baik daripada EEG saja (+4,03 poin) dan bahwa *focal loss* pada Sleep-EDF tidak menyelesaikan N1 (*recall* 28,9%). Angka 87,5 / 0,83 hanya dengan catatan 15 subjek, 10 subjek uji, dan dua kanal EEG.

**Layak dipakai hanya sebagai contoh masalah metodologi, bukan sebagai pembanding:**

3. **zhao2022deep**: angka tinggi dari subjek sedikit tanpa validasi silang (94,15 = kelompok uji terbaik; rerata 89,91) dan κ non-standar.
4. **liu2022multiscale**: pelaporan tidak konsisten (tiga nilai κ) dan 10-*fold* tanpa pernyataan pemisahan subjek.
5. **satapathy2024machine**: contoh pendekatan fitur buatan tangan + ML klasik dengan EEG + EOG + EMG; kutip pengakuan penulis bahwa uji *subject-dependent* dapat terlalu optimistis (94,18 vs 91,08). Jangan pakai angkanya sebagai pembanding Sleep-EDF modern (data 8 subjek, protokol ambigu, banyak inkonsistensi).

**Hanya klaim kualitatif tanpa angka (status [A]):**

6. **efe2023cosleepnet**: CNN-LSTM + *focal loss* untuk EEG-EOG timpang dengan k-*fold* per subjek.
7. **pathak2021stqs**: CNN + Bi-LSTM multimodal EEG + EOG + EMG; LSTM menambah kinerja; anjuran fokus pada model multimodal.
8. **zhang2024multimodal**: model EEG-EOG dengan Transformer dan *Lovász loss*.

Teks lengkap STQS dan TSEDSleepNet berlisensi CC BY; bila kelompok membukanya manual di peramban, keduanya dapat dinaikkan ke [B] dan angkanya (termasuk protokol, κ, F1-N1) baru boleh dipakai.

**Sebaiknya dikeluarkan, kecuali teks lengkap dibaca manual:**

9. **zhu2025research**: identitasnya sah (*IEEE Access* 13, hlm. 75351–75362), tetapi peran rujukan ini dalam argumen kelompok bergantung pada klaim rinci yang belum terverifikasi (13 subjek, tanpa validasi silang, F1-N1 0,45). Klaim "angka tinggi dari subjek sedikit tanpa validasi silang" sudah didukung oleh zhao2022deep yang berstatus [B]. Bila tetap dipakai, batasi pada klaim kualitatif dari abstrak (VMD + FFT + CNN-LSTM) dan perbaiki halaman di draf Overleaf.
