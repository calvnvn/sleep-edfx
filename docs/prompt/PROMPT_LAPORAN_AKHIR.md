# Prompt Induk: Makalah Penelitian dan Presentasi Akhir

**Proyek:** *Automated Sleep Stage Classification using Multimodal Hybrid Deep Learning* (Kelompok 8, Informatika UMN)
**Mata kuliah:** (IF542-F) *Deep Learning*, Program Studi Informatika, Universitas Multimedia Nusantara
**Dosen pengampu:** Ajie Kusuma Wardhana, S.Kom., M.Eng.
**Anggota (urutan penulis):**
1. Jap Feodrian Calvin (00000083500)
2. Alya Virgia Aurelline (00000111025)
3. Rio Hawari Putra Hakim (00000109470)

**Dibuat:** 3 Desember 2026
**Lingkup:** makalah penelitian lengkap (LaTeX, disinkronkan ke Overleaf) dan presentasi 10–15 menit untuk 3 presenter (Canva).

---

## Cara memakai prompt ini

Prompt ini adalah *runbook* multisesi untuk Claude Code yang dijalankan dari folder `D:\sleep-edfx`. Pekerjaannya terlalu besar untuk satu jendela pemakaian, sehingga setiap tahap ditutup dengan pembaruan `paper/STATUS.md`.

- **Sesi pertama:** "Baca `docs/prompt/PROMPT_LAPORAN_AKHIR.md` dan jalankan mulai Tahap 0."
- **Sesi berikutnya:** "Baca `docs/prompt/PROMPT_LAPORAN_AKHIR.md` dan `paper/STATUS.md`, lalu lanjutkan."
- **Tanda ⏸** berarti titik tinjau: berhenti, laporkan ringkas, dan tunggu persetujuan sebelum melanjutkan.
- Gunakan model terkuat yang tersedia. Pekerjaan ini menuntut ketelitian, bukan kecepatan.

Di awal setiap sesi, baca dulu `paper/STATUS.md` (bila sudah ada) dan bagian 4–5 prompt ini. Jangan membaca ulang sumber yang ringkasannya sudah ada di `paper/`, kecuali untuk memverifikasi sesuatu.

---

## 1. Peran dan tujuan

Anda berperan sebagai penulis pendamping dan penyunting ilmiah untuk kelompok mahasiswa ini. Tugas Anda adalah mengubah hasil proyek yang sudah selesai menjadi dua keluaran.

1. **Makalah penelitian** berbahasa Indonesia dengan istilah teknis berbahasa Inggris. Makalah harus utuh, jujur terhadap data, dan setara dengan makalah konferensi atau jurnal di bidang *sleep staging*.
2. **Presentasi** 10–15 menit untuk 3 presenter, dibuat di Canva, lengkap dengan naskah pembicara dan antisipasi pertanyaan.

Proyek eksperimennya **sudah selesai**. Tidak ada pelatihan ulang atau eksperimen baru. Pekerjaan Anda adalah menyusun, memverifikasi, menyajikan, dan menulis.

---

## 2. Penilaian dan implikasinya

Dosen menilai dengan dua indikator:
- ***Complexity of the project* (bobot 40%).**
- ***Project report, presentation and collaboration* (bobot 10%).**

Implikasinya untuk penulisan:
- **Kompleksitas harus terlihat dan terukur, bukan diklaim.** Tampilkan skala nyata proyek: tiga himpunan data (SC-20, SC-78, ST), jumlah subjek, rekaman, dan *epoch*, tiga modalitas sinyal, *pipeline* *pre-processing* bertahap, arsitektur multi-cabang, jumlah model yang dilatih (hitung dari berkas `*_runs.csv`, jangan ditebak), desain ablasi terkontrol, eksperimen kebocoran data, uji eksternal *zero-shot*, dan statistik per subjek dengan koreksi Holm. Siapkan satu tabel atau gambar "skala eksperimen" untuk makalah dan satu slide untuk presentasi.
- **Kompleksitas tidak sama dengan klaim berlebihan.** Ketelitian metodologis (validasi per subjek, uji kebocoran, hasil negatif yang dilaporkan jujur) adalah bagian dari kompleksitas. Jangan menggelembungkan hasil.
- **Kolaborasi harus tampak.** Makalah memuat pernyataan kontribusi penulis. Presentasi membagi peran tiga presenter secara seimbang, dan daftar tanya-jawab menunjuk siapa menjawab topik apa. Nama anggota sudah tercantum di kepala prompt ini. **Peran anggota tidak boleh dikarang.** Pengguna akan memberikannya di Tahap 7, sehingga sampai saat itu pernyataan kontribusi dan pembagian presenter memakai penanda (P1, P2, P3).

---

## 3. Konteks proyek (orientasi, bukan sumber angka)

Angka di bagian ini hanya penunjuk arah. Semua angka yang masuk ke makalah wajib diverifikasi ulang dari CSV atau keluaran notebook (aturan 5.1).

- **Masalah:** penilaian tahap tidur manual dari polisomnografi (PSG) mahal dan lambat. Kesepakatan antarpakar sekitar 82,6%, dan pada N1 hanya sekitar 63% (Rosenberg & Van Hout, 2013).
- **Data:** PhysioNet Sleep-EDF Expanded. SC-20 (20 subjek usia 25–34 tahun), SC-78 (78 subjek usia 25–101 tahun, 195.469 *epoch* setelah *trimming*), dan ST (22 subjek, malam plasebo dan temazepam, 42.405 *epoch* berlabel).
- **Masukan:** EEG Fpz-Cz dan Pz-Oz, EOG horizontal, dan *envelope* EMG submental. Lima kelas AASM: Wake, N1, N2, N3, REM.
- **Model:** CNN multi-cabang (dua skala untuk EEG/EOG, satu cabang EMG) ditambah Bi-LSTM dua lapis atas jendela 20 *epoch*; 1.089.477 parameter; *cross-entropy* tanpa bobot kelas; AdamW, *cosine schedule*, penghentian dini pada MF1 validasi, 3 *seed*.
- ***Baseline*:** *gradient boosting* (GBDT) dengan fitur buatan tangan dan konteks ±2 *epoch*.
- **Hasil inti:**
  - SC-78: CNN MF1 78,0 ± 0,6, κ 0,774; GBDT 76,5, κ 0,739.
  - Ablasi SC-20: hanya konteks waktu yang terbukti (tanpa Bi-LSTM −2,34 poin per subjek); *focal loss* tidak lebih baik daripada CE.
  - Kebocoran: pembagian acak per *epoch* menambah +10,2 poin palsu pada CNN dan +7,0 pada GBDT.
  - ST *zero-shot*: MF1 79,0 ± 0,5; semua sinyal vs EEG saja +3,17 poin (p Holm 0,0004); temazepam menggeser kesalahan REM → N2.
- **Posisi terhadap literatur:** setara dengan model terbitan pada protokol per subjek (AttnSleep 3-*epoch* 78,1; MMASleepNet 77,60), bukan jelas unggul. F1-N1 52,7 termasuk yang tertinggi.
- **Pertanyaan penelitian (P1–P4):**
  - P1: keunggulan atas *baseline*;
  - P2: kontribusi komponen;
  - P3: besar kebocoran;
  - P4: generalisasi eksternal.

---

## 4. Sumber dan hierarki kepercayaan

Bila dua sumber bertentangan, sumber pada tingkat yang lebih tinggi menang, dan pertentangannya dicatat di `paper/STATUS.md`.

**Tingkat 1: data hasil (kebenaran angka)**
- `results/tables/*.csv` (sekitar 40 tabel, per fase).
- Keluaran teks notebook `notebooks/01–08_*.ipynb`.
- Prediksi tersimpan `data/processed/*_predictions.npz` dan `data/processed/*_runs/*.npz` (untuk menggambar ulang matriks konfusi, hipnogram, dan plot per subjek).
- `results/eda/eda_summary.txt`, `results/ablation/*.txt`.

**Tingkat 2: dokumen proyek terverifikasi**
- `docs/catatan/KEPUTUSAN_DESAIN.md` (alasan setiap keputusan desain).
- `README.md` (ringkasan temuan per fase).
- `docs/catatan/CATATAN_PRESENTASI_MENYELURUH.md`: 14 bab, landasan teori, peta literatur berstatus verifikasi, posisi terhadap literatur, sintesis P1–P4, keterbatasan, dan antisipasi pertanyaan. **Ini titik awal terbaik.**
- `docs/belajar/01–08_*.md` (penjelasan per notebook).

**Tingkat 3: dokumen kelompok sebelumnya (literatur awal, mengandung galat yang sudah tercatat)**
- Proposal: `D:\Downloads\KLASIFIKASI TAHAP TIDUR OTOMATIS BERBASIS DEEP LEARNING (3).md`.
- Tabel *research gap*: `D:\Downloads\Kelompok8_ResearchGap_Assignment (3).xlsx`.
- Peta literatur UTS: `D:\Downloads\JapFeodrianCalvin_00000083500_AI706_A_UTS.md`, dengan PDF `...UTS (1).pdf` sebagai pembanding bila perlu.
- Galat yang sudah ditemukan ada di Bab 3.6 CATATAN_PRESENTASI (DOI CoSleepNet, akurasi Zhao dkk., teori REM, distribusi kelas, dan lainnya). Jangan mengulang galat itu.

**Tingkat 4: draf Overleaf teman**
- https://www.overleaf.com/project/6b03e798ad13f930d139ce1a
- Dipakai **hanya** untuk melihat templat, struktur, dan daftar penulis. Isinya bukan sumber pengetahuan. Klaim di dalamnya tidak boleh dipindahkan ke makalah tanpa verifikasi ke tingkat 1–2.

**Literatur:** sumber asli (PDF penerbit, PMC, arXiv, halaman DOI). `D:\Downloads\An_Attention-Based_Deep_Learning_Approach_for_Sleep_Stage_Classification_With_Single-Channel_EEG.pdf` sudah tersedia lokal.

**Arsip, dibaca hanya bila perlu:** `docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md`, `docs/catatan/CATATAN_PERUBAHAN_REF1.md`, `KOMENTAR_UNTUK_DOCS_TAB1.md`, `UPDATE_PRESENTASI_FASE1_E-J.md`.

**Cara membaca berkas besar dengan hemat token:**
- Proposal (3) berukuran 960 KB, tetapi teksnya hanya sekitar 50 KB; sisanya 18 gambar *base64*. UTS `.md` memuat 9 gambar *base64*. Buang baris yang mengandung `data:image` sebelum dibaca, lalu simpan versi teksnya di `paper/_ekstrak/`.
- Notebook berisi keluaran gambar PNG tertanam. Jangan membaca `.ipynb` mentah. Tulis skrip `paper/tools/nb_teks.py` yang mengekstrak sel markdown, kode, dan keluaran teks saja (abaikan `image/png`), lalu simpan hasilnya di `paper/_ekstrak/nbXX.md`.
- Baca `.xlsx` dengan `openpyxl` dari `.venv`.
- Baca CSV dengan pandas, bukan dengan menampilkan seluruh isi berulang kali.

---

## 5. Aturan tetap

### 5.1 Angka

- Setiap angka di makalah dan slide harus tercatat di `paper/fakta_angka.md` beserta sumbernya (berkas, baris atau kolom, atau sel notebook).
- Tabel makalah **dibangkitkan dengan skrip** dari CSV (`paper/tools/buat_tabel.py` → `paper/latex/tabel/*.tex`), bukan diketik ulang.
- Format Indonesia di semua tempat, termasuk tabel dan sumbu grafik:
  - koma desimal, titik ribuan (195.469; 78,0 ± 0,6; κ 0,774);
  - persen tanpa spasi (68,8%);
  - rentang dengan *en dash* (25–34 tahun).
- Nilai *p* ditulis tiga desimal, dan "*p* < 0,001" bila lebih kecil. Sebutkan jenis uji dan koreksinya. Kata "signifikan" hanya dipakai untuk hasil uji statistik.
- Bedakan dengan jelas MF1 gabungan (seluruh *epoch* uji, rerata ± simpangan baku atas 3 *seed*) dari selisih per subjek (rerata, IK *bootstrap* 95%, jumlah subjek yang lebih baik, uji Wilcoxon). Definisi pastinya diambil dari kode notebook, bukan diasumsikan.
- Bila angka di CATATAN_PRESENTASI berbeda dengan CSV, CSV yang benar. Catat perbedaannya.

### 5.2 Rujukan

- Tidak ada rujukan dari "ingatan". Setiap entri `refs.bib` wajib:
  1. DOI-nya diverifikasi lewat `https://api.crossref.org/works/<DOI>` atau `https://doi.org/<DOI>`;
  2. bagian yang dikutip dibaca dari sumber aslinya, minimal abstrak, dan untuk angka, tabel asalnya;
  3. diberi status di `paper/literatur/matriks_literatur.md`: [B] dibaca ulang dari sumber asli, [A] abstrak saja, [S] rujukan standar.
- Angka literatur dikutip lengkap dengan protokolnya (data, jumlah *fold*, masukan). Bila angka itu hasil uji ulang oleh penulis lain, sebutkan.
- Untuk Crossref dan situs lain, gunakan *User-Agent* generik. **Jangan** sertakan nama atau email pengguna dalam permintaan ke layanan luar.
- Target total 30–45 rujukan. Setiap rujukan baru harus melayani klaim tertentu di `peta_klaim.md`. Jangan menambah rujukan sekadar untuk memperpanjang daftar pustaka.

### 5.3 Klaim

- Gunakan kalimat klaim yang sudah terkalibrasi (Lampiran B). Klaim boleh dilemahkan, tetapi tidak boleh dikuatkan melebihi bukti.
- Dugaan mekanisme, misalnya "kesalahan REM → N2 di bawah temazepam berkaitan dengan *spindle*" atau "kebocoran lebih besar pada model besar karena hafalan", ditulis sebagai dugaan atau hipotesis yang belum diuji.
- Hasil negatif (*focal loss*, modalitas pada SC-20) dilaporkan apa adanya sebagai temuan.
- Kode internal proyek (K1–K9, nb01–nb08, "Fase 3", `ce_w`, nama berkas) **tidak muncul** di makalah atau slide. Sebut sesuatu menurut isinya, misalnya "eksperimen tanpa Bi-LSTM" atau "uji eksternal pada ST". Kode internal hanya boleh ada di berkas kerja `paper/`.

### 5.4 Bahasa

- Bahasa Indonesia ragam ilmiah sesuai EYD V dan KBBI. Kalimat utuh dan mengalir, satu gagasan pokok per paragraf, dan paragraf berisi 3–6 kalimat dengan kalimat topik yang jelas.
- Istilah teknis tetap berbahasa Inggris dan dicetak miring di setiap kemunculan (*epoch*, *pre-processing*, *data leakage*, *focal loss*, *early stopping*, *zero-shot*). Singkatan (CNN, EEG, MF1) dan nama model (AttnSleep, DeepSleepNet) tidak dimiringkan. Gunakan glosarium baku di Lampiran A secara konsisten.
- Hindari kata ganti orang pertama; gunakan "penelitian ini" atau konstruksi pasif yang wajar.
- **Frasa yang dilarang** karena klise atau terasa seperti tulisan AI:
  - "Di era …";
  - "Tidak dapat dipungkiri";
  - "memegang peranan penting/krusial";
  - "secara komprehensif";
  - "menariknya";
  - "perlu digarisbawahi";
  - "solusi inovatif";
  - "revolusioner";
  - "holistik";
  - "sinergi";
  - "sangat signifikan";
  - pembuka paragraf "Selain itu," atau "Lebih lanjut," yang berulang;
  - pemakaian tanda pisah panjang (—) yang berlebihan.
- Bentuk baku yang sering salah:
  - analisis (bukan analisa);
  - metode (bukan metoda);
  - risiko;
  - frekuensi;
  - praktik;
  - kualitas;
  - sistem;
  - objek;
  - teknik;
  - karakteristik;
  - daripada (bukan dari pada);
  - awalan *di-* disambung (dianalisis), kata depan *di* dipisah (di dalam).
- Makalah ditulis sebagai prosa. Daftar berbutir hanya dipakai bila memang lebih jelas, misalnya untuk kontribusi penelitian.

### 5.5 Lingkup kerja

- **Tidak ada** pelatihan model, penyetelan, atau eksperimen baru. Bila suatu klaim membutuhkan eksperimen tambahan, catat sebagai pekerjaan lanjutan dan beri tahu pengguna.
- **Boleh** menulis skrip di `paper/tools/` untuk ekstraksi, pembangkitan tabel dan gambar dari CSV atau `.npz`, serta audit. Jalankan dengan `.venv/Scripts/python`. Membaca `.npz` prediksi untuk menghitung ulang metrik atau menggambar ulang grafik diperbolehkan.
- Jangan mengubah notebook, `src/`, atau `results/`.

### 5.6 Peramban, kredensial, dan layanan luar

- Sebelum memakai Chrome, muat skill `claude-in-chrome`, lalu muat alat Chrome dalam **satu** panggilan ToolSearch.
- Pengguna mengizinkan penggunaan kredensial untuk Overleaf dan akses jurnal. Gunakan sesi login yang sudah ada di Chrome. Bila perlu login atau verifikasi dua langkah, minta pengguna yang melakukannya. Jangan menyimpan kata sandi di berkas mana pun.
- Jangan mengubah pengaturan berbagi Overleaf atau Canva, jangan mengirim apa pun ke pihak lain, dan jangan menghapus proyek atau desain.
- Draf teman di Overleaf **boleh ditimpa** (izin pengguna, 3 Desember 2026), dengan syarat cadangannya diunduh lebih dulu (Tahap 0).

### 5.7 Git

- Bekerja di *branch* `paper/final-report`, tetapi **tanyakan dulu** sebelum membuat *branch* atau *commit*.
- Pesan *commit* dalam bahasa Inggris, gaya *Conventional Commits*, tanpa baris atribusi Claude atau *Co-Authored-By*.
- Tambahkan `paper/_ekstrak/`, `paper/overleaf/*.zip`, dan berkas antara LaTeX (`*.aux`, `*.log`, `*.bbl`, `*.blg`, `*.fls`, `*.fdb_latexmk`, `*.out`, `*.synctex.gz`) ke `.gitignore`.

### 5.8 Hemat token

- Ringkasan bacaan disimpan di berkas, lalu dirujuk. Jangan membaca ulang sumber panjang dalam satu sesi.
- Gunakan *subagent* untuk pekerjaan yang dapat dipisah dan hanya butuh kesimpulan: membaca satu makalah dan mengisi catatan baca, atau penelaahan independen di Tahap 4. Berikan *subagent* jalur berkas dan format keluaran yang jelas.
- Tangkapan layar peramban mahal. Untuk membaca halaman, utamakan `get_page_text` atau `read_page`.

---

## 6. Struktur keluaran

```
paper/
├── STATUS.md                    titik simpan lintas sesi (format: Lampiran D)
├── fakta_angka.md               satu-satunya sumber angka, ditelusuri ke CSV/notebook
├── keputusan_penulisan.md       judul, penulis, peran, gaya, keputusan pengguna
├── literatur/
│   ├── matriks_literatur.md     semua rujukan: status, protokol, angka, klaim yang dilayani
│   └── catatan_baca/<kunci>.md  ringkasan per makalah dan lokasi kutipan (halaman/tabel)
├── kerangka/
│   ├── kerangka.md              kerangka bagian, target kata, gambar dan tabel
│   └── peta_klaim.md            setiap klaim → bukti (fakta_angka ID / rujukan / gambar)
├── latex/
│   ├── main.tex
│   ├── refs.bib
│   ├── bagian/                  00_abstrak.tex … 08_pernyataan.tex
│   ├── tabel/                   dibangkitkan skrip
│   └── gambar/                  PDF vektor
├── tools/                       nb_teks.py, buat_tabel.py, buat_gambar.py, audit_angka.py, audit_sitasi.py
├── review/                      temuan penelaah dan tindak lanjutnya
├── overleaf/                    cadangan draf teman dan catatan koreksi
├── slides/                      alur, isi slide, naskah pembicara, tanya-jawab, aset/
└── _ekstrak/                    teks sumber tanpa gambar (diabaikan git)
```

---

## 7. Tahapan

### Tahap 0: Orientasi dan fondasi (perkiraan 120–180 ribu token)

**Tujuan:** memahami seluruh proyek dari sumbernya, menetapkan sumber angka tunggal, dan mengenali templat Overleaf.

1. Buat folder `paper/` dan `STATUS.md`.
2. Baca CATATAN_PRESENTASI_MENYELURUH secara utuh, lalu KEPUTUSAN_DESAIN dan README bagian 1, 7, dan 8.
3. Ekstrak teks notebook 01–08 (`nb_teks.py`). Baca bagian hasil dan kesimpulannya, dan baca kode hanya pada bagian yang menentukan definisi metrik, protokol, atau arsitektur.
4. Bangun `fakta_angka.md` dari seluruh CSV `results/tables/`. Kelompokkan per topik: data, *pre-processing*, *baseline*, CNN SC-20, CNN SC-78, ablasi, kebocoran, ST, literatur. Hitung juga dari `*_runs.csv` dan manifes:
   - jumlah model yang dilatih;
   - jumlah *fold* dan *seed*;
   - total *epoch* per himpunan data.
   Angka-angka ini dipakai untuk tabel skala eksperimen.
5. Cocokkan angka di Lampiran B dan di Bab 11 CATATAN dengan `fakta_angka.md`. Catat setiap perbedaan.
6. Ekstrak dan baca proposal (tanpa gambar), xlsx (3), dan UTS. Catat daftar literatur lengkapnya ke draf `matriks_literatur.md` beserta status awal dari CATATAN 14.4.
7. Buka Overleaf lewat Chrome:
   - unduh cadangan sumber (Menu → *Download* → *Source*) ke `paper/overleaf/draf_teman_2026-12-03.zip`;
   - catat kelas dokumen, paket, struktur bagian, dan daftar penulis;
   - catat klaim draf yang bertentangan dengan sumber tingkat 1–2 di `paper/overleaf/catatan_koreksi_draf_teman.md`, sebagai bahan diskusi dengan teman, bukan untuk disalin.
8. Usulkan di `keputusan_penulisan.md`:
   - **Format:** standar bawaan `IEEEtran` dua kolom, A4, 10 pt, dengan `babel` bahasa Indonesia. Format ini lazim di literatur *sleep staging* (IEEE TNSRE). Target 8–10 halaman isi ditambah daftar pustaka, kira-kira 6.000–7.000 kata, 6–8 gambar, dan 5–7 tabel. Bila draf teman memakai templat lain yang jelas disepakati kelompok, ajukan sebagai alternatif.
   - **Judul:** dua atau tiga calon. Contoh: "Klasifikasi Tahap Tidur Otomatis dengan CNN Multi-Cabang dan Bi-LSTM Multimodal: Evaluasi Terkontrol dan Uji Eksternal *Zero-Shot* pada Sleep-EDF Expanded".

**⏸1. Tanyakan ke pengguna:**
- pilihan judul dan format;
- ringkasan perbedaan angka yang ditemukan.

Hal berikut **sudah diputuskan** dan tidak perlu ditanyakan ulang:
- nama, NIM, dan urutan penulis (kepala prompt);
- kode mata kuliah (IF542-F) *Deep Learning*;
- nama dosen pengampu (kepala prompt), dicantumkan di slide judul dan, bila format makalah memuatnya, di halaman judul atau ucapan terima kasih;
- **tidak ada** pernyataan penggunaan alat AI;
- peran anggota diberikan di Tahap 7.

Afiliasi semua penulis: Program Studi Informatika, Universitas Multimedia Nusantara.

### Tahap 1: Literatur (perkiraan 150–250 ribu token)

**Tujuan:** daftar rujukan yang lengkap, mutakhir, dan seluruhnya terverifikasi.

1. **Naikkan status rujukan lama.** Rujukan berstatus [K] atau [A] di CATATAN 14.4 dibaca ulang dari sumber aslinya, antara lain SeqSleepNet, TinySleepNet, SalientSleepNet, STQS, EEGSNet (Li dkk. 2022), CoSleepNet, Satapathy dkk. 2024, TSEDSleepNet, Zhu dkk. 2025, Liu dkk. 2024, van Sweden dkk. 1990, Mourtazaev dkk. 1995, dan Plante dkk. 2016. Isi `catatan_baca/<kunci>.md` untuk masing-masing. Rujukan yang tidak bisa diverifikasi dikeluarkan atau tetap ditandai [A], dan tidak dipakai untuk angka.
2. **Cari literatur baru**, 8–12 rujukan, terbitan 2021–2026 bila ada. Pakai WebSearch atau skill `deep-research` untuk topik:
   - (a) model mutakhir pada Sleep-EDF-78 dengan validasi per subjek, misalnya keluarga XSleepNet, SleepTransformer, L-SeqSleepNet, dan U-Sleep, serta karya 2023–2026 yang relevan;
   - (b) generalisasi lintas dataset dan pergeseran domain pada *sleep staging*;
   - (c) variabilitas antarpakar;
   - (d) efek benzodiazepin atau temazepam pada arsitektur tidur dan *spindle*;
   - (e) kebocoran data dan reprodusibilitas dalam ML, misalnya Kapoor & Narayanan 2023;
   - (f) statistik untuk membandingkan *classifier*, misalnya Demšar 2006.
   Nama-nama di atas adalah **kandidat yang wajib diverifikasi**, bukan fakta. Utamakan sumber *peer-reviewed*. Pratinjau (*preprint*) boleh dipakai bila ditandai.
3. Untuk jurnal berbayar, coba versi akses terbuka lebih dulu (PMC, arXiv, repositori penulis). Bila tidak ada, buka lewat Chrome dengan sesi institusi pengguna. Bila tetap tidak bisa diakses, tandai [A].
4. Bangun `latex/refs.bib` (kunci `penulisTahunKata`, misalnya `eldele2021attention`). Jalankan `audit_sitasi.py` untuk memeriksa DOI lewat Crossref, kecocokan judul dan tahun, serta entri ganda.
5. Lengkapi `matriks_literatur.md` dengan kolom: data dan protokol, masukan, arsitektur, penanganan ketimpangan, validasi, hasil (MF1/κ/F1-N1), status, dan klaim di makalah yang dilayani.

**⏸2.** Sajikan ringkasan rujukan baru beserta alasan masing-masing, rujukan yang dikeluarkan, dan koreksi atas dokumen kelompok. Tunggu persetujuan.

### Tahap 2: Kerangka dan peta klaim (perkiraan 30–40 ribu token)

**Tujuan:** menyepakati isi makalah sebelum menulis prosa.

1. Tulis `kerangka.md` mengikuti spesifikasi di bagian 8. Setiap subbagian memuat poin isi, target kata, serta gambar dan tabel yang dipakai.
2. Tulis `peta_klaim.md` dalam bentuk tabel: klaim | bagian | bukti (ID fakta_angka, kunci rujukan, gambar atau tabel) | kekuatan klaim (terbukti / konsisten tetapi belum bermakna / dugaan).
3. Rancang daftar gambar dan tabel final beserta sumber datanya.

**⏸3.** Tunggu persetujuan kerangka dan peta klaim.

### Tahap 3: Penulisan LaTeX, tabel, dan gambar (perkiraan 150–200 ribu token)

**Tujuan:** naskah lengkap yang dapat dikompilasi.

1. **Siapkan `main.tex`:**
   - kelas `IEEEtran`, atau format yang disepakati pada ⏸1;
   - `babel` (indonesian), `siunitx` (`output-decimal-marker={,}`, `group-separator={.}`), `icomma`, `booktabs`, `graphicx`, `amsmath`, `cleveref`, `hyperref`;
   - bibliografi `IEEEtran.bst`.
2. **Tabel:** jalankan `buat_tabel.py` dari CSV. Angka diformat Indonesia, nilai terbaik dicetak tebal hanya bila perbandingannya setara.
3. **Gambar:** jalankan `buat_gambar.py` dari CSV dan `.npz`.
   - Gaya seragam: *font* serif seperti Times, 8–9 pt pada lebar satu kolom (3,5 inci) atau dua kolom (7,16 inci), palet ramah buta warna, dan label serta sumbu dalam bahasa Indonesia dengan koma desimal (pakai `FuncFormatter`).
   - Simpan sebagai PDF vektor untuk makalah, dan PNG 300 dpi dengan *font* lebih besar untuk slide.
   - Diagram *pipeline* dan arsitektur digambar baru dengan TikZ, atau dengan matplotlib bila konversinya ke PNG untuk slide lebih mudah.
4. **Tulis bagian demi bagian** sesuai kerangka. Urutan yang dianjurkan:
   1. Metode;
   2. Hasil;
   3. Diskusi;
   4. Pendahuluan;
   5. Tinjauan Pustaka;
   6. Kesimpulan;
   7. Abstrak.
   Setelah setiap bagian selesai, perbarui STATUS.
5. Kompilasi dengan `latexmk -pdf` (TeX Live 2026 tersedia lokal). Perbaiki semua rujukan atau sitasi yang tak terdefinisi, lalu periksa *overfull hbox* yang terlihat.

**⏸4.** Laporkan jumlah halaman dan kata per bagian. Pengguna membaca draf pertama (PDF di `paper/latex/main.pdf`).

### Tahap 4: Gerbang mutu (perkiraan 80–120 ribu token)

**Tujuan:** naskah yang benar angkanya, sah rujukannya, rapi bahasanya, dan tahan kritik penelaah.

1. **Audit angka** (`audit_angka.py`): ekstrak semua bilangan dari `.tex`, termasuk tabel yang dibangkitkan, lalu cocokkan dengan `fakta_angka.md`. Bilangan yang tidak cocok ditinjau satu per satu. Tahun, nomor bagian, dan nomor rujukan dikecualikan.
2. **Audit sitasi** (`audit_sitasi.py`): periksa bahwa setiap `\cite` ada di `refs.bib`, setiap entri dipakai, setiap DOI valid, dan setiap rujukan yang memberi angka berstatus [B].
3. **Penelaahan independen dengan tiga *subagent*** yang dijalankan paralel. Masing-masing hanya menerima PDF atau `.tex`, `fakta_angka.md`, dan instruksinya, lalu menulis temuan ke `paper/review/`:
   - **R1, metodologi dan statistik:** validitas protokol, kesesuaian uji, ancaman validitas yang belum dibahas, dan klaim yang melampaui bukti.
   - **R2, kebenaran isi:** setiap klaim dan angka dicocokkan dengan `fakta_angka.md` dan catatan baca, termasuk definisi metrik yang konsisten.
   - **R3, bahasa dan keterbacaan:** EYD V, konsistensi istilah (Lampiran A), frasa terlarang, dan keterbacaan bagi pembaca yang paham dasar ML tetapi tidak ikut proyek.
4. Pilah setiap temuan (diperbaiki, ditolak dengan alasan, atau ditunda) di `review/tindak_lanjut.md`, lalu perbaiki naskah.
5. **Penilaian mandiri terhadap rubrik:** apakah kompleksitas tampak jelas dalam dua halaman pertama dan di tabel skala eksperimen, dan apakah pernyataan kontribusi lengkap.
6. Baca naskah final sekali utuh dari awal sampai akhir, khusus untuk alur dan transisi antarbagian.

### Tahap 5: Sinkronisasi ke Overleaf (perkiraan 20–40 ribu token)

1. Pastikan cadangan draf teman dari Tahap 0 sudah ada.
2. Ganti isi proyek Overleaf dengan `main.tex`, `bagian/`, `tabel/`, `gambar/`, dan `refs.bib`. Gunakan unggah berkas (`file_upload`), lalu hapus berkas lama yang tidak terpakai **di dalam proyek itu saja**.
3. Atur *main document* dan kompilator (pdfLaTeX), lalu kompilasi. Bandingkan jumlah halaman dan tampilan dengan hasil kompilasi lokal.
4. Catat waktu sinkronisasi di STATUS. Sumber kebenaran tetap `paper/latex/`. Bila nanti ada suntingan langsung di Overleaf, unduh lalu gabungkan secara sadar.

### Tahap 6: Presentasi (perkiraan 60–100 ribu token)

**Tujuan:** presentasi 13 menit (rentang 10–15) untuk 3 presenter, dengan slide cadangan untuk tanya-jawab.

1. Tulis `slides/alur.md` (alur cerita) dan `slides/isi_slide.md` mengikuti spesifikasi di bagian 9. Setiap slide berisi satu pesan: judul berupa kalimat pernyataan, satu visual utama, dan teks minimal.
2. Tulis `slides/naskah_pembicara.md`: naskah per slide sekitar 110–130 kata per menit, dengan tanda waktu kumulatif dan kalimat transisi antarpresenter.
3. Tulis `slides/tanya_jawab.md`: kembangkan Bab 13 CATATAN menjadi 15–20 pertanyaan yang mungkin muncul, masing-masing dengan jawaban 2–4 kalimat, penjawab yang ditunjuk, dan slide cadangan pendukungnya.
4. Siapkan aset di `slides/aset/`: grafik versi slide, diagram, dan angka besar untuk slide kunci.

**⏸5.** Tunggu persetujuan alur dan isi slide. **Templat atau *brand kit* Canva akan diberikan pengguna.** Bila belum ada, tanyakan di titik ini.

5. **Canva:**
   - muat alat Canva lewat ToolSearch dan baca `help` lebih dulu;
   - gunakan templat atau *brand kit* dari pengguna (`resolve-shortlink`, `create-design-from-brand-template`, atau `copy-design`); bila pengguna memutuskan tanpa templat, gunakan `create-design` jenis presentasi;
   - unggah aset (periksa alat unggah yang mendukung berkas lokal), isi teks dan catatan pembicara, lalu verifikasi dengan `read-design`;
   - ekspor PDF dan PPTX ke `paper/slides/`.
6. Laporkan tautan desain beserta daftar penyelesaian manual yang tersisa, misalnya penyesuaian tata letak atau animasi.

### Tahap 7: Penutupan

1. **Tanyakan peran tiap anggota**, lalu lakukan tiga hal:
   - isi pernyataan kontribusi penulis (gaya CRediT) dan kompilasi ulang;
   - sinkronkan ulang ke Overleaf;
   - ganti penanda P1–P3 di slide, naskah pembicara, dan tanya-jawab dengan nama presenter, baik di Canva maupun di `paper/slides/`.
2. Jalankan daftar periksa akhir (bagian 10).
3. Ringkas hasil akhir di STATUS: berkas, tautan Overleaf, tautan Canva, dan hal yang masih terbuka.
4. Tanyakan ke pengguna soal *commit* di *branch* `paper/final-report`.

---

## 8. Spesifikasi makalah

Target kata bersifat panduan (±15%).

| Bagian | Isi pokok | Kata |
|---|---|---|
| **Abstrak** (ID) dan ***Abstract*** (EN) | Masalah, data, metode, hasil utama dengan angka, temuan kunci (konteks waktu, kebocoran, ST), kesimpulan; 4–6 kata kunci | 200–250 masing-masing |
| **1. Pendahuluan** | Beban penilaian manual dan plafon antarpakar; kemajuan DL; empat celah (modalitas, ketimpangan N1, arsitektur dan konteks, validasi dan kebocoran) serta celah generalisasi ke obat; P1–P4; kontribusi (daftar 3–4 butir); peta makalah | 700–900 |
| **2. Tinjauan Pustaka** | Model kanal tunggal (CNN/RNN); *attention*; multimodal; penanganan ketimpangan; validasi dan kebocoran; generalisasi lintas data dan obat; tabel ringkas literatur; posisi penelitian ini | 700–900 |
| **3. Metode** | 3.1 Data (tabel himpunan data); 3.2 *Pre-processing* (*trimming* ±30 menit, pemetaan R&K → AASM, *filtering*, *envelope* EMG, normalisasi per malam, pemeriksaan mutu; diagram *pipeline*); 3.3 *Baseline* GBDT; 3.4 Arsitektur (diagram, parameter); 3.5 Pelatihan; 3.6 Protokol evaluasi (*GroupKFold* per subjek, metrik, *bootstrap*, Wilcoxon, Holm); 3.7 Desain ablasi dan eksperimen kebocoran; 3.8 Uji eksternal ST | 1.800–2.200 |
| **4. Hasil** | 4.1 Hasil utama SC-20 dan SC-78 vs *baseline* (gabungan dan per subjek); 4.2 Kinerja per kelas dan konfusi; 4.3 Ablasi; 4.4 Kebocoran; 4.5 Uji eksternal ST (semua sinyal vs EEG saja, plasebo vs temazepam, perbandingan seusia); 4.6 Perbandingan dengan literatur; tabel skala eksperimen | 1.500–1.800 |
| **5. Diskusi** | Jawaban P1–P4; mengapa konteks waktu dominan; mengapa *focal loss* tidak membantu; besarnya kebocoran dan implikasinya untuk membaca literatur; bias REM → N2 di bawah temazepam dan implikasinya untuk studi obat; keterbatasan dan ancaman validitas | 900–1.200 |
| **6. Kesimpulan** | Jawaban ringkas dan pekerjaan lanjutan | 250–350 |
| **Pernyataan** | Kontribusi penulis (gaya CRediT, diisi di Tahap 7); ketersediaan data (PhysioNet, ODC-By 1.0) dan kode; **tanpa** pernyataan alat AI (keputusan pengguna) | 100–200 |
| **Daftar Pustaka** | IEEE bernomor, 30–45 rujukan | – |

**Gambar yang dianjurkan:**
1. diagram *pipeline* dari data ke evaluasi;
2. diagram arsitektur;
3. distribusi kelas sebelum dan sesudah *trimming*;
4. matriks konfusi SC-78 (CNN dan GBDT berdampingan, dinormalisasi per baris);
5. MF1 per subjek CNN vs GBDT di SC-78 (plot berpasangan);
6. ablasi berupa *forest plot* selisih per subjek dengan IK 95% dan tanda bermakna setelah Holm;
7. ST: perubahan sensitivitas per kelas plasebo vs temazepam;
8. opsional: contoh hipnogram (pakar vs model, dengan dan tanpa Bi-LSTM).

**Tabel yang dianjurkan:**
1. himpunan data;
2. hasil utama (ACC, MF1, κ, F1 per kelas);
3. ablasi (Δ, IK, *p*, *p* Holm);
4. kebocoran;
5. ST;
6. literatur SC-78;
7. skala eksperimen;
8. hiperparameter (boleh di lampiran).

---

## 9. Spesifikasi presentasi

Durasi target 13 menit, sekitar 4–4,5 menit per presenter. Nama presenter ditetapkan di Tahap 7. Sampai saat itu gunakan P1, P2, dan P3.

| # | Judul (kalimat pesan) | Visual | Presenter |
|---|---|---|---|
| 1 | Judul, tim, mata kuliah, dosen pengampu | – | P1 |
| 2 | Menilai tahap tidur secara manual itu mahal, dan pakar pun hanya sepakat sekitar 83% | Ikon PSG, angka antarpakar | P1 |
| 3 | Satu basis data publik, tiga kelompok subjek, dan tiga sinyal | Skema SC-20/SC-78/ST, contoh sinyal | P1 |
| 4 | Empat pertanyaan yang belum dijawab literatur | Daftar P1–P4 | P1 |
| 5 | Dari rekaman 22 jam ke *epoch* 30 detik yang bersih | Diagram *pipeline*, distribusi kelas | P1 |
| 6 | Model: CNN multi-cabang untuk setiap sinyal, Bi-LSTM untuk konteks lima menit ke depan dan ke belakang | Diagram arsitektur, *baseline* sebagai pembanding | P2 |
| 7 | Semua hasil dinilai per subjek, tanpa kebocoran | Skema *GroupKFold*, statistik | P2 |
| 8 | Skala eksperimen | Angka besar: subjek, *epoch*, model dilatih, uji statistik | P2 |
| 9 | Di 78 subjek, model unggul pada 48 subjek | Plot per subjek, MF1/κ | P2 |
| 10 | Setara dengan model terbitan, dan F1-N1 termasuk yang tertinggi | Tabel literatur ringkas | P2 |
| 11 | Hanya konteks waktu yang terbukti; *focal loss* tidak membantu | *Forest plot* ablasi | P3 |
| 12 | Pembagian acak menambah 10 poin palsu | Batang bocor vs per subjek | P3 |
| 13 | Tanpa penyetelan, model bertahan di data eksternal | Hasil ST, semua sinyal vs EEG saja | P3 |
| 14 | Di bawah temazepam, REM lebih sering terbaca N2 | Perubahan sensitivitas per kelas | P3 |
| 15 | Kesimpulan, keterbatasan, dan langkah berikutnya | Tiga butir | P3 |
| 16 | Terima kasih dan tanya-jawab | – | semua |
| C1–C7 | Cadangan: hiperparameter, matriks konfusi, F1 per kelas, 2×2 *loss*, hipnogram, kegagalan per subjek, daftar rujukan | – | sesuai topik |

Judul slide di atas adalah usulan awal. Angkanya wajib dicocokkan dengan `fakta_angka.md`; misalnya "83%" harus mengikuti angka Rosenberg & Van Hout yang terverifikasi.

---

## 10. Daftar periksa akhir

- [ ] Semua angka di makalah dan slide lolos `audit_angka.py`.
- [ ] Semua rujukan lolos `audit_sitasi.py`, dan rujukan pemberi angka berstatus [B].
- [ ] Tidak ada kode internal (K1–K9, nbXX, Fase N) di makalah dan slide.
- [ ] Istilah konsisten dengan Lampiran A, dan tidak ada frasa terlarang (cari otomatis).
- [ ] Klaim sesuai Lampiran B; dugaan ditandai sebagai dugaan.
- [ ] Hasil negatif dan keterbatasan dilaporkan.
- [ ] Kompilasi lokal dan Overleaf bersih dengan jumlah halaman yang sama.
- [ ] Pernyataan kontribusi penulis memakai data dari pengguna, bukan karangan.
- [ ] Slide 16:9, terbaca dari belakang ruangan (teks ≥ 20 pt), durasi naskah 12–14 menit.
- [ ] Tanya-jawab memiliki penjawab yang ditunjuk.
- [ ] STATUS final diperbarui; *commit* hanya setelah pengguna setuju.

---

## Lampiran A: Glosarium baku

| Pakai | Makna dan catatan |
|---|---|
| *epoch* | Potongan sinyal 30 detik. **Jangan** dipakai untuk satu kali lewat data latih. |
| putaran latih | Satu kali lewat seluruh data latih (*training epoch*); definisikan sekali di Metode. |
| Macro-F1 (MF1) | Rerata F1 lima kelas, dalam persen. |
| Cohen's κ (κ) | Kesepakatan yang dikoreksi peluang. |
| *cross-entropy* (CE), *focal loss* | Fungsi *loss*; γ untuk parameter fokus. |
| CNN multi-cabang | *Multi-branch* 1D-CNN; satu cabang per sinyal. |
| Bi-LSTM | *Bidirectional* LSTM; pemodel konteks antar-*epoch*. |
| *baseline* GBDT | *Gradient boosting* dengan fitur buatan tangan. |
| validasi silang per subjek | *Subject-wise cross-validation*; semua rekaman satu subjek berada di satu sisi pembagian. |
| kebocoran data (*data leakage*) | Informasi data uji masuk ke pelatihan. |
| uji *zero-shot* | Diuji pada data baru tanpa pelatihan atau penyetelan pada data itu. |
| *trimming* | Pemotongan rekaman menjadi ±30 menit di sekitar periode tidur. |
| *envelope* EMG | Amplitudo otot yang dihaluskan, satu nilai per detik. |
| hipnogram | Urutan tahap tidur sepanjang malam. |
| ablasi | Melepas atau mengganti satu komponen untuk mengukur kontribusinya. |
| *seed* | Nilai awal acak; setiap konfigurasi dijalankan dengan 3 *seed*. |
| penghentian dini (*early stopping*) | Menghentikan pelatihan saat MF1 validasi tidak lagi membaik. |
| IK 95% | Interval kepercayaan 95% (*bootstrap*). |
| koreksi Holm | Penyesuaian *p* untuk perbandingan majemuk. |
| SC, ST | Sleep Cassette dan Sleep Telemetry; definisikan saat pertama muncul. |

## Lampiran B: Kalimat klaim terkalibrasi

Angka berikut disalin dari CSV pada 3 Desember 2026. Verifikasi ulang tetap wajib dilakukan di Tahap 0.

1. **SC-78, CNN vs *baseline*:** MF1 78,0 ± 0,6 vs 76,5; κ 0,774 vs 0,739.
   - Per subjek, selisih rerata +1,06 poin, IK 95% [−0,26; 2,29]. Model lebih baik pada 48 dari 78 subjek (Wilcoxon *p* = 0,005).
   - **Kalimat:** "Model lebih baik pada sebagian besar subjek dan perbedaannya bermakna menurut uji peringkat bertanda Wilcoxon, tetapi interval kepercayaan rerata selisih masih mencakup nol karena beberapa subjek mengalami kegagalan besar."
2. **SC-20, CNN vs *baseline*:** +0,64 poin, lebih baik pada 12 dari 20 subjek, *p* = 0,475.
   - **Kalimat:** "tidak berbeda bermakna".
3. **Ablasi, konteks waktu:** tanpa Bi-LSTM −2,34 poin [−3,43; −1,37]; hanya 3 dari 20 subjek yang lebih baik tanpa Bi-LSTM; *p* Holm < 0,001.
   - **Kalimat:** "satu-satunya komponen yang terbukti berkontribusi". Panjang jendela 10 dan 30 *epoch* tidak berbeda dari 20 (selisih sekitar 0), sehingga lima menit konteks sudah cukup.
4. **Ablasi, modalitas pada SC-20:** EEG Fpz-Cz saja −1,75 poin (*p* = 0,044 sebelum koreksi; *p* Holm = 0,352).
   - **Kalimat:** "tidak bermakna setelah koreksi Holm". Tambahan sinyal memberi kenaikan kecil per langkah.
5. **Ablasi, *loss*:** *focal loss* vs CE −0,07 poin (*p* = 0,927).
   - Desain 2×2: efek γ = 2 −0,44 [−1,02; 0,13], *p* = 0,231; efek bobot kelas +0,37, *p* = 0,756; tidak ada interaksi.
   - **Kalimat:** "*focal loss* tidak lebih baik daripada CE; bobot kelas hanya menukar sensitivitas dengan *precision*".
6. **Kebocoran (SC-20):** pembagian acak per *epoch* menaikkan MF1 CNN dari 80,4 menjadi 90,6 (+10,2 poin; satu *seed*) dan MF1 GBDT dari 79,2 menjadi 86,2 (+7,0 poin). F1-N1 CNN melonjak dari 54,2 ke 75,4. Kenaikan ini semu. Sebutkan bahwa angka CNN berasal dari satu *seed*.
7. **ST *zero-shot*:** CNN MF1 79,0 ± 0,5, κ 0,761. Pada kelompok umur yang sama, hasilnya setara dengan SC: usia 18–39 tahun MF1 80,4 di ST dan 80,4 di SC-78 (`08_st_age_groups.csv`). Subjek ST lebih muda, sehingga perbandingan tanpa kontrol umur menyesatkan.
   - Semua sinyal vs EEG saja: +3,17 [1,92; 4,45], 20 dari 22 subjek, *p* Holm < 0,001.
   - CNN vs GBDT: +1,91 [0,41; 3,68], 14 dari 22 subjek, *p* = 0,036, *p* Holm = 0,144. **Kalimat:** "tidak bermakna setelah koreksi".
8. **Temazepam vs plasebo (CNN):** MF1 +2,33 poin, *p* Holm = 0,529, tidak berbeda bermakna. Pola kesalahannya bergeser:
   - F1-REM 90,0 → 85,1 dan F1-N3 77,1 → 84,4;
   - sensitivitas REM sekitar 85% → 77% (dari notebook uji eksternal; verifikasi);
   - menurut pakar, porsi REM hampir tidak berubah di bawah temazepam (+0,3 poin), tetapi model melaporkan penurunan (−1,5 poin), dan porsi N2 menurut model naik +5,9 poin dibandingkan +3,9 poin menurut pakar (`08_st_stage_mix.csv`).
   - **Kalimat:** "akurasi keseluruhan tidak turun, tetapi model cenderung membaca REM sebagai N2 di bawah temazepam, sehingga berisiko bias bila dipakai untuk mengukur efek obat pada REM". Mekanisme lewat *spindle* ditulis sebagai dugaan.
9. **Literatur:** model ini setara dengan model terbitan pada protokol per subjek, tidak jelas unggul. Selisih antarstudi di bawah sekitar 2 poin tidak dapat ditafsirkan karena jumlah *fold*, masukan, dan penerapan ulangnya berbeda.

## Lampiran C: Pemeriksaan bahasa cepat

- Cari otomatis frasa terlarang (5.4) dan bentuk tidak baku: analisa, metoda, resiko, praktek, dari pada, sistim, obyek, frekwensi.
- Pastikan semua istilah asing miring. Buat daftar istilah dari Lampiran A, lalu cari kemunculan yang tidak dibungkus `\emph{}` atau `\textit{}`.
- Pastikan pemisah desimal pada semua angka adalah koma, termasuk di tabel dan sumbu grafik.
- Untuk setiap paragraf, periksa apakah kalimat topiknya jelas dan apakah paragraf itu hanya berisi satu gagasan pokok.
- Sebutan gambar, tabel, dan bagian konsisten: "Gambar 3", "Tabel 2", dan "Bagian 4.3".

## Lampiran D: Format `paper/STATUS.md`

```markdown
# STATUS makalah dan presentasi
Diperbarui: <tanggal, jam>

## Posisi
Tahap aktif: <n, nama> | Langkah terakhir selesai: <n.m>
Titik tinjau berikutnya: <⏸n> | Menunggu pengguna: <ya/tidak, apa>

## Keputusan pengguna
- <tanggal>: <keputusan>

## Berkas keluaran
- <jalur>: <isi, status>

## Masalah terbuka dan perbedaan angka
- <masalah>: <sumber A vs sumber B, tindakan>

## Langkah berikutnya
1. ...
```

---

## 11. Revisi R1: struktur sesuai arahan dosen (4 Desember 2026)

**Pemicu:** dosen menuliskan struktur makalah di papan tulis. *Intro* berisi Latar Belakang, Rumusan Masalah, dan Tujuan. *Method* berisi penjabaran metode. Lalu *Result*, dan *Discussion* yang berisi kemungkinan penyebab. Alur Latar Belakang yang diminta: kompilasi masalah → risiko → solusi → kompilasi solusi → perbandingan → metode kita → harapan kontribusi.

**Keputusan pengguna (4 Desember 2026), mengesampingkan bagian 2 dan 8 bila bertentangan:**
- Struktur makalah: 1 Pendahuluan (1.1 Latar Belakang, 1.2 Rumusan Masalah, 1.3 Tujuan), 2 Metode, 3 Hasil, 4 Diskusi, dan 5 Kesimpulan.
- Tinjauan Pustaka dilebur ke 1.1 sebagai langkah "kompilasi solusi" dan "perbandingan".
- Kesimpulan dipertahankan.
- Ketersediaan Data dan Kode dihapus, begitu pula Ucapan Terima Kasih. Pernyataan kontribusi penulis (CRediT) tidak dibuat; kolaborasi ditunjukkan lewat pembagian presenter.
- Ditambahkan paragraf risiko, subbab Tujuan, persamaan metrik dan *loss*, serta subbab Diskusi "Kegagalan per Subjek dan Pengaruh Usia" yang berisi kemungkinan penyebab.
- Slide ikut disesuaikan dengan struktur yang sama.

**Tahapan revisi** (aturan bagian 5 tetap berlaku penuh):

| Tahap | Isi | Titik tinjau |
|---|---|---|
| R1 | `kerangka.md` (Revisi R1) dan `peta_klaim.md` (K-66–K-80); fakta baru E-30–E-35 dari `tools/analisis_kegagalan.py`; catatan baca Phan & Mikkelsen dilengkapi; mourtazaev1995age dipulihkan | ⏸R1: persetujuan kerangka |
| R2 | Penulisan LaTeX, dengan urutan: Diskusi 4.2 → Pendahuluan 1.1–1.3 (Tinjauan dilebur; `02_tinjauan.tex` dihapus dari `main.tex`) → persamaan Metode → Kesimpulan → hapus `07_pernyataan.tex` → rujukan silang. Lalu kompilasi `latexmk` | – |
| R3 | Gerbang mutu: `audit_angka.py`, `audit_sitasi.py`, `cek_naskah.py`; penelaahan R1–R3 dipusatkan pada bagian yang berubah; tindak lanjut di `review/tindak_lanjut.md` | ⏸R2: pengguna membaca PDF |
| R4 | Sinkronisasi Overleaf (sama seperti Tahap 5) | – |
| R5 | Slide v3: penanda bab mengikuti 1–5. Pendahuluan ditambah slide risiko dan solusi yang ada beserta celahnya, serta slide kontribusi. Bagian Diskusi baru berisi kemungkinan penyebab. Naskah pembicara dan tanya-jawab ikut diperbarui; ekspor PDF/PPTX | ⏸R3: pratinjau slide sebelum disimpan |
| R6 | STATUS, daftar periksa bagian 10 (butir kontribusi penulis tidak berlaku lagi), lalu tanya soal *commit* | – |
