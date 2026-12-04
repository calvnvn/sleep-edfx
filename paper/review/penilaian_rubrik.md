# Penilaian mandiri terhadap rubrik dan baca ulang alur (Tahap 4.5–4.6)

Diperbarui: 3 Desember 2026. Bahan: `latex/main.pdf` (13 halaman, isi sampai halaman 12) sesudah perbaikan Tahap 4.4.

## 1. *Complexity of the project* (bobot 40%)

Pertanyaan runbook: apakah kompleksitas tampak jelas dalam dua halaman pertama dan di tabel skala eksperimen?

| Unsur kompleksitas (runbook §2) | Hlm. 1 (abstrak) | Hlm. 2 (Pendahuluan, Tabel 1) | Penilaian |
|---|---|---|---|
| Tiga himpunan data, subjek, rekaman, *epoch* | 78 + 22 subjek | Tabel 1: SC-78, SC-20, ST; 153/44 rekaman; 237.874 *epoch* | Terlihat |
| Tiga modalitas sinyal | EEG, EOG, EMG | Tabel 1: empat kanal | Terlihat |
| *Pipeline pre-processing* bertahap | – | **Ditambahkan** ke Tabel 1 (label, *trimming*, filter, *robust scaling*, arcsinh EMG, pemeriksaan mutu, tiruan EMG ST) | Sebelumnya tidak terlihat; kini terlihat |
| Arsitektur multi-cabang | CNN multi-cabang + Bi-LSTM | **Ditambahkan** ke Tabel 1 (3 cabang, Bi-LSTM 2 lapis, 1.089.477 parameter) | Sebelumnya hanya di Bagian 3; kini terlihat |
| Jumlah model yang dilatih | – | Tabel 1: 656 + 131, **total 787** (ditambahkan) | Terlihat |
| Ablasi terkontrol | −2,34 tanpa Bi-LSTM | Kontribusi 1; Tabel 1 baris "Eksperimen" (ditambahkan) | Terlihat |
| Eksperimen kebocoran | +10,2 poin | Celah validasi, P3, kontribusi 2, Tabel 1 | Terlihat |
| Uji eksternal *zero-shot* | 79,0; +3,17 EOG/EMG; REM → N2 | Celah generalisasi, P4, kontribusi 3, Tabel 1 | Terlihat |
| Statistik per subjek dan Holm | Wilcoxon, IK *bootstrap*, Holm | Kontribusi 4; Tabel 1: 31 perbandingan, Holm pada 3 keluarga | Terlihat |
| Ketelitian dan hasil negatif | *focal loss* tidak lebih baik; rerata per subjek belum terbukti | Kontribusi 4 ("hasil negatif ikut dilaporkan") | Terlihat, tanpa klaim berlebihan |

**Kesimpulan:** setelah tiga baris ditambahkan ke Tabel 1, semua unsur kompleksitas di runbook terlihat dan terukur dalam dua halaman pertama. Tabel 1 tetap berada di puncak halaman 2 (keputusan ⏸3), dan jumlah halaman tidak berubah. Semua angka baru di tabel lolos `audit_angka.py` (1.044 bilangan, 0 tidak cocok).

**Catatan:** abstrak dipadatkan menjadi 199 kata (ID) dan 200 kata (EN) atas permintaan pengguna. Jumlah *epoch* kini hanya disebut di Tabel 1, dan halaman 1 kini juga memuat awal Pendahuluan.

## 2. Pernyataan kontribusi

| Kontribusi | Didukung di | Lengkap? |
|---|---|---|
| Evaluasi terkontrol komponen (9 lengan, empat faktor, 2×2 *loss*, Holm) | 3.7, 4.3, Tabel 4, Gambar 6 | Ya |
| Pengukuran kebocoran pada konfigurasi yang sama (SC-20, CNN dan GBDT) | 3.7, 4.4, Tabel 4 | Ya; batas satu *seed* disebut di 4.4 dan Keterbatasan |
| Uji eksternal *zero-shot* (pembanding EEG saja dan seusia) | 3.8, 4.5, Tabel 5, Gambar 7 | Ya; perbandingan seusia ditandai deskriptif |
| Pelaporan yang dapat ditafsirkan (per subjek, 3 *seed*, IK, Wilcoxon, Holm, hasil negatif) | 3.6, semua bagian Hasil | Ya |

Keempat kontribusi dijawab berurutan oleh P1–P4 di Diskusi 5.1 dan di Kesimpulan. Tidak ada kontribusi yang diklaim tanpa bukti di Hasil.

## 3. *Project report, presentation and collaboration* (bobot 10%)

- **Laporan:** struktur IMRaD lengkap, 7 gambar, 6 tabel, 31 rujukan (dipangkas dari 44 atas permintaan pengguna), dan bagian Keterbatasan yang eksplisit.
- **Kolaborasi:** bagian Kontribusi Penulis dihapus atas keputusan pengguna (3 Desember 2026), karena tidak wajib. Bukti kolaborasi ditunjukkan lewat pembagian presenter dan penjawab tanya-jawab di presentasi (Tahap 6–7).
- Presentasi dan pembagian presenter dikerjakan di Tahap 6.

## 4. Baca ulang alur (Tahap 4.6)

Naskah dibaca utuh dari halaman 1 sampai 12.

**Yang sudah baik:**
- Lima celah (1) → posisi penelitian (2.6) → empat pertanyaan P1–P4 → kontribusi → Metode → Hasil → jawaban P1–P4 (5.1) → Kesimpulan (P1–P4) membentuk benang merah yang utuh.
- Setiap subbagian Hasil sejajar dengan subbagian Metode (3.6 → 4.1–4.2, 3.7 → 4.3–4.4, 3.8 → 4.5).
- "Plafon realistis" antarpakar di paragraf pertama dijawab kembali di 5.6 ("Generalisasi dan Plafon Antarpakar").
- Transisi antarparagraf memakai penghubung isi ("Kedua hasil uji itu tidak bertentangan", "Kesulitan itu sebagian berkaitan dengan usia", "Akibatnya, komposisi tahap ..."), bukan sekadar urutan.

**Yang diperbaiki pada baca ulang ini:**
1. Judul 5.2 "Mengapa Konteks Waktu Dominan" masih membawa klaim lama yang sudah dilemahkan di Tahap 4.4. Judulnya diganti menjadi "Peran Konteks Waktu".
2. Penanda "secara deskriptif" untuk pergeseran REM → N2 sudah ada di abstrak dan Hasil, tetapi belum ada di P4 (5.1) dan Kesimpulan. Kini ditambahkan, sehingga tingkat klaimnya seragam di seluruh naskah.

**Yang dibiarkan (dengan alasan):**
- Gambar 4 dan 5 tercetak di puncak halaman 7, di atas sisa teks 3.8 dan judul Bagian 4, karena penempatan *float* IEEEtran (`[!t]`). Keduanya berada di halaman yang sama dengan rujukan pertamanya di 4.1–4.2. Hal ini lazim di format IEEE, dan memaksa posisi berisiko menambah ruang kosong. Diperiksa lagi sesudah keputusan panjang naskah.
- Bagian 4 dan 5 dibuka langsung dengan subbagian tanpa kalimat pengantar. Ini konvensi IEEE, dan peta bagian sudah ada di akhir Pendahuluan.

## 5. Butir terbuka untuk pengguna

1. **Panjang:** isi berakhir di halaman 12, sedangkan target ⏸4 sekitar 10 halaman. Pilihannya: (a) pangkas daftar pustaka sesuai permintaan ⏸4, (b) padatkan abstrak dan Diskusi, atau (c) terima panjang sekarang.
2. **Analisis opsional:** lihat `tindak_lanjut.md` §5. Usulan utamanya adalah uji per subjek REM → N2.
3. **Peran anggota** (Tahap 7), untuk melengkapi rubrik kolaborasi.
