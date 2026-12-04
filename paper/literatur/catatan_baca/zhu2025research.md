# zhu2025research

- **Rujukan (gaya IEEE):** L. Zhu, Q. Guan, Y. Liu, J. Xu, dan S. Ma, "Research on sleep stage classification of electroencephalogram signals based on CNN and LSTM," *IEEE Access*, vol. 13, hlm. 75351–75362, 2025, doi: 10.1109/ACCESS.2025.3559350.
- **DOI:** 10.1109/ACCESS.2025.3559350 | **Crossref:** cocok untuk identitas (judul sama; *IEEE Access* vol. 13, hlm. **75351–75362**, 2025; lima penulis sesuai urutan di atas; lisensi CC BY 4.0). Tautan teks lengkap di Crossref memakai arnumber 10960449, dan DOAJ menautkan artikel ini ke ieeexplore.ieee.org/document/10960449. Jadi dokumen IEEE Xplore 10960449 adalah artikel jurnal *IEEE Access* yang sama, bukan makalah konferensi.
- **Akses yang dibaca:** metadata Crossref dan DOAJ; abstrak dari Semantic Scholar dan DOAJ, diakses 3 Desember 2026. Teks lengkap (CC BY) di IEEE Xplore menolak akses otomatis.
- **Status:** [A] identitas sudah dipastikan; isi hanya abstrak.
- **Data dan protokol:** Tidak disebut di abstrak. Klaim kelompok (13 subjek, tanpa validasi silang) belum dapat diverifikasi.
- **Masukan:** Sinyal EEG tidur; fitur diekstrak dengan *band-pass filter* yang dipadukan dengan VMD dan FFT (abstrak). Kanal tidak disebut di abstrak.
- **Arsitektur:** Dua model: LSTM dan LSTM + CNN (abstrak). Jumlah lapis dan arah LSTM (satu arah atau Bi-LSTM) tidak disebut di abstrak.
- **Ketimpangan kelas:** Tidak disebut di abstrak.
- **Hasil (dengan lokasi):** Akurasi 87% (LSTM dengan VMD + FFT) dan 92% (LSTM + CNN dengan VMD + FFT), dibulatkan (abstrak). Angka 92,07 dan F1-N1 0,45 tidak dapat dilihat.
- **Klaim yang dapat dipakai makalah:** Hanya kualitatif: contoh studi yang memadukan dekomposisi VMD + FFT dengan CNN dan LSTM pada EEG tidur (abstrak). Tidak ada angka yang boleh dipakai selain akurasi abstrak yang dibulatkan, dan itu pun tanpa protokol yang diketahui.
- **Perbedaan dengan dokumen kelompok:**
  - Dua klaim identitas yang tampak bertentangan merujuk artikel yang sama. CAT 14.4 ("IEEE (konferensi), dokumen 10960449") keliru menyebut konferensi; yang benar artikel jurnal *IEEE Access* 13.
  - Draf Overleaf (b5) menulis hlm. 75351–75358; Crossref dan DOAJ menulis **75351–75362**.
  - DOI 10.1109/ACCESS.2025.3559350 dan tautan X3 (ieeexplore.ieee.org/abstract/document/10960449) benar.
  - Klaim rinci kelompok (13 subjek; Fpz-Cz; CNN 4 lapis + Bi-LSTM 2 lapis; akurasi 92,07; F1-N1 0,45; tanpa validasi silang; di P3 F1-N1 rendah "karena *cross-entropy*") belum terverifikasi. Abstrak menyebut "LSTM+CNN", bukan Bi-LSTM.
  - P3 (bagian ketimpangan kelas) mengaitkan contoh Zhu dkk. dengan akurasi ≈ 85%; abstrak melaporkan 92%.
  - CAT bagian posisi hasil ("angka 92–94% berasal dari subjek sedikit tanpa validasi silang; Zhu dkk. 2025; Zhao dkk. 2022"): untuk Zhu dkk. belum terverifikasi; Zhao dkk. 2022 sudah cukup untuk mendukung klaim itu.
  - Status [K] dapat dinaikkan ke [A]. Bila klaim rinci tetap dipakai, teks lengkap harus dibaca manual dulu.
- **BibTeX:**
  ```bibtex
  @article{zhu2025research, author={Zhu, Liying and Guan, Qingxin and Liu, Yunqing and Xu, Jiayue and Ma, Sha}, title={Research on Sleep Stage Classification of Electroencephalogram Signals Based on {CNN} and {LSTM}}, journal={IEEE Access}, year={2025}, volume={13}, pages={75351--75362}, doi={10.1109/ACCESS.2025.3559350}}
  ```
