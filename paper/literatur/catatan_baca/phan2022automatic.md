# phan2022automatic

- **Rujukan (gaya IEEE):** H. Phan dan K. Mikkelsen, "Automatic sleep staging of EEG signals: Recent development, challenges, and future directions," *Physiol. Meas.*, vol. 43, no. 4, art. no. 04TR01, 2022, doi: 10.1088/1361-6579/ac6049.
- **DOI:** 10.1088/1361-6579/ac6049 | **Crossref:** cocok (judul sama; *Physiological Measurement*; vol. 43, no. 4, nomor artikel 04TR01; 28 April 2022; penulis Huy Phan dan Kaare Mikkelsen; lisensi CC BY 4.0). Versi arXiv: 2111.08446 (v3, 9 Mei 2022), tidak dibaca.
- **Akses yang dibaca:** penerbit, akses terbuka, HTML IOPscience: https://iopscience.iop.org/article/10.1088/1361-6579/ac6049. Versi web tidak memuat nomor halaman cetak; lokasi dicatat per bagian.
- **Status:** [B] untuk bagian yang dikutip (Abstrak, Bagian 2, 3, 4.6, 4.7, 4.8, 4.9).
- **Data dan protokol:** tidak berlaku (tinjauan naratif). Struktur: 1 Pendahuluan; 2 Konteks klinis; 3 Penilaian tahap tidur mutakhir; 4 Tantangan dan arah ke depan (4.1 pemantauan longitudinal; 4.2 kualitas sinyal rendah pada perangkat bergerak; 4.3 data sedikit; 4.4 privasi; 4.5 gangguan yang mengubah struktur tidur; 4.6 kritik kotak hitam dan interpretabilitas; 4.7 *data mismatch* akibat pergeseran distribusi antar-dataset/kohort; 4.8 heterogenitas; 4.9 subjektivitas dalam pembangunan model; 4.10 personalisasi penilai); 5 Kesimpulan.
- **Masukan:** tidak berlaku.
- **Arsitektur:** Bagian 3 merumuskan kerangka umum *sequence-to-sequence*: *epoch encoder* (kebanyakan CNN; juga RNN saja, CRNN, GCN, atau Transformer) yang mempelajari vektor ciri dari setiap *epoch* 30 detik, diikuti *sequence encoder* (terutama RNN; juga CNN terdilatasi, *self-attention*, atau Transformer) yang memodelkan hubungan antar-*epoch*. Kedua bagian dioptimalkan bersama secara *end-to-end*; pelatihan dua tahap terpisah dinilai suboptimal.
- **Ketimpangan kelas:** tidak diringkas di sini.
- **Hasil (dengan lokasi):**
  - Abstrak: meski kemajuannya besar, penilaian tahap tidur otomatis belum diadopsi luas di lingkungan klinis.
  - Bagian 4.6.1: ketidakpercayaan klinisi terhadap jaringan dalam yang sulit dijelaskan disebut sebagai hambatan adopsi.
  - Bagian 4.7: data tidur berasal dari berbagai institusi, demografi, penyakit, modalitas, perangkat, dan kondisi akuisisi; ketidakcocokan distribusi melanggar asumsi i.i.d. dan menurunkan akurasi pada data yang distribusinya berbeda. Solusi yang dibahas: *transfer learning* transduktif atau *domain adaptation* (terawasi, semiterawasi, tak terawasi, adversarial), *fine-tuning* model praterlatih, pemetaan data, dan ciri invarian domain. Montase/tata letak kanal dibahas di Bagian 4.8, bukan 4.7.
  - Bagian 4.9: konsensus antarpenilai manusia dilaporkan sekitar κ Cohen 0,76 (mengutip Danker-Hopfe dkk. 2009 dan "Rosenberg dan Van Hout 2014"); konsensus buruk pada *epoch* yang menampilkan ciri lebih dari satu tahap, misalnya N1, *epoch* di batas tahap, dan tidur terfragmentasi.
- **Klaim yang dapat dipakai makalah:** (1) adopsi klinis penilaian otomatis masih terbatas (Abstrak); (2) *data mismatch* antar-dataset/kohort adalah salah satu tantangan terbuka, dengan *domain adaptation* sebagai arah solusi (Bagian 4.7); (3) pola arsitektur dominan adalah *epoch encoder* (umumnya CNN) ditambah *sequence encoder* (umumnya RNN) dalam kerangka *sequence-to-sequence* (Bagian 3); (4) kesepakatan antarpenilai sekitar κ 0,76 dan paling buruk pada N1 (Bagian 4.9). Kutipan langsung (Abstrak): "we have not seen automatic sleep scoring adopted widely in clinical environments".
- **Perbedaan dengan dokumen kelompok:**
  1. "*Data mismatch* sebagai tantangan **utama**": sumber menyajikannya sebagai satu dari sepuluh tantangan (Bagian 4.7) tanpa peringkat kepentingan; tidak ada kata *major*, *main*, *key*, atau *critical* untuk tantangan ini. Ubah menjadi "salah satu tantangan".
  2. "Pergeseran perangkat-populasi": cocok (institusi, demografi, penyakit, modalitas, perangkat, kondisi akuisisi).
  3. "Adopsi klinis rendah": cocok (Abstrak).
  4. "CNN per *epoch* + RNN untuk urutan": cocok sebagai pola dominan, tetapi sumber membingkainya sebagai kerangka *sequence-to-sequence* yang juga mencakup Transformer dan varian lain.
  5. Tahun "Rosenberg dan Van Hout 2014" di Bagian 4.9 berbeda dari `rosenberg2013aasm`; bila angka κ 0,76 dipakai, periksa daftar pustaka Phan dan Mikkelsen terlebih dahulu.
- **BibTeX:**
  ```bibtex
  @article{phan2022automatic, author={Phan, Huy and Mikkelsen, Kaare}, title={Automatic sleep staging of {EEG} signals: recent development, challenges, and future directions}, journal={Physiological Measurement}, year={2022}, volume={43}, number={4}, pages={04TR01}, doi={10.1088/1361-6579/ac6049}}
  ```

- **Tambahan (Tahap 2, 3 Desember 2026):** Bagian 1 (*Introduction*, arXiv HTML v3) menyatakan penilaian tahap tidur manual oleh klinisi menurut manual AASM bersifat padat karya dan memakan waktu sehingga tidak cocok untuk data berskala besar. Kutipan: "labor-intensive and time-consuming manual scoring". Bagian 2 (*Clinical context*) menyebut adanya variasi antarpenilai. Kata "mahal" tidak dipakai sumber.

- **Tambahan (Revisi R1, 4 Desember 2026; arXiv HTML v3, dibaca utuh):**
  - Bagian 1: "Screening, assessment, and diagnosis for sleep disorders require each 30-second epoch of an overnight polysomnogram (PSG) to be assigned a sleep stage." Urutan tahap tidur disebut "a rich source for mining diagnostic markers for a wide range of sleep disorders", dari apnea tidur obstruktif (OSA) sampai narkolepsi.
  - Bagian 1: penilaian manual "cannot be scaled to serve the needs of millions suffering from sleep disorders".
  - Bagian 2, butir 1: "It is very time consuming (and therefore expensive) to manually score an entire night's recording." Kata "mahal" kini didukung sumber.
  - Bagian 2: RBD disebut berkaitan erat dengan penyakit Parkinson (contoh penapisan).
  - Bagian 4.7: ketidakcocokan data antarinstitusi, demografi, perangkat, dan kondisi akuisisi "degrading the accuracy of sleep staging models on unseen data with a shift", bahkan pada model yang dilatih dengan data besar.
  - Bagian 4.9: subjektivitas penilai "is unavoidably transferred into the trained model".
  - **Klaim tambahan yang dapat dipakai:** (5) penilaian tahap tidur adalah dasar penapisan dan diagnosis gangguan tidur seperti OSA dan narkolepsi (Bag. 1); (6) penilaian manual mahal karena memakan waktu (Bag. 2); (7) pergeseran data menurunkan akurasi model pada data baru (Bag. 4.7); (8) ketidaksepakatan penilai terbawa ke model yang dilatih (Bag. 4.9).
