# Automated Sleep Stage Classification using Multimodal Hybrid Deep Learning

Proyek akhir *Deep Learning* (Informatika, Universitas Multimedia Nusantara) untuk mengklasifikasikan lima tahap tidur AASM (Wake, N1, N2, N3, REM) dari sinyal polisomnografi pada dataset PhysioNet Sleep-EDF Expanded. Model yang diusulkan adalah Multi-Branch 1D-CNN (cabang EEG, EOG, EMG) yang digabung dengan 2-layer Bi-LSTM dan dilatih dengan Focal Loss. Evaluasi memakai *subject-wise* GroupKFold dengan metrik Macro-F1 dan Cohen's Kappa.

## Status saat ini

| Tahap | Status | Keterangan |
|---|---|---|
| Fase 0. Lingkungan dan struktur proyek | Selesai | Struktur folder, dependensi, panduan setup |
| EDA (`notebooks/01_eda.ipynb`) | Selesai | Profil dataset, rata-rata waktu per tahap, visualisasi kondisi data |
| Fase 1. Pre-processing (`notebooks/02_preprocessing.ipynb`) | Selesai | Bagian A sampai J: label per epoch, *trimming*, penyaringan, penanganan EMG, normalisasi, pemeriksaan mutu, dan cache 153 rekaman di `data/processed/sc/` |
| Fase 2. Baseline klasik (`notebooks/03_baseline.ipynb`) | Selesai | 33 fitur buatan tangan + *gradient boosting*, validasi per subjek. SC-20: MF1 79,2, κ 0,784. SC-78: MF1 76,5, κ 0,739 |
| Fase 3. Model deep learning pada SC-20 (`notebooks/04_cnn_bilstm_sc20.ipynb`) | Selesai (versi perombakan, cabang `feat/phase3-rework`) | CNN 3 cabang + Bi-LSTM, 3 *seed*. CE: MF1 80,1 ± 0,4, κ 0,795; *focal*: MF1 80,2 ± 0,9. Selisih terhadap *baseline* (79,2) belum signifikan (p ≥ 0,20) |
| Fase 4. Benchmark SC-78 (`notebooks/05_cnn_bilstm_sc78.ipynb`) | Selesai | Konfigurasi Fase 3 dibekukan, 10 *fold* identik *baseline*, 3 *seed*. MF1 78,0 ± 0,6, κ 0,774 ± 0,005 (*baseline* 76,5 / 0,739). Lebih baik pada 48 dari 78 subjek (p = 0,005), tetapi gagal parah pada 3 subjek |
| Fase 5. Ablasi pada SC-20 (`notebooks/06_ablasi_sc20.ipynb`) | Selesai | Sembilan percobaan satu faktor per lengan, 3 *seed*. Hanya konteks waktu yang terbukti (tanpa Bi-LSTM: MF1 −2,3, p Holm 0,001); *loss*, bobot kelas, dan panjang jendela tidak berbeda nyata. Pembagian acak per *epoch* menggelembungkan MF1 10,2 poin. Percobaan konfirmasi SC-78 tidak dijalankan |
| Fase 6. Uji eksternal ST (`notebooks/07_preprocessing_st.ipynb`, `notebooks/08_uji_eksternal_st.ipynb`) | Uji selesai; laporan belum | Model dilatih pada SC, diuji tanpa penyetelan pada 22 subjek ST. CNN: MF1 79,0 ± 0,5, κ 0,761 (SC-78: 78,0); setara SC pada kelompok umur yang sama. Temazepam vs placebo +2,3 poin (p = 0,18), tetapi REM lebih sering tertukar dengan N2. EOG + EMG tetap membantu (+3,2 poin vs EEG saja, p Holm 0,0004) |

Rincian per fase ada di bagian [Progress dan roadmap](#7-progress-dan-roadmap).

## Daftar isi

1. [Gambaran proyek](#1-gambaran-proyek)
2. [Cepat mulai](#2-cepat-mulai)
3. [Persyaratan](#3-persyaratan)
4. [Setup langkah demi langkah](#4-setup-langkah-demi-langkah)
5. [Menjalankan proyek](#5-menjalankan-proyek)
6. [Struktur repositori](#6-struktur-repositori)
7. [Progress dan roadmap](#7-progress-dan-roadmap)
8. [Temuan sejauh ini](#8-temuan-sejauh-ini)
9. [Keputusan desain](#9-keputusan-desain)
10. [Dokumentasi](#10-dokumentasi)
11. [Panduan kolaborasi](#11-panduan-kolaborasi)
12. [Pemecahan masalah](#12-pemecahan-masalah)
13. [Dataset, lisensi, dan sitasi](#13-dataset-lisensi-dan-sitasi)
14. [Penulis](#14-penulis)

---

## 1. Gambaran proyek

### Alur pipeline

```
Berkas EDF mentah ──► EDA ──► Pre-processing ──► Cache .npz ──► Model ──► Evaluasi
(data/raw, 8,1 GB)   (01)    (02, Fase 1)       (data/processed) CNN+Bi-LSTM  MF1, κ
                                                                             subject-wise
```

| Komponen | Pilihan |
|---|---|
| Dataset | PhysioNet Sleep-EDF Expanded v1.0.0 |
| Kelas | Wake, N1, N2, N3 (gabungan Stage 3 dan 4), REM (standar AASM) |
| Satuan data | Epoch 30 detik. EEG dan EOG 100 Hz (3.000 sampel), EMG envelope 1 Hz (30 sampel) |
| Arsitektur | Multi-Branch 1D-CNN (EEG, EOG, EMG) + 2-layer Bi-LSTM |
| Loss | Focal Loss |
| Validasi | *Subject-wise* GroupKFold (pengelompokan berdasarkan ID subjek, bukan nama berkas) |
| Metrik | Macro-F1 (utama), Cohen's Kappa, F1 per kelas |

### Pembagian penggunaan data

| Kelompok | Rekaman | Subjek | Peran |
|---|---|---|---|
| **SC** (Sleep-Cassette) | 153 | 78 | Data utama pelatihan dan evaluasi. Subjek sehat, direkam di rumah (ambulatori) |
| SC-20 | 39 | 20 (subjek 00 sampai 19) | Subset untuk iterasi cepat dan prototipe |
| **ST** (Sleep-Telemetry) | 44 | 22 | Hanya uji generalisasi *out-of-distribution* (ada pengaruh Temazepam dan perangkat EMG berbeda) |

---

## 2. Cepat mulai

Untuk yang sudah terbiasa dengan Python, ringkasannya begini. Setiap langkah dijelaskan lengkap di [bagian 4](#4-setup-langkah-demi-langkah).

```bash
git clone <URL-REPOSITORI>
cd <nama-folder-repositori>
python -m venv .venv                       # Python 3.11
# aktifkan venv (Windows PowerShell: .\.venv\Scripts\Activate.ps1 | macOS/Linux: source .venv/bin/activate)
python -m pip install -r requirements.txt
python -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu   # atau cu126 untuk GPU NVIDIA
# unduh dataset (8,1 GB) ke data/raw/sleep-edfx/  -> lihat bagian 4.7
python scripts/edfx_eda.py                 # uji akhir: hasilnya harus identik dengan yang ada di repositori
```

Lalu buka `notebooks/01_eda.ipynb`, `notebooks/02_preprocessing.ipynb`, dan `notebooks/03_baseline.ipynb` secara berurutan dengan kernel `.venv`.

---

## 3. Persyaratan

| Kebutuhan | Minimum | Catatan |
|---|---|---|
| Sistem operasi | Windows 10/11, macOS, atau Linux | Dikembangkan dan diuji di Windows 11 |
| Python | **3.11** | Diuji pada 3.11.9. Versi lain belum diuji |
| Git | Versi terbaru | |
| Ruang disk | ±15 GB bebas | Data mentah 8,1 GB, cache Fase 1 3,55 GB (`float16`) |
| RAM | 16 GB disarankan | Fase 1 memproses satu rekaman sekali waktu. Pelatihan nanti memuat cache ke memori |
| GPU | **Tidak wajib** sampai Fase 3 | EDA dan Fase 1 berjalan di CPU. Pelatihan dikembangkan pada NVIDIA RTX 3050 6 GB |
| Internet | Untuk mengunduh paket Python dan dataset | |

Kebutuhan per tahap:

| Tahap | Data mentah | Internet | GPU |
|---|---|---|---|
| Membaca hasil EDA (`01_eda.ipynb`) | Tidak (hasil sudah di repositori) | Tidak | Tidak |
| Menjalankan ulang EDA dan Fase 1 | Ya | Tidak | Tidak |
| Pelatihan model (Fase 3 ke atas) | Ya (atau cache Fase 1) | Tidak | Disarankan |

---

## 4. Setup langkah demi langkah

Seluruh perintah dijalankan dari **root repositori** (folder yang berisi `README.md`).

### 4.1 Mengambil repositori

```bash
git clone <URL-REPOSITORI>
cd <nama-folder-repositori>
```

Ganti `<URL-REPOSITORI>` dengan alamat repositori GitHub yang dibagikan kepada Anda.

### 4.2 Memeriksa Python

| Sistem | Perintah | Hasil yang diharapkan |
|---|---|---|
| Windows | `py -3.11 --version` | `Python 3.11.x` |
| macOS / Linux | `python3.11 --version` | `Python 3.11.x` |

Jika Python 3.11 belum ada, unduh dari [python.org](https://www.python.org/downloads/). Pada Windows, centang **Add python.exe to PATH** saat memasang.

### 4.3 Membuat lingkungan virtual

Lingkungan virtual menjaga paket proyek ini terpisah dari proyek lain di komputer Anda.

**Windows (PowerShell):**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

**macOS / Linux:**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Tanda lingkungan aktif: awalan `(.venv)` muncul di terminal. Seluruh perintah `python` dan `pip` berikutnya memakai lingkungan ini. Setiap membuka terminal baru, aktifkan ulang dengan perintah `activate` di atas.

> Jika PowerShell menolak `Activate.ps1` (pesan *running scripts is disabled*), ada dua jalan. Pertama, izinkan skrip untuk akun Anda sendiri dengan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Kedua, lewati aktivasi dan panggil Python langsung, misalnya `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

### 4.4 Memasang dependensi

```bash
python -m pip install -r requirements.txt
```

Berkas `requirements.txt` hanya memuat dependensi langsung (NumPy, SciPy, pandas, Matplotlib, scikit-learn, MNE, tqdm, ipykernel, JupyterLab) dan berlaku di semua sistem operasi. PyTorch **tidak** ada di dalamnya karena versinya bergantung pada perangkat Anda (langkah berikutnya).

### 4.5 Memasang PyTorch

Pilih **satu** jalur sesuai perangkat Anda.

| Perangkat | Perintah |
|---|---|
| GPU NVIDIA (Windows atau Linux), CUDA 12.6 | `python -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cu126` |
| Tanpa GPU (CPU saja) | `python -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu` |
| macOS | `python -m pip install torch==2.14.1` |

Catatan:

- Untuk EDA dan Fase 1, versi CPU sudah cukup. Anda dapat menukar ke versi GPU nanti dengan `python -m pip uninstall torch` lalu memasang ulang.
- Jalur GPU memerlukan driver NVIDIA yang cukup baru (disarankan seri 560 atau lebih baru). Periksa dengan `nvidia-smi`.
- Jalur CPU dan jalur GPU Windows sudah diuji. Jalur macOS dan Linux belum diuji pada perangkat sungguhan.

### 4.6 Memverifikasi lingkungan

```bash
python -c "import torch, numpy, scipy, pandas, matplotlib, sklearn, mne; print('torch', torch.__version__, '| GPU tersedia:', torch.cuda.is_available()); print('numpy', numpy.__version__, '| pandas', pandas.__version__)"
```

Keluaran yang diharapkan: `torch 2.14.1...`, lalu `numpy 2.4.6 | pandas 3.1.0`. Nilai `GPU tersedia` adalah `True` hanya bila Anda memakai jalur GPU. `False` pada jalur CPU adalah normal.

### 4.7 Mengunduh dataset

Dataset [Sleep-EDF Database Expanded v1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/) berukuran **8,1 GB**, terbuka untuk umum, dan **tidak disertakan di repositori ini**. Unduh **seluruhnya** (termasuk Sleep-Telemetry), karena skrip `scripts/edfx_eda.py` membaca keduanya.

Pilih salah satu cara:

**A. AWS CLI (semua sistem operasi, mendukung unduhan lanjutan).** Pasang [AWS CLI](https://aws.amazon.com/cli/) (gratis), lalu:

```bash
aws s3 sync --no-sign-request s3://physionet-open/sleep-edfx/1.0.0/ data/raw/sleep-edfx
```

Tidak memerlukan akun AWS. Perintah ini membuat folder tujuan sendiri dan melanjutkan bila terputus. Pada pengujian, perintah ini mendaftar 398 berkas, sama dengan jumlah baris `SHA256SUMS.txt`.

**B. `wget` (Linux, macOS, atau WSL; belum diuji di mesin pengembang karena `wget` tidak terpasang).**

```bash
wget -r -N -c -np -nH --cut-dirs=3 -R "index.html*" -P data/raw/sleep-edfx https://physionet.org/files/sleep-edfx/1.0.0/
```

**C. Peramban (tanpa alat tambahan).** Unduh berkas ZIP (8,1 GB) dari [halaman dataset](https://physionet.org/content/sleep-edfx/1.0.0/), lalu ekstrak isinya ke `data/raw/sleep-edfx/`.

**Tata letak yang benar** setelah unduhan selesai (isi folder harus langsung berada di bawah `data/raw/sleep-edfx/`, tanpa folder perantara seperti `1.0.0/`):

```
data/raw/sleep-edfx/
├── RECORDS
├── RECORDS-v1
├── SC-subjects.xls
├── ST-subjects.xls
├── SHA256SUMS.txt
├── sleep-cassette/       # 153 berkas *-PSG.edf + 153 berkas *-Hypnogram.edf
└── sleep-telemetry/      # 44 berkas *-PSG.edf + 44 berkas *-Hypnogram.edf
```

**Verifikasi keutuhan data** (disarankan, ±35 detik). Semua berkas harus lolos tanpa baris `FAILED`:

```bash
cd data/raw/sleep-edfx
sha256sum -c --quiet SHA256SUMS.txt      # Linux, atau Git Bash di Windows
# macOS: shasum -a 256 -c SHA256SUMS.txt
cd ../../..
```

Jika ada berkas yang `FAILED`, unduh ulang berkas itu saja.

> Folder `data/raw/` diabaikan git dan **tidak boleh diubah** oleh kode apa pun. Seluruh hasil olahan disimpan di `data/processed/`.

### 4.8 Menyiapkan editor

**VS Code (disarankan).** Pasang ekstensi **Python** (`ms-python.python`) dan **Jupyter** (`ms-toolsai.jupyter`), lalu buka folder root repositori. Saat membuka notebook, klik **Select Kernel** di kanan atas dan pilih interpreter `.venv` (`Python 3.11.x ('.venv')`). Jika tidak muncul: `Ctrl+Shift+P`, ketik `Python: Select Interpreter`, pilih `.venv`, lalu muat ulang jendela.

**JupyterLab (alternatif tanpa VS Code).** Dengan lingkungan aktif:

```bash
jupyter lab
```

### 4.9 Uji akhir: apakah semuanya bekerja?

Jalankan skrip EDA, yang membaca header dan hypnogram ke-197 rekaman:

```bash
python scripts/edfx_eda.py
```

Berkas hasilnya (`results/eda/eda_summary.txt` dan `eda_records.json`) sudah ada di repositori. Jika data Anda utuh, hasil baru **identik** dengan yang tersimpan, sehingga perintah berikut tidak menampilkan apa pun:

```bash
git status --short results/eda
```

Jika berkas itu muncul sebagai `M` (berubah), data Anda berbeda dari yang digunakan di proyek ini; periksa kembali langkah verifikasi 4.7.

---

## 5. Menjalankan proyek

Jalankan notebook **berurutan**, dengan kernel `.venv`. Notebook mencari root repositori sendiri, sehingga dapat dijalankan dari folder mana pun di dalam repositori.

| Berkas | Prasyarat | Keluaran | Keterangan |
|---|---|---|---|
| `scripts/edfx_eda.py` | Dataset lengkap | `results/eda/eda_summary.txt`, `eda_records.json` | Ringkasan per rekaman. Hanya membaca header dan hypnogram, tidak membaca sinyal |
| `notebooks/01_eda.ipynb` | `results/eda/eda_records.json` (sudah di repositori) | 4 grafik di `results/figures/`, 1 tabel di `results/tables/` | Pada akhir sel 3 tercetak `All checks passed` |
| `notebooks/02_preprocessing.ipynb` | Dataset lengkap | Grafik `02_*` di `results/figures/`, cache 153 berkas di `data/processed/sc/`, manifes `results/tables/02_cache_manifest.csv` | Sel terakhir (J2) mencetak `153 files, 3.55 GB, ...; 195,469 labelled epochs; max float16 error 0.0078` |
| `notebooks/03_baseline.ipynb` | Cache notebook 02 | Grafik `03_*` di `results/figures/`, tabel `03_baseline_*.csv` di `results/tables/`, fitur dan prediksi di `data/processed/` | Sel terakhir mencetak `Baseline to beat in phase 3: SC-20 MF1 79.2 / kappa 0.784; SC-78 MF1 76.5 / kappa 0.739` |
| `notebooks/05_cnn_bilstm_sc78.ipynb` | Cache notebook 02, prediksi notebook 03 dan 04, GPU | Grafik `05_*`, tabel `05_cnn_sc78_*.csv`, *run* per *seed* di `data/processed/cnn_sc78_runs/` | Sel terakhir mencetak `SC-78: CNN + Bi-LSTM MF1 78.0 ± 0.6 vs baseline 76.5; per subject +1.06 points, p = 0.0052`. Sekitar 2,8 jam pada RTX 3050 6 GB; *run* yang terputus dilanjutkan per *fold* |
| `notebooks/07_preprocessing_st.ipynb` | Dataset lengkap (termasuk `sleep-telemetry/`), cache notebook 02 | Cache 44 berkas di `data/processed/st/`, manifes `results/tables/07_st_manifest.csv`, grafik `07_st_vs_sc_spectra.png` | Sel D mencetak `44 files ...; 42,405 labelled epochs ...`. Sekitar 2 menit, tanpa GPU |
| `notebooks/08_uji_eksternal_st.ipynb` | Cache notebook 02 dan 07, fitur notebook 03, tabel notebook 05, GPU | Bobot di `data/processed/final_models/`, tabel `08_*.csv`, grafik `08_*`, prediksi `data/processed/st_predictions.npz` | Sel terakhir mencetak `ST: CNN + Bi-LSTM MF1 79.0 ± 0.5, kappa 0.761 (SC-78 cross-validation 78.0); temazepam - placebo +2.33 points, p = 0.176`. Sekitar 45 menit GPU pertama kali; dengan bobot tersimpan sekitar 5 menit |

Estimasi waktu, diukur pada klon bersih di Windows 11 dengan jalur CPU:

| Langkah | Waktu |
|---|---|
| Membuat `.venv` | ±20 detik |
| Memasang `requirements.txt` | ±3,5 menit |
| Memasang PyTorch CPU | ±3,5 menit |
| `scripts/edfx_eda.py` | kurang dari 2 detik |
| `01_eda.ipynb` (Run All) | ±20 detik |
| `02_preprocessing.ipynb` (Run All) | ±6 menit (pemeriksaan mutu I1 dan penulisan cache J1 masing-masing ±2,5 menit) |
| `03_baseline.ipynb` (Run All) | ±25 menit (ekstraksi fitur ±2 menit, SC-78 10 lipatan ±11 menit) |
| Mengunduh dataset (8,1 GB) | bergantung koneksi internet |
| Verifikasi `sha256sum` | ±35 detik |

Waktu pemasangan paket bergantung pada kecepatan internet. Notebook 02 menulis cache sekitar 3,55 GB ke `data/processed/sc/`; folder ini diabaikan git dan dapat dibuat ulang kapan saja.

> Menjalankan ulang notebook akan membuat git mencatat `01_eda.ipynb`, `02_preprocessing.ipynb`, dan grafik di `results/figures/` sebagai *modified*, karena gambar hasil render berbeda beberapa piksel antar komputer. Itu normal. Jangan commit perubahan tersebut kecuali Anda memang mengubah analisisnya; untuk membatalkannya, jalankan `git restore notebooks results/figures`.

Panduan membaca tiap sel (analogi, cara membaca keluaran, pertanyaan latihan) ada di `docs/belajar/`.

---

## 6. Struktur repositori

```
.
├── configs/                  # konfigurasi percobaan (YAML), satu berkas per eksperimen (belum dipakai)
├── data/
│   ├── raw/sleep-edfx/       # dataset PhysioNet, hanya dibaca (tidak di-commit)
│   └── processed/            # cache pre-processing (sc/, st/), fitur, prediksi, bobot model akhir (tidak di-commit)
├── docs/
│   ├── analisis/             # analisis proyek secara menyeluruh
│   ├── belajar/              # bahan belajar per notebook (01 sampai 08)
│   └── catatan/              # catatan perubahan Ref-1 dan keputusan desain
├── notebooks/
│   ├── 01_eda.ipynb          # EDA
│   ├── 02_preprocessing.ipynb  # Fase 1: pre-processing dan cache
│   ├── 03_baseline.ipynb     # Fase 2: baseline klasik
│   ├── 04_cnn_bilstm_sc20.ipynb  # Fase 3: CNN multi-cabang + Bi-LSTM pada SC-20
│   ├── 05_cnn_bilstm_sc78.ipynb  # Fase 4: benchmark SC-78 dengan konfigurasi beku
│   ├── 06_ablasi_sc20.ipynb      # Fase 5: ablasi pada SC-20
│   ├── 07_preprocessing_st.ipynb # Fase 6: pre-processing ST dan pemeriksaan kesetaraan
│   └── 08_uji_eksternal_st.ipynb # Fase 6: model akhir dan uji eksternal pada ST
├── results/
│   ├── eda/                  # ringkasan EDA (eda_records.json, eda_summary.txt)
│   ├── ablation/             # hasil baseline awal sebelum pre-processing (riwayat)
│   ├── figures/              # grafik (awalan 01_, 02_, 03_ mengikuti notebook)
│   ├── tables/               # tabel hasil
│   ├── logs/                 # log pelatihan (belum dipakai)
│   └── checkpoints/          # bobot model (tidak di-commit)
├── scripts/
│   └── edfx_eda.py           # pembaca EDF/hypnogram dan ringkasan EDA
├── src/
│   └── sleep_dl.py           # data, model, loss, pelatihan, fold, dan statistik untuk notebook 05 dan 06
├── tests/
│   └── test_sleep_dl.py      # bukti bahwa src/sleep_dl.py sama dengan kode notebook 04
├── requirements.txt          # dependensi langsung, lintas platform (tanpa PyTorch)
├── requirements-lock.txt     # snapshot persis lingkungan pengembang (Windows + CUDA 12.6)
└── README.md
```

Pustaka pembaca EDF di `scripts/edfx_eda.py` (`read_header`, `read_signals`, `read_annotations`) ditulis sendiri karena MNE mengubah EMG 1 Hz menjadi 100 Hz secara otomatis, sedangkan proyek ini mempertahankan EMG pada 1 Hz (30 sampel per epoch).

---

## 7. Progress dan roadmap

### Roadmap

- [x] Fase 0: lingkungan dan struktur proyek
- [x] EDA: profil dataset, rata-rata waktu per tahap, visualisasi kondisi data
- [x] Fase 1: pipeline data (pre-processing dan cache)
- [x] Fase 2: baseline klasik
- [x] Fase 3: model deep learning pada SC-20 (versi perombakan; selisih terhadap baseline belum signifikan)
- [x] Fase 4: benchmark SC-78 (*subject-wise* cross-validation)
- [x] Fase 5: ablasi pada SC-20 (hanya konteks waktu yang terbukti; konfirmasi pada 78 subjek tidak dijalankan)
- [x] Fase 6a: uji eksternal ST (tanpa penurunan; temazepam menggeser kesalahan REM → N2)
- [ ] Fase 6b: laporan akhir

### Rincian Fase 1 (`notebooks/02_preprocessing.ipynb`)

| Bagian | Isi | Status |
|---|---|---|
| A | Konfigurasi dan parameter tetap | Selesai |
| B | Inventaris: memasangkan 153 PSG dengan hypnogram | Selesai |
| C | Anatomi satu rekaman: header, kanal, rentang nilai | Selesai |
| D | Label per epoch (pemetaan AASM, pemotongan ke panjang sinyal, label −1) dan uji silang dengan EDA | Selesai |
| E | *Trimming* jendela tidur ±30 menit. Uji unit: 195.469 epoch berlabel | Selesai |
| F | Penyaringan *band-pass* 0,3 sampai 35 Hz (EEG dan EOG), Butterworth orde 4 fase nol | Selesai |
| G | Penanganan EMG: *robust scaling*, *clip* ±20, lalu `arcsinh` (keputusan K4) | Selesai |
| H | Pemotongan epoch dan normalisasi per rekaman (*Robust Scaling*, *clip* ±20) | Selesai |
| I | Pemeriksaan mutu seluruh 153 rekaman (EEG dan EOG bersih; 17 rekaman EMG ditandai) | Selesai |
| J | Penyimpanan cache per rekaman dan verifikasi muat ulang | Selesai |

Keluaran akhir Fase 1 per rekaman: EEG 2 kanal (N × 2 × 3.000), EOG (N × 3.000), EMG (N × 30), label (0 sampai 4, dan −1 untuk epoch yang diabaikan), serta metadata (ID subjek, malam, usia, nomor epoch, jendela, statistik normalisasi). Seluruhnya tersimpan di `data/processed/sc/` (153 berkas, 3,55 GB), dengan ringkasan per rekaman di `results/tables/02_cache_manifest.csv`.

---

## 8. Temuan sejauh ini

### Profil dataset (EDA)

| Besaran | Nilai |
|---|---|
| Total rekaman | 197 (SC 153, ST 44) |
| Total durasi | 3.849,0 jam ≈ 461.870 epoch |
| Rekaman SC | 78 subjek, usia 25 sampai 101 tahun, rata-rata 22,7 jam per rekaman |
| Epoch berlabel SC-78 | 414.961 sebelum *trimming*, 195.469 sesudahnya |

Distribusi kelas SC-78 sebelum dan sesudah *trimming* ±30 menit:

| Kelas | Sebelum | Sesudah |
|---|---|---|
| Wake | 68,8% | 33,7% |
| N1 | 5,2% | 11,0% |
| N2 | 16,7% | 35,4% |
| N3 | 3,1% | 6,7% |
| REM | 6,2% | 13,2% |

Proporsi N3 turun seiring usia: 13,5% pada usia 25 sampai 39 tahun menjadi 2,8% pada usia 80 tahun ke atas.

### Baseline klasik Fase 2 (`notebooks/03_baseline.ipynb`)

Dihitung dari cache Fase 1 dengan 33 fitur per epoch, konteks ±2 epoch, dan *gradient boosting* berbobot kelas. Validasi per subjek dengan subjek validasi terpisah untuk penghentian dini.

| Data | ACC | Macro-F1 | κ | F1-N1 |
|---|---|---|---|---|
| SC-20 (20 lipatan, satu subjek per lipatan) | 84,1 | 79,2 | 0,784 | 49,3 |
| SC-78 (10 lipatan) | 80,7 | 76,5 | 0,739 | 51,0 |

- **Ablasi modalitas (SC-20):** Macro-F1 naik dari 68,4 (Fpz-Cz saja) menjadi 72,5 (+ Pz-Oz), 75,1 (+ EOG), 76,6 (+ EMG), dan 79,2 (+ konteks).
- **Kebocoran data (SC-20):** pembagian acak per epoch menaikkan Macro-F1 sekitar 7 poin secara palsu.
- **Usia (SC-78):** Macro-F1 per subjek turun dari 79,0 (usia 25 sampai 39) menjadi 68,7 (80 tahun ke atas).
- N1 tetap kelas tersulit: hanya 55 sampai 60% epoch N1 tertebak benar.

Angka ini menjadi batas bawah model *deep learning* pada Fase 3. Penjelasan lengkap ada di `docs/belajar/03_baseline_penjelasan.md`.

### CNN multi-cabang + Bi-LSTM Fase 3 (`notebooks/04_cnn_bilstm_sc20.ipynb`)

Jendela 20 epoch, tiga cabang CNN 1D (EEG, EOG, EMG) dan Bi-LSTM dua lapis, SC-20 satu subjek per lipatan dengan subjek validasi yang sama seperti *baseline*. *Cross-entropy* (CE) dan *focal loss* yang sudah dibenahi masing-masing dijalankan dengan tiga *seed* (rerata ± simpangan baku).

| Model | ACC | Macro-F1 | κ | F1-N1 |
|---|---|---|---|---|
| *Baseline* Fase 2 | 84,1 | 79,2 | 0,784 | 49,3 |
| CNN + Bi-LSTM, CE | 85,1 ± 0,1 | 80,1 ± 0,4 | 0,795 ± 0,001 | 53,0 ± 1,1 |
| CNN + Bi-LSTM, *focal* | 84,5 ± 0,6 | 80,2 ± 0,9 | 0,790 ± 0,008 | 53,4 ± 2,4 |

- Uji Wilcoxon berpasangan per subjek (n = 20) tidak signifikan: CE vs *baseline* p = 0,475, *focal* vs *baseline* p = 0,202, *focal* vs CE p = 0,927. Keunggulan sekitar satu poin Macro-F1 **belum terbukti**.
- CE (tanpa bobot kelas) dan *focal* (dengan bobot kelas) menukar profil: CE lebih baik pada Wake, N2, REM; *focal* pada N1 (sensitivitas 60,1%) dan N3. Karena bobot kelas ikut berubah, pergeseran ini ternyata berasal dari bobot kelas, bukan dari *focal loss* (dipisahkan di Fase 5).
- Penurunan Wake dan N2 pada versi pertama tidak terulang pada versi ini.

Penjelasan lengkap ada di `docs/belajar/04_cnn_bilstm_sc20_penjelasan.md` dan keputusan K6.

### Benchmark SC-78 Fase 4 (`notebooks/05_cnn_bilstm_sc78.ipynb`)

Model Fase 3 (CE tanpa bobot kelas) tanpa penyetelan ulang, 10 *fold* per subjek yang identik dengan *baseline*, tiga *seed*.

| Model | ACC | Macro-F1 | κ | F1-N1 | F1-N3 |
|---|---|---|---|---|---|
| *Baseline* Fase 2 | 80,7 | 76,5 | 0,739 | 51,0 | 74,6 |
| CNN + Bi-LSTM, CE | 83,6 ± 0,4 | 78,0 ± 0,6 | 0,774 ± 0,005 | 52,7 ± 0,8 | 73,7 ± 1,8 |

- Per subjek (n = 78): CNN lebih baik pada 48 subjek, median +1,6 poin, Wilcoxon p = 0,005. Rerata selisih +1,06 poin dengan interval 95% [−0,26; +2,29], karena tiga subjek turun 15 sampai 25 poin pada ketiga *seed*. Model lebih baik untuk subjek tipikal, tetapi belum andal.
- Sensitivitas N1 dan N3 CNN lebih rendah daripada *baseline*, tetapi *precision*-nya lebih tinggi. Penyebab utamanya bobot kelas: *baseline* berbobot seimbang dan menebak N1 serta N3 lebih sering daripada porsi sebenarnya, sedangkan CNN tidak berbobot.
- Keunggulan CNN tidak bergantung pada usia (korelasi 0,07), dan tidak hilang pada rekaman dengan EMG bermasalah.
- Pada subjek SC-20, dilatih dengan sekitar 63 subjek lebih baik daripada dengan 17 subjek (14 dari 20 subjek membaik, p = 0,03). Turunnya MF1 dari 80,1 ke 78,0 berasal dari subjek uji SC-78 yang lebih sulit, bukan dari kemunduran model.

Penjelasan lengkap ada di `docs/belajar/05_cnn_bilstm_sc78_penjelasan.md` dan keputusan K7.

### Ablasi Fase 5 (`notebooks/06_ablasi_sc20.ipynb`)

Sembilan percobaan pada SC-20 (20 subjek, 25–34 tahun, tiga *seed*), masing-masing mengubah satu hal terhadap model Fase 3. Selisih diukur per subjek dengan interval *bootstrap* dan Wilcoxon dengan koreksi Holm.

| Percobaan | MF1 | Selisih per subjek (interval 95%) | *p* (Holm) |
|---|---|---|---|
| Referensi (CE tanpa bobot) | 80,1 ± 0,4 | | |
| CE berbobot / *focal* tanpa bobot / *focal* berbobot | 80,7 / 79,9 / 80,2 | +0,39 / −0,42 / −0,07 | 1,00 |
| Tanpa Bi-LSTM | 77,6 ± 0,1 | −2,34 (−3,43; −1,37) | 0,001 |
| Jendela 10 / 30 *epoch* | 80,1 / 80,1 | +0,01 / −0,03 | 1,00 |
| EEG Fpz-Cz saja / + Pz-Oz / + EOG | 78,3 / 79,0 / 79,9 | −1,75 / −1,19 / −0,11 | 0,35 / 0,49 / 1,00 |

- **Konteks waktu adalah satu-satunya komponen yang terbukti.** Tanpa Bi-LSTM, MF1 turun 2,3 poin (17 dari 20 subjek memburuk). Jendela 10 *epoch* (5 menit) sudah cukup.
- **Bobot kelas dan *focal loss* tidak mengubah mutu keseluruhan.** Bobot kelas menggeser keseimbangan (sensitivitas N1 sekitar 50% ke 60%, *precision* turun); *focal loss* tidak menambah apa pun di atas bobot kelas.
- **Sinyal tambahan membantu pelan-pelan** (78,3 ke 80,1), jauh lebih landai daripada *gradient boosting* tanpa konteks (68,4 ke 76,6).
- **Kebocoran data** menggelembungkan MF1 +10,2 poin pada model akhir (80,4 ke 90,6) dan +7,0 pada *baseline*. Menutup K2 (dua kanal EEG dipertahankan) dan K3.
- **Batas:** hanya usia 25–34 tahun dan daya uji rendah (selisih di bawah sekitar 1 poin tidak terdeteksi). Percobaan konfirmasi pada 78 subjek tidak dijalankan.

Penjelasan lengkap ada di `docs/belajar/06_ablasi_sc20_penjelasan.md` dan keputusan K8.

### Uji eksternal Fase 6 (`notebooks/07_preprocessing_st.ipynb`, `notebooks/08_uji_eksternal_st.ipynb`)

Model dilatih pada 70 subjek SC (8 subjek validasi) dan diuji tanpa penyetelan pada Sleep Telemetry: 22 subjek, masing-masing satu malam placebo dan satu malam temazepam (42.405 *epoch* berlabel). Rekaman ST diolah identik dengan SC; EMG mentah 100 Hz diubah menjadi *envelope* 1 Hz yang meniru perangkat kaset.

| Model | MF1 SC-78 (CV) | MF1 ST | Placebo | Temazepam | κ ST |
|---|---|---|---|---|---|
| CNN + Bi-LSTM | 78,0 ± 0,6 | 79,0 ± 0,5 | 78,2 | 79,7 | 0,761 |
| CNN EEG saja | – | 75,9 ± 1,2 | 75,6 | 76,1 | 0,714 |
| *Baseline* GBDT | 76,5 | 77,6 | 77,6 | 77,5 | 0,739 |

- **Tidak ada penurunan dari SC ke ST.** Subjek ST lebih muda (median 35 vs 57 tahun); pada kelompok umur yang sama MF1 per subjek setara (18–39: 80,4 vs 80,4; 40–59: 73,0 vs 72,7).
- **Temazepam tidak menurunkan akurasi** (+2,3 poin per subjek, interval −1,1 sampai +5,7, p = 0,18), **tetapi menggeser kesalahan:** sensitivitas REM 85% → 77% (tertukar dengan N2), N3 81% → 89%. Model melebihkan kenaikan N2 akibat obat dan menunjukkan penurunan REM yang tidak dicatat pakar.
- **EOG dan EMG tetap membantu walaupun distribusinya bergeser:** +3,2 poin per subjek dibanding EEG saja (20 dari 22 subjek, p Holm 0,0004), terutama pada REM.
- **CNN vs GBDT:** +1,9 poin per subjek (14 dari 22), p Holm 0,14; sejalan dengan SC-78, belum terbukti.

Penjelasan lengkap ada di `docs/belajar/07_preprocessing_st_penjelasan.md`, `docs/belajar/08_uji_eksternal_st_penjelasan.md`, dan keputusan K9.

### Baseline klasik awal (riwayat, sebelum pre-processing; GBDT dengan fitur buatan tangan, validasi *subject-wise*)

| Konfigurasi | Macro-F1 (%) |
|---|---|
| EEG Fpz-Cz saja | 59,6 |
| + EEG Pz-Oz | 65,3 |
| + EOG | 67,9 |
| + EMG | 69,1 |
| + konteks ±2 epoch | 73,7 |
| + pembobotan kelas | 74,4 |

Bukti kebocoran data: dengan konfigurasi yang sama, pembagian acak per epoch menghasilkan Macro-F1 81,0%, sedangkan pembagian per subjek menghasilkan 73,7%. Selisih ±7 poin itulah yang membuat validasi wajib berbasis subjek.

Berkas hasil ada di `results/ablation/`. Skrip penghasilnya sudah dihapus dari pohon kerja (tersedia di riwayat git pada commit `6dfc9b9`). Hasil ini digantikan oleh baseline Fase 2 di atas, yang memakai data hasil pre-processing.

---

## 9. Keputusan desain

Dicatat lengkap di [docs/catatan/KEPUTUSAN_DESAIN.md](docs/catatan/KEPUTUSAN_DESAIN.md).

| Kode | Keputusan | Status |
|---|---|---|
| K1 | Epoch *Unscored* dan *Movement time* tetap berada di urutan dengan label −1, dikecualikan dari *loss* dan metrik | Diputuskan |
| K2 | Fase 1 menyimpan dua kanal EEG; 1 atau 2 kanal diuji sebagai ablasi | Diputuskan: dua kanal dipertahankan (kanal kedua +0,57, belum terbukti) |
| K3 | Eksperimen kebocoran data diulang pada model akhir | Selesai: +10,2 poin MF1 (CNN), +7,0 (*baseline*) |
| K4 | Transformasi EMG: *robust scaling* per rekaman, *clip* ±20, lalu `arcsinh` (nilai negatif pada 119 dari 153 rekaman membuat `log` langsung tidak bisa dipakai) | Diputuskan |
| K5 | Baseline Fase 2: 33 fitur + konteks ±2, *gradient boosting* berbobot kelas, SC-20 satu subjek per lipatan dan SC-78 10 lipatan, penghentian dini pada subjek validasi | Diputuskan |
| K6 | Perombakan Fase 3 pada SC-20: jendela 20 epoch, CNN 3 cabang + Bi-LSTM, CE tanpa bobot kelas sebagai kontrol dan *focal loss* berbobot yang dibenahi, 2 subjek validasi identik dengan baseline, 3 *seed* | Diputuskan (dengan koreksi) |
| K7 | Fase 4: konfigurasi K6 dibekukan dan dijalankan pada SC-78 dengan fold identik notebook 03, 3 *seed*, kode bersama `src/sleep_dl.py` | Selesai, hasil di K7 |
| K8 | Fase 5: ablasi satu faktor per lengan pada SC-20 (loss 2×2, konteks waktu, panjang jendela, modalitas, kebocoran) | Diputuskan dan dijalankan |
| K9 | Fase 6: ST hanya sebagai uji *zero-shot*; *pre-processing* identik SC ditambah tiruan *envelope* EMG; *epoch* EEG datar diabaikan; model akhir dilatih ulang pada 70 subjek SC; pembanding CNN EEG saja dan GBDT | Diputuskan dan dijalankan |

---

## 10. Dokumentasi

| Berkas | Isi |
|---|---|
| [docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md](docs/analisis/ANALISIS_PROJECT_SLEEP_STAGING.md) | Analisis proyek secara menyeluruh |
| [docs/belajar/01_eda_penjelasan.md](docs/belajar/01_eda_penjelasan.md) | Penjelasan notebook EDA sel demi sel |
| [docs/belajar/02_preprocessing_penjelasan.md](docs/belajar/02_preprocessing_penjelasan.md) | Penjelasan notebook pre-processing (Bagian A sampai J) |
| [docs/belajar/03_baseline_penjelasan.md](docs/belajar/03_baseline_penjelasan.md) | Penjelasan notebook baseline klasik (Fase 2) |
| [docs/belajar/04_cnn_bilstm_sc20_penjelasan.md](docs/belajar/04_cnn_bilstm_sc20_penjelasan.md) | Penjelasan notebook CNN multi-cabang + Bi-LSTM (Fase 3, SC-20) |
| [docs/belajar/05_cnn_bilstm_sc78_penjelasan.md](docs/belajar/05_cnn_bilstm_sc78_penjelasan.md) | Penjelasan notebook benchmark SC-78 (Fase 4) |
| [docs/belajar/06_ablasi_sc20_penjelasan.md](docs/belajar/06_ablasi_sc20_penjelasan.md) | Penjelasan notebook ablasi (Fase 5) |
| [docs/belajar/07_preprocessing_st_penjelasan.md](docs/belajar/07_preprocessing_st_penjelasan.md) | Penjelasan notebook pre-processing Sleep Telemetry (Fase 6) |
| [docs/belajar/08_uji_eksternal_st_penjelasan.md](docs/belajar/08_uji_eksternal_st_penjelasan.md) | Penjelasan notebook uji eksternal ST (Fase 6) |
| [docs/catatan/UPDATE_PRESENTASI_FASE1_E-J.md](docs/catatan/UPDATE_PRESENTASI_FASE1_E-J.md) | Bahan presentasi progres pre-processing dan usulan revisi dokumen kerangka penelitian |
| [docs/catatan/KEPUTUSAN_DESAIN.md](docs/catatan/KEPUTUSAN_DESAIN.md) | Keputusan desain dan alasannya |
| [docs/catatan/CATATAN_PRESENTASI_MENYELURUH.md](docs/catatan/CATATAN_PRESENTASI_MENYELURUH.md) | Catatan presentasi seluruh proyek (Fase 0–6): kode utama, grafik, hasil, sintesis |
| [docs/catatan/CATATAN_PERUBAHAN_REF1.md](docs/catatan/CATATAN_PERUBAHAN_REF1.md) | Daftar perubahan untuk dokumen kerangka penelitian |

---

## 11. Panduan kolaborasi

**Alur kerja.**

1. Ambil perubahan terbaru sebelum mulai: `git pull`.
2. Kerjakan di cabang sendiri: `git switch -c feat/<topik-singkat>`.
3. Commit kecil dan bermakna, lalu buka *pull request* ke `master` agar dapat ditinjau.

**Format pesan commit** (bahasa Inggris, gaya Conventional Commits): `feat(preprocessing): add trimming section`, `fix(eda): ...`, `docs: ...`, `chore: ...`, `refactor: ...`.

**Aturan yang tidak boleh dilanggar.**

| Aturan | Alasan |
|---|---|
| Jangan menulis ke `data/raw/` | Sumber data harus tetap sama untuk semua anggota |
| Jangan meng-commit data, cache `.npz`, atau bobot model | Ukurannya besar dan sudah diabaikan oleh `.gitignore` |
| Pembagian *fold* selalu berdasarkan ID subjek | Satu subjek memiliki dua malam rekaman; pembagian per berkas menimbulkan kebocoran data |
| Jangan menaruh kunci atau kata sandi di repositori | Berkas `.env` diabaikan git; gunakan itu bila perlu |

**Notebook.**

- Notebook di-commit **beserta keluarannya** agar pembaca dapat melihat hasil tanpa menjalankan ulang. Sebelum commit, pilih *Restart Kernel and Run All* supaya keluarannya konsisten.
- Satu notebook sebaiknya dikerjakan satu orang pada satu waktu. Notebook adalah berkas JSON dan sulit digabung bila diedit bersamaan. Bila terjadi konflik, ambil satu versi lalu jalankan ulang seluruh sel.
- Fungsi yang sudah stabil dipindahkan ke `src/` setelah alurnya terbukti di notebook, bukan sebelumnya.

**Bahasa.** Dokumen dan penjelasan memakai bahasa Indonesia. Kode, komentar kode, dan pesan commit memakai bahasa Inggris.

**Akhir baris.** Berkas `.gitattributes` menyeragamkan akhir baris di Windows, macOS, dan Linux. Peringatan `LF will be replaced by CRLF` dari git tidak berbahaya.

---

## 12. Pemecahan masalah

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `Activate.ps1 cannot be loaded because running scripts is disabled` | Kebijakan eksekusi PowerShell | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, atau panggil `.\.venv\Scripts\python.exe` langsung |
| `ModuleNotFoundError: No module named 'numpy'` (atau paket lain) | Kernel notebook bukan `.venv`, atau lingkungan belum aktif | Pilih kernel `.venv` (bagian 4.8). Di terminal, pastikan awalan `(.venv)` tampak |
| `ModuleNotFoundError: No module named 'edfx_eda'` atau `StopIteration` pada sel pertama | Notebook dibuka di luar folder repositori | Buka folder root repositori di VS Code, bukan hanya berkas notebook |
| `AssertionError` pada sel inventaris (jumlah pasangan bukan 153) | Dataset belum ada atau salah letak | Cocokkan dengan tata letak di bagian 4.7 (tanpa folder perantara) |
| `FileNotFoundError ... data/raw/...` | Dataset belum diunduh | Ikuti bagian 4.7 |
| `IndexError` saat menjalankan `edfx_eda.py` | Folder `sleep-telemetry` tidak ada | Unduh dataset **lengkap** (SC dan ST) |
| `torch.cuda.is_available()` mengembalikan `False` | Build PyTorch CPU terpasang, atau driver NVIDIA lama | Pasang ulang dengan jalur `cu126` (bagian 4.5) dan periksa `nvidia-smi` |
| `pip` gagal memasang versi yang diminta | Versi Python bukan 3.11 | Buat ulang `.venv` dengan Python 3.11 |
| `UnicodeEncodeError` di konsol Windows | Konsol memakai kode halaman lama | Jalankan dari terminal dengan `.venv` aktif (skrip sudah memaksa keluaran UTF-8). Hindari ekstensi Code Runner yang memakai Python global |
| Kernel `.venv` tidak muncul di VS Code | VS Code belum memindai lingkungan baru | `Ctrl+Shift+P` lalu `Python: Select Interpreter`, atau muat ulang jendela |
| `sha256sum` melaporkan `FAILED` | Berkas rusak saat unduh | Unduh ulang berkas yang bersangkutan |
| `git status` menunjukkan `results/eda/...` berubah setelah menjalankan skrip | Data yang dipakai berbeda dari data proyek | Verifikasi data (bagian 4.7), lalu jalankan ulang |

Jika masalah belum teratasi, kirim ke grup: sistem operasi Anda, keluaran `python --version`, dan pesan galat lengkapnya.

---

## 13. Dataset, lisensi, dan sitasi

**Dataset.** [Sleep-EDF Database Expanded v1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/), PhysioNet, DOI [10.13026/C2X676](https://doi.org/10.13026/C2X676). Lisensi dataset: *Open Data Commons Attribution License v1.0*. Dataset tidak disertakan di repositori ini; gunakan sesuai ketentuan lisensi tersebut dan kutip sumbernya.

**Sitasi yang diminta penyedia dataset:**

> B Kemp, AH Zwinderman, B Tuk, HAC Kamphuisen, JJL Oberye. Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE-BME* 47(9):1185-1194 (2000).

Sitasi standar PhysioNet tercantum di halaman dataset.

**Lisensi kode.** Belum ditentukan oleh pemilik repositori. Sampai ada berkas lisensi, kode ini hanya untuk keperluan akademik proyek ini.

---

## 14. Penulis

Kelompok 8, mata kuliah *Deep Learning* (IF542-F), Informatika, Universitas Multimedia Nusantara:
- Jap Feodrian Calvin (NIM 00000083500), pemilik repositori
- Alya Virgia Aurelline (NIM 00000111025)
- Rio Hawari Putra Hakim (NIM 00000109470)
