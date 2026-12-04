# STATUS makalah dan presentasi
Diperbarui: 4 Desember 2026

## Posisi
Tahap aktif: Revisi R1 (struktur sesuai arahan dosen) | Langkah terakhir selesai: R5 (dek v4 PPTX + PDF, naskah pembicara dan tanya-jawab v4)
Titik tinjau berikutnya: latihan presentasi dengan stopwatch (maks. 13 menit); peran anggota dan nama presenter | Menunggu pengguna: ya (nama presenter P1–P3)

## Keputusan pengguna
- 2026-12-04 (Revisi R1): struktur makalah mengikuti papan tulis dosen: 1 Pendahuluan (1.1 Latar Belakang, 1.2 Rumusan Masalah, 1.3 Tujuan), 2 Metode, 3 Hasil, 4 Diskusi, 5 Kesimpulan. Tinjauan Pustaka dilebur ke 1.1. Ketersediaan Data dan Kode serta Ucapan Terima Kasih dihapus, dan pernyataan kontribusi penulis tidak dibuat. Ditambahkan risiko, tujuan, persamaan, dan kemungkinan penyebab kegagalan per subjek. Slide ikut disesuaikan. Runbook: bagian 11.
- 2026-12-03: nama, NIM, urutan penulis, mata kuliah (IF542-F) *Deep Learning*, dan dosen pengampu sudah tetap (kepala runbook).
- 2026-12-03: tanpa pernyataan penggunaan alat AI; peran anggota diberikan di Tahap 7 (sampai saat itu P1–P3).
- 2026-12-03: draf Overleaf teman boleh ditimpa setelah cadangan diunduh.
- 2026-12-04 (⏸R2): pengguna meminta lanjut ke sinkronisasi Overleaf dan penyesuaian slide; panjang 14 halaman tidak dipersoalkan. Slide revisi cukup dalam bentuk PPTX (Canva tidak diubah).
- 2026-12-04 (R6): *commit* fa1c9ce langsung di master atas pilihan pengguna. Hanya dek v4 yang dilacak; dek lama, font, PDF cek, dan draf Overleaf teman (memuat email pribadi) masuk .gitignore.
- 2026-12-04 (⏸R3): dek v4 disetujui pengguna dengan syarat durasi presentasi **maksimal 13 menit**. Naskah dipangkas ke perkiraan 12:35 (117 kata/menit + 5 detik per slide); skrip pembangun dek menolak naskah di atas 13 menit.
- 2026-12-04 (R5): dek v4 di slides/v4/ (slide_v4.pptx, slide_v4.pdf; dibangun dari v3 oleh slides/v4/skrip/build_v4.py + notes_v4.py, memerlukan add_slide.py dari skill pptx). 23 slide utama (1 Pendahuluan 1–5, 2 Metode 6–11, 3 Hasil 12–19, 4 Diskusi 20–21, 5 Kesimpulan 22–23) + 8 cadangan (24–31). Canva v2/v3 tidak diubah. Audit angka slide yang berubah: 115/115 cocok; naskah_pembicara.md ditulis ulang dari catatan PPTX; tanya_jawab.md dipetakan ke nomor slide v4, jawaban 9 dan 11 diselaraskan dengan Diskusi. isi_slide.md (spesifikasi Canva lama) tidak diperbarui.
- 2026-12-04 (R4): Overleaf disinkronkan: 5 bagian, main.tex, refs.bib, 7 gambar diunggah; 02_tinjauan dan 07_pernyataan dihapus dari proyek (arsip lokal di _arsip/revisi_r1/). Tidak ada suntingan langsung di Overleaf sejak sinkronisasi 3 Desember. Kompilasi 14 halaman; peringatan identik dengan lokal.
- 2026-12-04 (⏸R1): kerangka revisi disetujui; nama dosen tidak dicantumkan di makalah (hanya slide judul).
- 2026-12-03 (⏸1): judul calon 1 disetujui: "Klasifikasi Tahap Tidur Otomatis dengan CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded".
- 2026-12-03 (⏸1): format IEEEtran dua kolom mode `conference`, A4, 10 pt disetujui.
- 2026-12-03 (⏸1): matriks konfusi ST pilihan (b): inferensi ulang per *seed* dari bobot tersimpan (tanpa pelatihan), keluaran di paper/_ekstrak/.
- 2026-12-03 (⏸1): pengguna sudah menyamakan akun Claude untuk ekstensi Chrome.
- 2026-12-03 (⏸4): panjang dipertahankan ≈ 10 halaman isi (Pendahuluan/Tinjauan tidak diperluas); pengguna meninjau draf penuh di akhir. Catatan pengguna: daftar pustaka terasa terlalu banyak; pertimbangkan membuang rujukan yang kurang penting (dikerjakan nanti, bukan sekarang).
- 2026-12-03 (⏸3): kerangka dan peta klaim disetujui; tabel skala di Pendahuluan (puncak hlm. 2); hipnogram hanya di slide; kode "tersedia atas permintaan"; tanpa surel penulis.
- 2026-12-03 (⏸2): daftar 45 rujukan, 10 rujukan dikeluarkan, dan pelemahan klaim F1-N1 ("kelompok atas", bukan "tertinggi") disetujui.

## Berkas keluaran
- paper/STATUS.md: titik simpan ini.
- paper/fakta_angka.md: sumber angka tunggal (ID D, P, B, C, E, A, L, ST, S, LIT, DEF) dan pencocokan Lampiran B. Selesai untuk Tahap 0.
- paper/keputusan_penulisan.md: keputusan tetap; format IEEEtran `conference` dan judul calon 1 disetujui (⏸1).
- paper/overleaf/: cadangan zip, sumber terekstrak (draf_teman_src/), catatan_koreksi_draf_teman.md.
- paper/tools/audit_sitasi.py: audit refs.bib (Crossref/doi.org, judul-tahun, duplikat, status matriks, \cite vs bib); diuji pada contoh.
- paper/literatur/_standar.bib: 15 rujukan standar/metode, metadata terverifikasi (Crossref, Europe PMC, JMLR, arXiv, JSTOR).
- paper/literatur/catatan_baca/_FORMAT.md: format catatan baca.
- paper/literatur/catatan_baca/*.md: 41 catatan baca (8 *benchmark*, 9 literatur kelompok, 13 rujukan dasar, 9 rujukan baru, Pollard 2026).
- paper/literatur/_hasil_{A_benchmark,B_kelompok,C_dasar,D_baru}.md: ringkasan empat penelaah.
- paper/literatur/matriks_literatur.md: matriks final Tahap 1 (kolom lengkap runbook 1.5), tabel pembanding SC-78, rujukan dikeluarkan, 13 galat dokumen kelompok.
- paper/literatur/_dikeluarkan.txt: 10 rujukan terverifikasi yang diusulkan tidak dipakai (dibaca gabung_bib.py).
- paper/tools/gabung_bib.py → paper/latex/refs.bib (45 entri: 26 [B], 1 [B*], 6 [A], 12 [S]).
- paper/kerangka/kerangka.md: kerangka per bagian (target kata, K-xx, gambar/tabel), daftar 7 gambar dan 6 tabel final dengan sumber data, keputusan terbuka D-1–D-4.
- paper/kerangka/peta_klaim.md: 65 klaim (K-01–K-65) → bukti dan kekuatan (T/K/D/L); cakupan 45 rujukan; kalimat yang dilemahkan.
- paper/latex/main.tex + bagian/00–07: draf pertama lengkap (IEEEtran conference, A4); main.pdf 12 halaman (isi s.d. awal hlm. 11, pustaka hlm. 11–12); 0 overfull, 0 rujukan tak terdefinisi.
- paper/tools/buat_tabel.py → latex/tabel/ (6 tabel; replikasi uji berpasangan diverifikasi terhadap IK tersimpan).
- paper/tools/buat_gambar.py → latex/gambar/*.pdf (7 gambar) dan --slide → slides/aset/*.png (300 dpi).
- paper/tools/audit_angka.py → paper/review/audit_angka.md: 950 bilangan, 0 tidak cocok (setelah 3 perbaikan: presisi literatur Tabel 6, fakta ST-07b).
- audit_sitasi.py (dengan .tex): 44 kunci dikutip = 44 entri refs.bib; ohayon2004meta dikeluarkan (tidak dikutip).
- paper/tools/cek_naskah.py: hitung kata per bagian dan pindai frasa terlarang/ejaan (bersih).
- paper/fakta_angka.md: tambahan A-22 (terverifikasi dari .npz ablasi), D-19, LIT-09d, LIT-09e (Tahap 4, R2-10).
- paper/review/R1_metodologi.md, R2_isi.md, R3_bahasa.md: telaah tiga subagen (25 + 28 + 20 temuan). R2 lengkap walaupun agennya berhenti karena batas pemakaian.
- paper/review/tindak_lanjut.md: pemilahan 73 temuan (69 diperbaiki, 4 sebagian, 6 analisis opsional ditunda). Sesudah perbaikan: audit_angka 1.031 bilangan / 0 tidak cocok; main.pdf 13 halaman (isi s.d. hlm. 12), 0 overfull; abstrak ID 269 kata.
- paper/fakta_angka.md bagian 10: angka literatur terverifikasi (LIT-01–LIT-16).
- paper/tools/prediksi_st_per_seed.py → paper/_ekstrak/st_pred_per_seed.npz: prediksi ST per *seed* dari bobot tersimpan (inferensi saja, terverifikasi identik).
- paper/literatur/matriks_literatur.md: draf rujukan dengan status awal, kandidat baru, dan 12 galat dokumen kelompok.
- paper/tools/nb_teks.py: ekstraktor teks notebook → paper/_ekstrak/nb01–08.md.
- paper/tools/hitung_turunan.py: angka turunan dari data/processed (sensitivitas, *precision*, skala eksperimen, transisi per jam, korelasi usia) → paper/_ekstrak/turunan.txt.
- paper/_ekstrak/: proposal3.md, uts_ai706.md, researchgap_xlsx3.md (teks tanpa gambar; diabaikan git).
- .gitignore: ditambah pola paper/_ekstrak/, paper/overleaf/*.zip, berkas antara LaTeX (belum di-*commit*).

## Masalah terbuka dan perbedaan angka
- **Daftar pustaka:** selesai, dipangkas 44 → 37 atas persetujuan pengguna (3 Desember 2026).
- **Posisi terhadap literatur (Tahap 1):** pada SC-78 per subjek, tiga model melaporkan MF1 lebih tinggi daripada proyek (XSleepNet2 78,7; CMT 79,4 dengan 5-*fold*; SalientSleepNet 79,5 laporan sendiri), dan dua melaporkan F1-N1 lebih tinggi (54,3; 54,2). Klaim "setara, tidak jelas unggul" tetap benar; klaim "F1-N1 termasuk yang tertinggi" dilemahkan menjadi "termasuk kelompok atas".
- **Audit sitasi:** satu catatan tersisa yang disengaja: XSleepNet tercatat 2021 di Crossref (*early access*), terbitan akhir 2022 vol. 44(9) (Europe PMC). Tujuh entri [A]/[B*] hanya boleh untuk klaim kualitatif/sitasi wajib; diperiksa lagi di Tahap 4.
- **Sitasi platform PhysioNet:** halaman dataset meminta Pollard dkk. 2026 (*Nature Health*); Goldberger dkk. 2000 dikeluarkan. Bisa dikembalikan bila kelompok ingin mengikuti halaman umum PhysioNet.
- **Dosis temazepam ST tidak bersumber** (bukan di halaman PhysioNet maupun abstrak Kemp 2000): makalah tidak menyebut dosis.
- **Overleaf (0.7) selesai.** Cadangan `paper/overleaf/draf_teman_2026-12-03.zip`; templat = IEEEtran `conference` (sama dengan format disetujui); koreksi di `paper/overleaf/catatan_koreksi_draf_teman.md`. Terbuka: apakah surel penulis dicantumkan (draf teman mencantumkan surel dua anggota).
- **Format *p* kecil:** CATATAN 2.6, 9.3, 11.1 ("*p* Holm 0,001"), CATATAN 10.3 dan runbook §3 ("0,0004", "0,00008") vs CSV 0,000738 / 0,000403 / 0,000081 → di makalah ditulis "< 0,001".
- **Komposisi tahap pakar ST:** CATATAN 2.11 dan 10.2 memakai set 42.467 *epoch* (nb07; REM 19,5 → 19,8; Wake 11,3 → 8,5) vs set uji 42.405 *epoch* (T/08_st_stage_mix; REM 19,5 → 19,9; Wake 11,1 → 8,4). Makalah memakai set uji (ST-20).
- **Usia ST:** 18–78 (*header* EDF; T/01, CATATAN 4.3) vs 18–79 (tabel resmi; nb07, CATATAN 1.3). Makalah memakai 18–79.
- ***Epoch* berlabel ST:** 42.467 (EDA, CATATAN 4.3) vs 42.405 yang diuji (setelah 62 *epoch* Wake ber-EEG datar diberi −1). Makalah memakai 42.405 dan menjelaskan selisihnya.
- **Usia SC per subjek di notebook 05:** lima subjek (23, 48, 53, 64, 77) memakai usia *header* malam terakhir (mis. subjek 77: 100 vs resmi 85). Kelompok usia tidak berubah; korelasi bergeser kecil (−0,42 → −0,43; −0,36 → −0,37). Makalah memakai usia resmi.
- **Skala mentah antar-rekaman:** CATATAN 5.3 "sekitar 8 kali untuk EEG" berlaku untuk Pz-Oz (7,9); Fpz-Cz 4,5 kali (P-11).
- **Matriks konfusi ST: selesai.** Prediksi per *seed* direkonstruksi dengan `paper/tools/prediksi_st_per_seed.py` (inferensi saja). Verifikasi: rerata 3 *seed* identik dengan `st_predictions.npz` (selisih maks. 0), MF1 dan κ per *seed* sama dengan T/08_st_runs. Angka per *seed*: REM 85,3% → 76,9%, REM→N2 11,3% → 20,9%, N3 80,8% → 88,8% (ST-24–ST-28).
- **F1-N1 AttnSleep:** CATATAN 42,6 / 42,0 vs UTS 42,8 / 42,1 → diselesaikan di Tahap 1 dari PDF lokal.
- **README §1 (Tingkat 2) masih menyebut model dilatih dengan *Focal Loss*;** model akhir memakai CE tanpa bobot. Tidak memengaruhi makalah; dilaporkan ke pengguna.
- **Proposal:** "total 483.428 *epoch*" bertentangan dengan 461.870 di paragraf lain; dicatat di matriks literatur bagian G.
- **Angka belum dicek ke CSV (A-22):** pergeseran sensitivitas/*precision* N1 karena bobot kelas di ablasi berasal dari CATATAN/K8; hitung dari `.npz` ablasi bila dipakai.

## Langkah berikutnya
1. Tanyakan pengguna: (a) analisis opsional yang ditunda di tindak_lanjut.md §5 (usulan: butir 4, REM → N2 per subjek); (b) panjang naik ±0,7 halaman (isi kini s.d. hlm. 12); pemangkasan pustaka (permintaan ⏸4) dapat mengimbanginya.
2. Tahap 4.5–4.6 selesai: Tabel 1 ditambah baris Pre-processing, Arsitektur, Eksperimen, dan total 787 model; judul 5.2 menjadi "Peran Konteks Waktu"; "secara deskriptif" diseragamkan (P4, Kesimpulan). Audit 1.044 bilangan / 0 tidak cocok; 13 halaman.
3. Keputusan pengguna 2026-12-03: panjang 13 halaman diterima; pustaka dipangkas 44 → 37 (7 kunci di literatur/_dikeluarkan.txt); analisis REM → N2 per subjek dikerjakan (tools/rem_n2_per_subjek.py, ST-34–ST-37; CNN 16/22 subjek, Holm 0,008) dan masuk naskah. Audit: 1.069 bilangan / 0 tidak cocok; 37 = 37 rujukan; 0 overfull.
4. Lanjutan 2026-12-03: pustaka 37 → 31 (Plante 2016 dipertahankan karena menopang klaim gelombang lambat); abstrak 199/200 kata. Audit 1.048 / 0; 31 = 31; 13 halaman. main.pdf terkunci penampil saat kompilasi; hasil terbaru di latex/main_cek.pdf (kompilasi ulang main.tex sesudah penampil ditutup).
5. **Tahap 5 selesai (sinkronisasi Overleaf, 3 Desember 2026 sekitar pukul 20.29 WIB).**
   - Proyek https://www.overleaf.com/project/6b03e798ad13f930d139ce1a kini berisi main.tex, refs.bib, bagian/ (8), tabel/ (6), dan gambar/ (7).
   - Main document = main.tex; kompilator pdfLaTeX; TeX Live 2026 (sama dengan lokal).
   - Lima berkas templat lama dihapus: fig1.png, IEEE-conference-template-062824.tex/.pdf, IEEEtran_HOWTO.pdf, IEEEtran.cls. Sebelum dihapus, templat .tex diverifikasi identik dengan cadangan (SHA-256 sama), dan semuanya ada di paper/overleaf/draf_teman_2026-12-03.zip.
   - Hasil kompilasi Overleaf: 13 halaman, sama dengan lokal. Peringatannya juga identik: 5 peringatan newunicodechar dan 3 underfull dengan badness yang sama; 0 overfull. Awal teks halaman 6, 12, dan 13 cocok; gambar dan tabel tampil.
   - Sumber kebenaran tetap paper/latex/. Suntingan langsung di Overleaf harus diunduh lalu digabungkan secara sadar. IEEEtran.cls memakai versi TeX Live, bukan salinan proyek.
6. **Keputusan pengguna (3 Desember 2026): bagian Kontribusi Penulis dihapus dari makalah**, karena tidak wajib. Bagian Ketersediaan Data dan Kode serta Ucapan Terima Kasih tetap ada. Kompilasi tetap 13 halaman, audit bersih, dan main.pdf sudah diperbarui. **Overleaf belum disinkronkan ulang** untuk perubahan 07_pernyataan.tex; ini dilakukan bersama sinkronisasi akhir di Tahap 7. Butir daftar periksa "kontribusi penulis" menjadi tidak berlaku.
7. **Tahap 6.1–6.4 selesai (draf):**
   - slides/alur.md: busur cerita, pembagian P1–P3, dan pemetaan ke 10 tata letak templat;
   - slides/isi_slide.md: 16 slide utama dan cadangan C1–C8;
   - slides/naskah_pembicara.md: 1.297 kata, sekitar 11 menit bicara ditambah jeda, kira-kira 12–13 menit;
   - slides/tanya_jawab.md: 19 pertanyaan dengan penjawab dan slide pendukung;
   - aset: g1–g7 dirender ulang dengan huruf Arial; aset baru s1_kebocoran, s2_st_sinyal, s3_rem_n2, dan s4_sinyal (dibuat oleh buat_gambar.py --slide).
   - audit_angka.py kini punya opsi --slides: 423 bilangan, dan yang tidak cocok hanya angka meta (ukuran, dpi, jumlah kata) serta "238 ribu" (pembulatan dari 237.874).
   - Templat Canva dari pengguna: https://www.canva.com/design/DAHcrWMLyvQ ("Orange and Beige Minimalist Project Proposal", 10 halaman, 1920×1080). Sudah dibaca (read-only) dan belum diubah.
8. **Keputusan pengguna (3 Desember 2026): alur dan isi slide disetujui ("Okay setuju, mari buat slide nya").**
9. **Tahap 6.5 selesai:**
   - Desain kerja: salinan templat `DAHcrjZ2E7g` ("Kelompok 8 - Klasifikasi Tahap Tidur (IF542-F)"), https://www.canva.com/d/TdH9MSMYqZzuyio. Templat asli DAHcrWMLyvQ tidak diubah.
   - Urutan halaman: S1–S16, lalu C1–C8 (24 halaman). Halaman ke-25 ("our experts" dari templat) masih ada di desain karena penghapusan halaman perlu persetujuan; halaman ini tidak ikut diekspor.
   - Catatan pembicara: S1–S16 dari naskah_pembicara.md (tanpa penanda Markdown); C2–C7 berisi jawaban tanya_jawab.md yang merujuk slide itu.
   - Ekspor: slides/Kelompok8_Presentasi.pdf (24 halaman) dan slides/Kelompok8_Presentasi.pptx (24 slide, 24 catatan). Urutan diperiksa lewat lembar kontak.
   - Aset baru: aset/s5_fold.png (skema *fold* untuk S7, dari buat_gambar.py).
   - isi_slide.md disinkronkan dengan dek: visual S7, subjudul S8 ("Semua angka di slide lain berasal dari eksperimen sebesar ini"), serta subjudul dan keterangan C1–C6 (C6 kini memuat kolom Selisih, E-08). Audit --slides: 432 bilangan, 10 tidak cocok, semuanya angka meta.
   - naskah_pembicara.md: salah ketik di S13 ("79,0, Subjek" menjadi "79,0. Subjek").
   - Perbaikan manual yang tersisa (tidak bisa lewat API): miring sebagian untuk istilah Inggris di dalam kalimat; teks tambahan memakai huruf bawaan Canva, bukan huruf isi templat; nama presenter P1–P3.
10. **Tahap 6.6 selesai (dek v2, 4 Desember 2026):**
   - Alasan: umpan balik pengguna bahwa dek v1 "terlalu AI". Diminta fokus ke inti, semua hasil dari keluaran notebook, mirip makalah, tata letak bebas (tidak terikat templat), gambar terpampang jelas, warna biru navy, dan dibangun di Canva.
   - Desain: `DAHcvfcjwGY` ("Kelompok 8 - Klasifikasi Tahap Tidur (IF542-F) v2 navy"), https://www.canva.com/d/hWDkUJ3sFzC7ihT. Dek v1 merah (`DAHcrjZ2E7g`) tidak diubah.
   - Isi: 27 halaman, yaitu 19 slide utama (judul s.d. terima kasih) dan 8 cadangan. Setiap slide hasil menyebut notebook sumbernya di judul dan keterangan.
   - Palet: navy #14284B, aksen #2F6DB5, teks #1E2633, abu #5B6677, latar kotak #EEF3FA. Grid 1920×1080, margin 96.
   - Alat: tools/canva_v2.py (menghasilkan slides/v2/ops/pNN_add.json dan isi_slide_v2.md) dan tools/canva_v2_fmt.py (operasi format teks).
   - Ekspor: slides/v2/deck_v2_navy.pdf (27 halaman) dan slides/v2/deck_v2_navy.pptx.
   - Naskah: slides/v2/naskah_pembicara_v2.md mengikuti 19 slide utama (P1 slide 1–5, P2 6–12, P3 13–19; 1.262 kata, sekitar 13 menit dengan jeda) dan memuat tabel slide cadangan. Naskah v1 (slides/naskah_pembicara.md) disimpan sebagai arsip. Catatan pembicara Canva diselaraskan dengan naskah ini (disetujui dan disimpan 4 Desember 2026), dan PPTX diekspor ulang (27 slide, 27 catatan).
   - Catatan proses: slide 1–2 dan halaman kosong 3–27 sempat disimpan sebelum ada persetujuan; hal ini sudah disampaikan ke pengguna. Slide 3–27 disimpan setelah disetujui pada 4 Desember 2026.
11. **Tahap 6.7 selesai (dek v3, 4 Desember 2026):**
   - Alasan: pengguna menilai dek v2 monoton ("AI slop"). Isi v2 dipertahankan, tampilannya diganti ke desain "Navy tegas" yang disetujui pengguna.
   - Desain: `DAHcv13aV3g` (lihat slides/v3/canva_id.txt). Dek v2 `DAHcvfcjwGY` tidak diubah.
   - Isi: 27 halaman, yaitu 19 slide utama dan 8 cadangan (hiperparameter, hipnogram, kurva pelatihan, ablasi sinyal, spektrum daya, REM–temazepam, usia dan kegagalan, rujukan). Atas permintaan pengguna, slide pembatas bab dihapus dan diganti penanda bab bergaya makalah di kiri atas ("1 · PENDAHULUAN", "4 · HASIL · P2", dan seterusnya). Penanda tidak memuat nomor notebook karena nomor itu hanya untuk keperluan internal.
   - Audit angka teks dek v3 (setelah disimpan): 124 bilangan, 1 tidak cocok, yaitu "1,09 jt" (pembulatan dari 1.089.477).
   - Ekspor: slides/v3/slide_v3.pdf dan slides/v3/slide_v3.pptx (27 slide, 27 catatan pembicara). Lembar kontak: slides/v3/pratinjau_v3_lengkap.png.
   - Perbaikan manual yang tersisa di Canva: jenis huruf judul slide cadangan dan teks tambahan, karena API tidak dapat mengatur huruf *ultrabold*.
12. **Berikutnya:** ⏸5, yaitu pengguna meninjau dek. Lalu Tahap 7: peran anggota dan nama presenter, sinkronisasi akhir Overleaf, daftar periksa, dan *commit* di cabang paper/final-report setelah disetujui.
