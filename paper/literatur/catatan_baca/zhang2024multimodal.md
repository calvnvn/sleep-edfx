# zhang2024multimodal

- **Rujukan (gaya IEEE):** Z. Zhang, B.-S. Lin, C.-W. Peng, dan B.-S. Lin, "Multi-modal sleep stage classification with two-stream encoder-decoder," *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, vol. 32, hlm. 2096–2105, 2024, doi: 10.1109/TNSRE.2024.3394738.
- **DOI:** 10.1109/TNSRE.2024.3394738 | **Crossref:** cocok (judul sama; *IEEE TNSRE* vol. 32, hlm. 2096–2105, 2024; empat penulis sesuai urutan di atas; lisensi CC BY 4.0; tautan teks lengkap ke dokumen IEEE Xplore 10552163). DOAJ dan PubMed (PMID 38848223) memberi metadata yang sama.
- **Akses yang dibaca:** abstrak PubMed (PMID 38848223) melalui Europe PMC dan Semantic Scholar, diakses 3 Desember 2026. Teks lengkap berlisensi CC BY tersedia di IEEE Xplore (dokumen 10552163), tetapi server IEEE menolak akses otomatis (HTTP 418 atau halaman kosong). Tidak ada salinan PMC.
- **Status:** [A] abstrak dan metadata saja. Teks lengkap terbuka dan dapat dibaca manual untuk menaikkan status ke [B].
- **Data dan protokol:** Sleep-EDF-39 dan Sleep-EDF-153 (abstrak). Penamaan ini kemungkinan merujuk ke 39 rekaman SC-20 dan 153 rekaman SC-78, tetapi belum dipastikan dari teks lengkap. Jumlah *fold*, pemisahan per subjek, dan *trimming* tidak diketahui.
- **Masukan:** EEG dan EOG, masing-masing satu aliran (abstrak). Representasi masukan tidak disebut di abstrak.
- **Arsitektur:** TSEDSleepNet, terinspirasi kerangka DSA2F: *encoder* dua aliran untuk fitur multiskala EOG dan EEG; *self-attention* untuk memfusikan fitur menjadi fitur *saliency* multimodal; *coarser-scale construction module* (CSCM) untuk fitur multiresolusi; modul Transformer untuk fitur temporal jangka panjang dan pendek; *decoder* yang memulihkan detail lapis bawah (abstrak). Jumlah parameter tidak diketahui.
- **Ketimpangan kelas:** *Lovász loss* (abstrak).
- **Hasil (dengan lokasi):** Sleep-EDF-39: ACC 88,9; MF1 84,8. Sleep-EDF-153: ACC 85,2; MF1 79,7 (abstrak). κ dan F1-N1 tidak tersedia dari abstrak.
- **Klaim yang dapat dipakai makalah:** Hanya klaim kualitatif dari abstrak: contoh model multimodal EEG-EOG mutakhir yang memakai fusi *self-attention*, Transformer, dan *Lovász loss* untuk ketimpangan kelas. Angka sebaiknya tidak dipakai sebagai pembanding SC-20/SC-78 sebelum protokolnya dibaca di teks lengkap.
- **Perbedaan dengan dokumen kelompok:**
  - Angka X3 (88,9 / 84,8 dan 85,2 / 79,7) cocok dengan abstrak.
  - Halaman 2096–2105 benar menurut Crossref; tanda tanya pada klaim halaman dapat dihapus.
  - CAT 3 (tabel pendekatan) menggolongkan TSEDSleepNet sebagai "Transformer murni": keliru. Model ini *encoder-decoder* dua aliran dengan fusi *self-attention* dan modul Transformer.
  - CAT 14.4 menulis "SC-39 dan SC-153"; nama di makalah "Sleep-EDF-39" dan "Sleep-EDF-153" (jumlah rekaman, bukan subjek).
  - P3 "parameter sangat bengkak dan komputasi rumit": tidak dapat diverifikasi dari abstrak.
  - X3 "belum menggunakan EMG": sesuai abstrak.
  - Status [K] dapat dinaikkan ke [A].
- **BibTeX:**
  ```bibtex
  @article{zhang2024multimodal, author={Zhang, Zhao and Lin, Bor-Shyh and Peng, Chih-Wei and Lin, Bor-Shing}, title={Multi-Modal Sleep Stage Classification With Two-Stream Encoder-Decoder}, journal={IEEE Transactions on Neural Systems and Rehabilitation Engineering}, year={2024}, volume={32}, pages={2096--2105}, doi={10.1109/TNSRE.2024.3394738}}
  ```
