# efe2023cosleepnet

- **Rujukan (gaya IEEE):** E. Efe dan S. Özşen, "CoSleepNet: Automated sleep staging using a hybrid CNN-LSTM network on imbalanced EEG-EOG datasets," *Biomedical Signal Processing and Control*, vol. 80, art. 104299, Feb. 2023, doi: 10.1016/j.bspc.2022.104299.
- **DOI:** 10.1016/j.bspc.2022.104299 | **Crossref:** cocok (judul sama; *Biomedical Signal Processing and Control* vol. 80, nomor artikel 104299; terbit Februari 2023; penulis Enes Efe dan Seral Ozsen, ditulis tanpa diakritik di Crossref; penerbit Elsevier). Crossref tidak memuat abstrak.
- **Akses yang dibaca:** ScienceDirect menolak akses (HTTP 403; artikel berbayar). Repositori institusi KTUN (GCRIS, handle 20.500.13091/3160) tidak dapat dihubungi dan menurut hasil pencarian berstatus akses tertutup. Semantic Scholar tidak mencatat PDF terbuka. Abstrak dibaca dari rekaman katalog perpustakaan Summon (vufind.katalog.k.utb.cz) yang memuat abstrak penerbit (diakses 3 Desember 2026).
- **Status:** [A] abstrak dan metadata saja. Teks lengkap tidak tersedia secara terbuka.
- **Data dan protokol:** Menurut abstrak, model dilatih pada empat basis data yang tidak disebut namanya, dengan validasi k-*fold* per subjek (nilai k tidak disebut). Basis data yang menghasilkan angka terbaik tidak disebut. Jumlah subjek, *trimming*, dan versi Sleep-EDF (bila ada) tidak diketahui.
- **Masukan:** Hasil terbaik memakai dua kanal, EEG dan EOG. Abstrak menyebut transformasi kosinus diskret (DCT) sebagai bagian metode; bentuk masukan persisnya tidak diketahui.
- **Arsitektur:** Jaringan hibrida CNN-LSTM; abstrak menekankan kompleksitas model yang rendah. Jumlah parameter tidak diketahui.
- **Ketimpangan kelas:** *Focal loss* menggantikan *categorical cross-entropy*; DCT juga disebut sebagai cara mengatasi ketimpangan data latih (abstrak).
- **Hasil (dengan lokasi):** ACC 87,11; κ 0,8181 (ditulis 81,81%); MF1 79,83 untuk konfigurasi EEG-EOG (abstrak). Basis data untuk angka ini tidak disebut. F1-N1 dan angka per basis data tidak tersedia.
- **Klaim yang dapat dipakai makalah:** Hanya klaim kualitatif dari abstrak: CNN-LSTM dengan *focal loss* dipakai untuk data EEG-EOG yang timpang dan dievaluasi dengan k-*fold* per subjek. Angka tidak boleh dipakai sebagai pembanding SC-20/SC-78 karena basis data dan protokolnya tidak diketahui.
- **Perbedaan dengan dokumen kelompok:**
  - X3 menulis DOI 10.1109/TNSRE.2021.3076234; itu DOI AttnSleep. DOI yang benar 10.1016/j.bspc.2022.104299 (sudah tercatat di matriks bagian G).
  - X3 "κ 81,81%" dan CAT "κ 0,818": nilainya sama (0,8181); di makalah tulis sebagai 0,818.
  - X3 dan CAT "per subjek k-*fold* pada empat basis data; EEG-EOG; CNN-LSTM + DCT + *focal loss*": sesuai abstrak.
  - CAT 3 (pemetaan penanganan ketimpangan): "CoSleepNet: *focal loss*" sesuai abstrak.
  - Draf Overleaf b10 menulis "vol. 80, pt. 1"; Crossref tidak memuat keterangan *Part 1*. Tidak salah (volume Elsevier ini memang terbagi), tetapi cukup "vol. 80, art. 104299".
  - UTS V7 mengecualikan rujukan ini karena teks lengkap tidak dapat diakses; statusnya tetap [A].
- **BibTeX:**
  ```bibtex
  @article{efe2023cosleepnet, author={Efe, Enes and {\"O}z{\c{s}}en, Seral}, title={{CoSleepNet}: Automated sleep staging using a hybrid {CNN-LSTM} network on imbalanced {EEG-EOG} datasets}, journal={Biomedical Signal Processing and Control}, year={2023}, volume={80}, pages={104299}, doi={10.1016/j.bspc.2022.104299}}
  ```
