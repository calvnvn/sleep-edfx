# phan2021towards

- **Rujukan (gaya IEEE):** H. Phan, O. Y. Chén, P. Koch, Z. Lu, I. McLoughlin, A. Mertins, dan M. De Vos, "Towards more accurate automatic sleep staging via deep transfer learning," *IEEE Trans. Biomed. Eng.*, vol. 68, no. 6, hlm. 1787–1798, Jun. 2021, doi: 10.1109/TBME.2020.3020381.
- **DOI:** 10.1109/TBME.2020.3020381 | **Crossref:** cocok (judul sama; *IEEE Transactions on Biomedical Engineering*; vol. 68, no. 6; hlm. 1787–1798; Juni 2021; tujuh penulis sama). Crossref mengeja "Oliver Y. Chen" tanpa diakritik.
- **Akses yang dibaca:** arXiv:1907.13177v3 (27 Agustus 2020), bertanda telah terbit di IEEE TBME, dibaca lewat ar5iv: https://ar5iv.labs.arxiv.org/html/1907.13177. Nomor tabel dan bagian mengikuti versi arXiv.
- **Status:** [B] dibaca dari sumber asli (Bag. I, II-A, II-B, V-A; Tabel I, II, IV).
- **Data dan protokol:**
  - Domain sumber: MASS, 200 subjek (EEG C4-A1, EOG ROC-LOC, EMG CHIN1-CHIN2).
  - Domain target: Sleep-EDF-SC, Sleep-EDF-ST, dan Surrey-cEEGrid (Bag. II-B; Tabel II).
    - Sleep-EDF-SC: 20 subjek (25–34 tahun); validasi silang *leave-one-subject-out*, 4 subjek validasi.
    - **Sleep-EDF-ST: 22 subjek (18–79 tahun) dengan kesulitan ringan memulai tidur; makalah menyatakan hanya malam plasebo yang tersedia.** Validasi silang 11-*fold* (2 subjek uji per *fold*), 4 subjek validasi.
  - Hanya bagian *in-bed* (lampu mati sampai lampu menyala) yang dipakai, baik untuk SC maupun ST.
  - Ketidakcocokan data MASS → Sleep-EDF dinilai "ringan" (*slight*) (Tabel II).
- **Masukan:** EEG Fpz-Cz, EOG ROC-LOC, dan (khusus ST) EMG submental. SeqSleepNet+ memakai spektrogram; DeepSleepNet+ memakai sinyal mentah.
- **Arsitektur:** SeqSleepNet+ dan DeepSleepNet+. Tiga strategi: transfer langsung (DT, model MASS dipakai tanpa pelatihan ulang), *scratch* (dilatih hanya pada data target), dan *finetuning* (FT, model MASS dilatih lanjut pada data target).
- **Ketimpangan kelas:** tidak diperiksa.
- **Hasil (dengan lokasi):**
  - Tabel I, akurasi SeqSleepNet+ kanal tunggal yang dilatih pada MASS: MASS (*in-domain*) 84,5; Sleep-EDF-SC 81,2; Sleep-EDF-ST 80,5.
  - Tabel IV, Sleep-EDF-ST, SeqSleepNet+, masukan EEG·EOG·EMG (ACC / MF1 / κ): DT 79,3 / 73,0 / 0,703; *scratch* 79,4 / 74,5 / 0,709; FT 80,6 / 76,2 / 0,727.
  - Tabel IV, Sleep-EDF-ST, SeqSleepNet+, EEG·EOG: DT 73,1 / 64,2 / 0,615; FT 81,0 / 76,7 / 0,732.
  - Tabel IV, Sleep-EDF-SC, SeqSleepNet+, EEG·EOG: DT 72,0 / 62,1 / 0,601; FT 84,3 / 77,7 / 0,776.
- **Klaim yang dapat dipakai makalah:**
  - Ketidakcocokan data antara himpunan latih dan himpunan uji (kanal, kohort, alat) menurunkan kinerja, dan penalaan pada data target memulihkannya (Bag. I; Tabel I dan IV). Kutipan: "the data mismatch can result in poor inference performance" (Bag. I).
  - Rujukan empiris terdekat untuk uji eksternal pada Sleep-EDF-ST: transfer langsung MASS → ST memberi MF1 73,0 (EEG·EOG·EMG), sedangkan *finetuning* 76,2 (Tabel IV).
  - **Tidak setara dengan uji zero-shot proyek** (SC → ST, MF1 79,0): domain sumber berbeda (MASS vs SC), ST hanya malam plasebo dan bagian *in-bed* (proyek: malam plasebo dan temazepam, *trimming* ±30 menit). Pakai sebagai konteks, bukan baris pembanding.
  - Besarnya penurunan bergantung pada konfigurasi kanal: pada ST, DT EEG·EOG (MF1 64,2) jauh lebih rendah daripada DT EEG·EOG·EMG (73,0) (Tabel IV).
- **Perbedaan dengan dokumen kelompok:**
  - Belum muncul di dokumen kelompok. CATATAN memakai Phan & Mikkelsen (2022) untuk istilah *data mismatch*; makalah ini adalah sumber empiris primernya pada Sleep-EDF.
  - Pernyataan "hanya malam plasebo yang tersedia" berlaku untuk versi data yang dipakai makalah ini (versi rilis tidak diperiksa). Proyek memakai kedua malam ST; jangan menyimpulkan bahwa angka makalah ini mencakup malam temazepam.
- **BibTeX:**
  ```bibtex
  @article{phan2021towards, author={Phan, Huy and Ch{\'e}n, Oliver Y. and Koch, Philipp and Lu, Zongqing and McLoughlin, Ian and Mertins, Alfred and De Vos, Maarten}, title={Towards More Accurate Automatic Sleep Staging via Deep Transfer Learning}, journal={IEEE Transactions on Biomedical Engineering}, year={2021}, volume={68}, number={6}, pages={1787--1798}, doi={10.1109/TBME.2020.3020381}}
  ```
