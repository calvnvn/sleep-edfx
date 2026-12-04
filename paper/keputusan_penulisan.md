# Keputusan penulisan

Diperbarui: 3 Desember 2026 (Tahap 0). Berkas ini mencatat keputusan yang sudah tetap dan usulan yang menunggu persetujuan pada ⏸1.

## 1. Sudah diputuskan (tidak ditanyakan ulang)

- **Penulis, urutan, dan NIM:** Jap Feodrian Calvin (00000083500); Alya Virgia Aurelline (00000111025); Rio Hawari Putra Hakim (00000109470).
- **Afiliasi semua penulis:** Program Studi Informatika, Universitas Multimedia Nusantara.
- **Mata kuliah:** (IF542-F) *Deep Learning*.
- **Dosen pengampu:** Ajie Kusuma Wardhana, S.Kom., M.Eng. Dicantumkan di slide judul. Di makalah IEEEtran tidak ada halaman judul, sehingga usulannya dicantumkan di bagian Ucapan Terima Kasih.
- **Tanpa** pernyataan penggunaan alat AI.
- **Peran anggota** diberikan di Tahap 7; sampai saat itu dipakai penanda P1, P2, P3.
- **Bahasa:** Indonesia ragam ilmiah; istilah teknis Inggris dicetak miring (glosarium Lampiran A runbook).

## 2. Format (disetujui pada ⏸1, 3 Desember 2026)

**Usulan utama: IEEEtran dua kolom, mode `conference`, A4, 10 pt.**

```latex
\documentclass[10pt,a4paper,conference]{IEEEtran}
\usepackage[indonesian]{babel}
\usepackage{icomma}
\usepackage[output-decimal-marker={,}, group-separator={.}, group-minimum-digits=4]{siunitx}
\usepackage{booktabs,graphicx,amsmath,cleveref,hyperref}
\bibliographystyle{IEEEtran}
```

- **Alasan:** gaya IEEE lazim di literatur *sleep staging* (DeepSleepNet, SeqSleepNet, AttnSleep, TSEDSleepNet terbit di IEEE TNSRE). Mode `conference` dipilih daripada `journal` karena blok penulis dengan afiliasi lebih sederhana dan cocok untuk makalah kelompok mata kuliah.
- **Target:** 8–10 halaman isi ditambah daftar pustaka; sekitar 6.000–7.000 kata; 6–8 gambar; 5–7 tabel; 30–45 rujukan.
- **Catatan teknis yang perlu ditangani di Tahap 3:**
  - IEEEtran mencetak "*Abstract*—" dan "*Index Terms*—" secara tetap. Abstrak Indonesia dan *Abstract* Inggris dibuat dengan dua lingkungan bertitel manual, dan "Kata kunci" menggantikan *Index Terms*.
  - `babel` indonesian mengubah nama "Gambar", "Tabel", dan "Daftar Pustaka". `cleveref` perlu nama Indonesia (`\crefname{figure}{Gambar}{Gambar}` dan seterusnya).
  - `icomma` menjaga spasi setelah koma desimal di mode matematika.
- **Alternatif:** bila draf teman di Overleaf memakai templat lain yang jelas disepakati kelompok (misalnya templat jurnal Indonesia atau templat UMN), templat itu diajukan sebagai alternatif setelah Overleaf dapat dibuka (langkah 0.7 tertunda, lihat STATUS).

## 3. Judul (calon 1 disetujui pada ⏸1, 3 Desember 2026)

1. **Klasifikasi Tahap Tidur Otomatis dengan CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded**
   - Menyebut model, data, dan dua kontribusi metodologis (ablasi terkontrol, uji eksternal). Paling lengkap, tetapi panjang (19 kata).
2. **CNN Multi-Cabang dan Bi-LSTM untuk Klasifikasi Tahap Tidur Multimodal: Konteks Waktu, Kebocoran Data, dan Generalisasi ke Rekaman Bertemazepam**
   - Menonjolkan tiga temuan utama (konteks waktu satu-satunya komponen terbukti; kebocoran +10,2 poin; pergeseran REM → N2 di bawah temazepam). Paling informatif bagi pembaca yang mencari temuan.
3. ***Deep Learning* Hibrida Multimodal untuk Klasifikasi Tahap Tidur Otomatis: Evaluasi per Subjek dan Uji Eksternal pada Sleep-EDF Expanded**
   - Paling dekat dengan nama proyek (*Automated Sleep Stage Classification using Multimodal Hybrid Deep Learning*), lebih pendek dan umum.

Judul Inggris untuk *Abstract* mengikuti pilihan, misalnya untuk calon 1: *Automated Sleep Stage Classification with a Multimodal Multi-Branch CNN and Bi-LSTM: Controlled Evaluation and Zero-Shot External Testing on Sleep-EDF Expanded*.

**Rekomendasi:** calon 1. Judul itu memuat "evaluasi terkontrol" dan "uji eksternal *zero-shot*", dua hal yang paling membedakan proyek ini dari literatur dan sekaligus menonjolkan kompleksitas yang dinilai rubrik (40%). Calon 2 lebih menarik, tetapi menyebut temazepam di judul memberi bobot berlebih pada temuan yang masih sebagian berupa dugaan mekanisme.

## 4. Keputusan gaya angka yang diambil dari pemeriksaan Tahap 0

- *p* di bawah 0,001 ditulis "*p* < 0,001", termasuk *p* Holm tanpa Bi-LSTM (0,00074) dan *p* Holm semua sinyal vs EEG saja di ST (0,0004). CATATAN menulis "0,001" dan "0,0004"; makalah tidak mengikuti.
- Komposisi tahap ST memakai set uji 42.405 *epoch* (setelah aturan EEG datar), bukan set 42.467 *epoch* yang dipakai CATATAN 2.11 dan 10.2.
- Usia ST 18–79 tahun (tabel subjek resmi), bukan 18–78 (*header* EDF).
- Korelasi usia memakai usia dari tabel subjek resmi (*baseline* −0,43; CNN −0,37).

## 5. Keputusan ⏸3 (3 Desember 2026)

- Tabel skala eksperimen ditempatkan di Pendahuluan setelah daftar kontribusi, di puncak halaman 2.
- Hipnogram contoh tidak masuk makalah; hanya di slide cadangan.
- Ketersediaan kode: "tersedia atas permintaan kepada penulis".
- Surel penulis tidak dicantumkan.

## 6. Keputusan Revisi R1 (4 Desember 2026)

- Struktur mengikuti arahan dosen: 1 Pendahuluan (1.1 Latar Belakang, 1.2 Rumusan Masalah, 1.3 Tujuan), 2 Metode, 3 Hasil, 4 Diskusi, 5 Kesimpulan.
- Tinjauan Pustaka dilebur ke 1.1 sebagai langkah "kompilasi solusi" dan "perbandingan". Kesimpulan tetap menjadi bab sendiri.
- Bagian Ketersediaan Data dan Kode serta Ucapan Terima Kasih dihapus. Pernyataan kontribusi penulis (CRediT) tidak dibuat. Ini menggantikan butir "dicantumkan di ucapan terima kasih" di bagian 1: nama dosen pengampu cukup di slide judul.
- Rincian di `kerangka/kerangka.md` (Revisi R1) dan runbook bagian 11.
- ⏸R1 (4 Desember 2026): kerangka revisi disetujui. Nama dosen pengampu **tidak** dicantumkan di makalah (opsi b), hanya di slide judul.
- Implementasi R2: Tinjauan dan Pernyataan diarsipkan ke `_arsip/revisi_r1/`; persamaan *focal loss*, F1/MF1, dan κ ditambahkan ke Metode; subbagian Diskusi "Kegagalan per Subjek dan Pengaruh Usia" baru; mourtazaev1995age dipulihkan ([A], tanpa angka).
