# liu2024automatic

- **Rujukan (gaya IEEE):** P. Liu, W. Qian, H. Zhang, Y. Zhu, Q. Hong, Q. Li, dan Y. Yao, "Automatic sleep stage classification using deep learning: Signals, data representation, and neural networks," *Artif. Intell. Rev.*, vol. 57, no. 11, art. no. 301, 2024, doi: 10.1007/s10462-024-10926-9.
- **DOI:** 10.1007/s10462-024-10926-9 | **Crossref:** cocok (judul sama; *Artificial Intelligence Review*; vol. 57, no. 11, nomor artikel 301; terbit daring 23 September 2024; tujuh penulis Peng Liu, Wei Qian, Hua Zhang, Yabin Zhu, Qi Hong, Qiang Li, Yudong Yao; lisensi CC BY-NC-ND 4.0).
- **Akses yang dibaca:** penerbit, akses terbuka, HTML Springer Link: https://link.springer.com/article/10.1007/s10462-024-10926-9.
- **Status:** [B] untuk bagian yang dikutip (Abstrak, Bagian 3.2, 3.3, 7.1, 7.2).
- **Data dan protokol:** tidak berlaku (artikel tinjauan). Desain: tinjauan klasifikasi tahap tidur berbasis *deep learning* (DL-SSC) dengan tiga pertanyaan: sinyal apa yang dipakai, bagaimana sinyal direpresentasikan, dan model DL apa yang efektif (Abstrak). Struktur: 1 Pendahuluan; 2 Metodologi tinjauan; 3 Sinyal, dataset, dan metrik; 4 ASSC berbasis PSG; 5 berbasis sinyal kardiorespirasi; 6 berbasis sinyal nirkontak; 7 Pembahasan dan tantangan; 8 Kesimpulan.
- **Masukan:** tidak berlaku.
- **Arsitektur:** tidak berlaku.
- **Ketimpangan kelas:** dibahas di Bagian 4.1 dan 7.2 (Tabel 7 merangkum riset penanganan ketimpangan kelas); tidak diringkas di sini.
- **Hasil (dengan lokasi):**
  - Bagian 3.2 (*Public datasets*), paragraf sebelum Tabel 6 (distribusi sampel): N2 sekitar 40% dari total sampel, N1 jauh lebih sedikit; pengenalan N1 umumnya paling buruk; contoh: pada Eldele dkk. 2021 (AttnSleep), F1 kelas N1 hanya sekitar 40,0, sementara kelas lain sekitar 85.
  - Bagian 7.2 (*Challenges*), butir ketimpangan kelas: contoh Jia dkk. 2021 (SalientSleepNet), F1-N1 hanya 56,2 pada dataset Sleep-EDF, sementara tahap lain 87,2 atau lebih.
  - Bagian 7.2: perbedaan perangkat PSG dan pengaturan akuisisi menambah heterogenitas data dan menyulitkan generalisasi model di luar lingkungan uji lokal; *transfer learning* dan *domain adaptation* disebut sebagai solusi.
  - Bagian 7.1: akurasi keseluruhan pada sinyal PSG umumnya di atas 80% dan kinerja tampak mencapai *plateau*.
- **Klaim yang dapat dipakai makalah:** N1 adalah kelas dengan kinerja terendah pada model DL, dengan contoh F1-N1 sekitar 40,0 (AttnSleep) dan 56,2 (SalientSleepNet) (Bagian 3.2 dan 7.2); keduanya angka sekunder dari makalah asli, jadi untuk angka sebaiknya kutip makalah aslinya. Kutipan langsung (Bagian 3.2): "N1 stage recognition generally performs the worst".
- **Perbedaan dengan dokumen kelompok:**
  1. Klaim kelompok "F1-N1 mayoritas model ≈ 40–56%" **tidak ditemukan** sebagai pernyataan tentang mayoritas model. Sumber hanya memberi dua contoh di dua bagian berbeda (≈ 40,0 di Bagian 3.2 dan 56,2 di Bagian 7.2) ditambah pernyataan kualitatif bahwa N1 umumnya terburuk. Rentang "40–56" adalah gabungan buatan kelompok dari dua contoh itu. Rumusan aman: "Liu dkk. mencatat N1 umumnya kelas dengan kinerja terendah, misalnya F1-N1 sekitar 40 pada AttnSleep dan 56,2 pada SalientSleepNet."
  2. Angka "sekitar 40,0" untuk AttnSleep adalah pembulatan sekunder dan tidak sama dengan angka di makalah AttnSleep sendiri (42,x menurut dokumen kelompok); jangan dipakai sebagai angka AttnSleep.
  3. Sumber menyebutnya "macro F1-score for the N1 class"; istilah yang tepat adalah F1 per kelas.
- **BibTeX:**
  ```bibtex
  @article{liu2024automatic, author={Liu, Peng and Qian, Wei and Zhang, Hua and Zhu, Yabin and Hong, Qi and Li, Qiang and Yao, Yudong}, title={Automatic sleep stage classification using deep learning: signals, data representation, and neural networks}, journal={Artificial Intelligence Review}, year={2024}, volume={57}, number={11}, pages={301}, doi={10.1007/s10462-024-10926-9}}
  ```
