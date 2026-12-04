# Catatan templat dan koreksi draf teman (Overleaf)

Diperbarui: 3 Desember 2026. Proyek Overleaf "paper deep learning" (6b03e798ad13f930d139ce1a). Cadangan sumber: `paper/overleaf/draf_teman_2026-12-03.zip` (831 KB, diunduh 11.35 WIB); isinya diekstrak ke `paper/overleaf/draf_teman_src/`.

Catatan ini adalah bahan diskusi dengan kelompok, bukan bahan salinan. Isi draf tidak dipakai sebagai sumber pengetahuan; setiap klaim diperiksa terhadap sumber tingkat 1–2.

## 1. Templat

- **Berkas:** `IEEE-conference-template-062824.tex` (321 baris, *main document*), `IEEEtran.cls`, `IEEEtran_HOWTO.pdf`, `fig1.png`, `IEEE-conference-template-062824.pdf`.
- **Kelas:** `\documentclass[conference]{IEEEtran}` dengan `\IEEEoverridecommandlockouts` (templat IEEE versi 27 Juni 2024). Tanpa opsi `a4paper`, sehingga ukuran kertas bawaan *letter*.
- **Paket:** `cite`, `amsmath`, `amssymb`, `amsfonts`, `algorithmic`, `graphicx`, `textcomp`, `xcolor`. Tidak ada `babel`, `siunitx`, `booktabs`, `hyperref`, atau `cleveref`.
- **Daftar pustaka:** `thebibliography` diketik manual (10 entri, `b1`–`b10`), tanpa `.bib`.
- **Kesimpulan untuk format:** templat teman sama dengan format yang disetujui pada ⏸1 (IEEEtran `conference`). Tidak ada templat lain yang perlu diajukan sebagai alternatif. Makalah baru menambahkan `a4paper`, `babel` indonesian, `siunitx`, `booktabs`, `cleveref`, `hyperref`, dan BibTeX dengan `IEEEtran.bst`.

## 2. Struktur draf

| Bagian | Isi |
|---|---|
| Judul | "Automated Sleep Stage Classification using Multimodal Hybrid Deep Learning" ditambah catatan subjudul dan `\thanks` pendanaan dari templat |
| Penulis | Tiga penulis dengan urutan yang sama seperti keputusan; afiliasi "Departemen Informatika, Universitas Multimedia Nusantara, Tangerang"; surel dua anggota tercantum, satu masih teks contoh |
| Abstrak, kata kunci | Masih teks contoh templat |
| I. *Introduction* | Latar Belakang (13 paragraf), Rumusan Masalah (4 butir), Tujuan (4 butir) |
| II. *Method* | Metode Penelitian (1 paragraf), Dataset (2 paragraf); sisanya teks contoh templat (*Equations*, *LaTeX-Specific Advice*, *Some Common Mistakes*, *Authors and Affiliations*, *Figures and Tables*) |
| Hasil, Diskusi, Kesimpulan | Belum ada |
| *Acknowledgment*, *References* | Teks contoh templat dan 10 rujukan |

## 3. Hal yang perlu diputuskan kelompok

1. **Judul.** Draf memakai nama proyek dalam bahasa Inggris. Judul yang disetujui pada ⏸1 berbahasa Indonesia (calon 1).
2. **Afiliasi.** Draf menulis "Departemen Informatika"; keputusan runbook: "Program Studi Informatika, Universitas Multimedia Nusantara". Kota (Tangerang, Indonesia) dapat dipertahankan.
3. **Surel penulis.** Draf mencantumkan surel dua anggota. Perlu konfirmasi pengguna apakah surel dicantumkan, dan surel mana untuk penulis pertama. Sampai ada keputusan, makalah baru tidak mencantumkan surel.

## 4. Klaim draf yang perlu dikoreksi terhadap hasil proyek

| No. | Draf | Sumber tingkat 1–2 | Koreksi |
|---|---|---|---|
| 1 | Ketidakseimbangan kelas ditangani "melalui penerapan strategi pembobotan kelas atau Focal Loss" (Latar Belakang, Tujuan 3) | Ablasi 2×2: *focal loss* tidak lebih baik daripada CE (−0,07, *p* = 0,927); bobot kelas hanya menukar sensitivitas dengan *precision*. Model akhir memakai CE tanpa bobot (fakta A-02, A-12, A-13; KEPUTUSAN K8) | Rumuskan sebagai pertanyaan yang diuji, bukan solusi yang diterapkan. |
| 2 | Rumusan masalah: penerapan arsitektur, kemampuan ekstraksi, pengaruh ketimpangan, kinerja menurut metrik | Pertanyaan penelitian proyek: P1 keunggulan atas *baseline*, P2 kontribusi komponen, P3 besar kebocoran, P4 generalisasi eksternal (CATATAN 1.2) | Ganti dengan P1–P4. Draf tidak menyebut *baseline* GBDT, ablasi, kebocoran, maupun uji eksternal ST, padahal keempatnya adalah inti kompleksitas proyek. |
| 3 | Evaluasi dengan *Accuracy*, *Precision*, *Recall*, MF1, κ, matriks konfusi | Metrik utama MF1; κ; uji berpasangan per subjek dengan IK *bootstrap* 95%, Wilcoxon, dan koreksi Holm; 3 *seed* (DEF-01–DEF-05) | Tambahkan statistik per subjek dan jelaskan mengapa MF1 menjadi metrik utama. |
| 4 | "Dataset ... mencakup tiga jenis sinyal ... sepanjang kanal yang tersedia" | SC-78 (153 rekaman, 78 subjek), SC-20 (bagian dari SC-78), ST (44 rekaman, 22 subjek, uji eksternal); EEG Fpz-Cz dan Pz-Oz, EOG horizontal, *envelope* EMG (D-01–D-18) | Tulis ulang dengan angka dan peran tiap himpunan data. |
| 5 | Model memakai "lapisan Softmax" | Kepala linear 5 kelas per *epoch*; *softmax* hanya pada inferensi (`SleepNet.head`, `predict_probs`) | Kecil; cukup sebut keluaran lima kelas per *epoch*. |
| 6 | Zhu dkk. [b5] dikutip sebagai *IEEE Access* 13, 2025 | CATATAN 14.4 mencatatnya sebagai makalah konferensi IEEE (dokumen 10960449) berstatus [K] | Verifikasi di Tahap 1; bila tidak dapat diverifikasi, keluarkan. |
| 7 | Tidak menyebut kesepakatan antarpakar | Rosenberg & Van Hout 2013: 82,6% keseluruhan, 63,0% N1 (LIT-01, LIT-02) | Masukkan sebagai plafon realistis di Pendahuluan. |

## 5. Catatan gaya (untuk diskusi, tidak memengaruhi makalah baru)

- Istilah asing belum dicetak miring (*Deep Learning*, *Focal Loss*, *epoch*, *feature fusion*).
- Memakai "et al." di dalam teks berbahasa Indonesia; makalah baru memakai "dkk.".
- Beberapa paragraf Latar Belakang mengulang daftar studi yang sama (Li, Zhao, Duan, Jia, Pathak, Zhang) dua kali.
- Pembuka "Selain itu," dan "Sementara itu," berulang (lihat daftar frasa yang dihindari di runbook 5.4).

## 6. Petunjuk rujukan dari draf (tingkat 4, wajib diverifikasi di Tahap 1)

Daftar pustaka draf memuat metadata yang lebih lengkap daripada dokumen kelompok lain. Semuanya diperlakukan sebagai petunjuk, bukan fakta.

- Li dkk. 2022: penulis C. Li, Y. Qi, X. Ding, J. Zhao, T. Sang, M. Lee.
- Liu dkk. 2024: P. Liu dkk., *Artif. Intell. Rev.* 57, Art. no. 301.
- SalientSleepNet: IJCAI-21, hlm. 2614–2620, doi 10.24963/ijcai.2021/360.
- Zhu dkk. 2025: L. Zhu dkk., *IEEE Access* 13, hlm. 75351–75358, doi 10.1109/ACCESS.2025.3559350.
- Satapathy dkk. 2024: *BMC MIDM* 24, Art. no. 119.
- Zhang dkk. 2024 (TSEDSleepNet): *IEEE TNSRE* 32, hlm. 2096–2105.
- CoSleepNet: DOI yang benar (10.1016/j.bspc.2022.104299), berbeda dengan tabel *research gap* (X3) yang salah.
