# Notebook 07: *Pre-processing* Sleep Telemetry, Bahan Presentasi

Dokumen ini untuk tim yang akan mempresentasikan `notebooks/07_preprocessing_st.ipynb`. Istilah mengikuti tabel istilah di notebook 01.

---

## 1. Pesan utama

1. **ST adalah satu-satunya data uji yang benar-benar baru.** Sleep Telemetry (ST) tidak pernah dipakai untuk melatih maupun memilih model. Datanya 44 malam dari 22 subjek: satu malam placebo dan satu malam temazepam (obat tidur) per subjek, dengan urutan diacak.
2. **Pengolahan ST identik dengan SC.** Kodenya dibuktikan setara dengan memproses ulang satu rekaman SC. Hasilnya sama dengan data olahan notebook 02 (label dan EMG identik, selisih EEG/EOG paling besar 0,0078).
3. **Satu langkah baru: tiruan *envelope* EMG.** Perangkat SC menyimpan EMG sebagai selubung 1 Hz, sedangkan ST menyimpannya mentah 100 Hz. Rantai olahan perangkat SC dikerjakan ulang di perangkat lunak.
4. **Pemeriksaan kesetaraan menunjukkan:**
   - EEG ST dan SC setara.
   - EOG dan EMG masih informatif, tetapi skalanya bergeser.
   - Karena itu notebook 08 juga memakai model pembanding **EEG saja**.
5. **Efek obat terlihat langsung di data.** Pada N2, temazepam hampir menggandakan daya pita *spindle* (12–15 Hz), dari 3,1% ke 5,5%. Menurut pakar, Wake dan N1 juga berkurang.

## 2. Posisi dalam proyek

Notebook 02 mengolah SC dan notebook 03–06 melatih serta menguji model di SC. Notebook 07 menyiapkan ST agar model dapat diuji tanpa dilatih ulang (*zero-shot*). Notebook 08 memakai hasilnya.

**Mengapa harus diperiksa dulu.** Jika pengolahan ST tidak setara dengan SC, penurunan kinerja di notebook 08 tidak bisa dibedakan antara efek perangkat dan efek obat. Karena itu kesetaraan diperiksa sebelum model menyentuh data ST.

```
Tabel subjek (kondisi obat)  →  label + trimming  →  filter, envelope EMG, normalisasi  →  simpan  →  cek kesetaraan SC vs ST
           B                          C                          A, D                        D                 E
```

## 3. Alur presentasi

| Urutan | Yang ditampilkan | Yang diucapkan | Angka kunci |
|---|---|---|---|
| 1 | Kode *envelope* EMG (A) | ST menyimpan EMG mentah, jadi olahan perangkat SC ditiru | HP 16 Hz → nilai mutlak → LP 0,7 Hz → rata-rata per detik |
| 2 | Hasil pemeriksaan SC4001E (A) | Kode ini menghasilkan data SC yang sama persis | Selisih maks. 0,0078 (pembulatan 16-bit) |
| 3 | Tabel komposisi tahap (C) | Menurut pakar, temazepam membuat tidur lebih stabil | Wake 11,3 → 8,5%; N2 44,8 → 48,7% |
| 4 | Grafik spektrum SC vs ST (E) | EEG setara; puncak *spindle* naik di bawah temazepam | *Sigma* N2: 2,0 / 3,1 / 5,5% |
| 5 | Tabel EMG (E) | EMG ST tetap memisahkan Wake dari REM, tetapi skalanya bergeser | AUC 0,88 vs 0,98; median Wake 0,28 vs 1,48 |

## 4. Penjelasan per bagian

### A. Aturan pengolahan dan *envelope* EMG

Aturan dari notebook 02 dipakai ulang tanpa perubahan:
- pemotongan ke periode tidur ±30 menit;
- *band-pass* 0,3–35 Hz pada EEG dan EOG;
- normalisasi *robust* per rekaman, dipotong pada ±20 IQR;
- `arcsinh` pada EMG.

**Langkah baru.** Header berkas SC mencatat bahwa perangkat kaset mengolah EMG sebelum menyimpannya. Rantai yang sama ditulis ulang:

```python
sos_emg_hp = signal.butter(4, 16.0, btype="highpass", fs=100, output="sos")
sos_emg_lp = signal.butter(2, 0.7, btype="lowpass", fs=100, output="sos")

def emg_envelope(x):
    """EMG mentah 100 Hz -> envelope 1 Hz: high-pass 16 Hz, nilai mutlak, low-pass 0,7 Hz, rata-rata per detik."""
    hp = signal.sosfiltfilt(sos_emg_hp, x.astype(np.float64))
    env = signal.sosfiltfilt(sos_emg_lp, np.abs(hp))
    n = len(env) // FS
    return env[:n * FS].reshape(n, FS).mean(axis=1).astype(np.float32)
```

**Bukti kesetaraan kode.** Fungsi pengolahan yang sama dijalankan pada satu rekaman SC (dengan `raw_emg=False`, karena EMG SC sudah berupa *envelope*), lalu dibandingkan dengan data olahan notebook 02:

```python
fresh = preprocess_record(sc_psg, sc_hyp, raw_emg=False)
with np.load(SC_CACHE / "SC4001E.npz") as z:
    assert np.array_equal(z["labels"], fresh["labels"])
    assert np.allclose(z["emg"], fresh["emg"]) and err < 0.01     # err = 0,0078
```

**Makna.** Perbedaan ST dan SC yang muncul di bagian E berasal dari data, bukan dari kode.

### B. Kondisi obat per malam

Nama berkas hanya memuat nomor malam, sedangkan urutan obat diacak antarsubjek. Kondisi diambil dari tabel subjek resmi (`ST-subjects.xls`):

```python
condition = int(night == s.temazepam_night)     # 0 = placebo, 1 = temazepam
```

**Keluaran.**
- Placebo jatuh pada malam pertama untuk 12 subjek dan malam kedua untuk 10 subjek. Urutan ini hampir seimbang, jadi efek malam pertama di laboratorium tidak banyak tercampur dengan efek obat.
- Pada 7 subjek, umur di header berkas satu tahun lebih muda daripada di tabel. Umur dari tabel yang dipakai.

### C. Label dan komposisi tahap

Sebanyak 44.157 *epoch* berada di dalam jendela tidur. Semua jumlah per tahap cocok dengan hitungan notebook 01, yang memakai kode terpisah.

| Kondisi | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| Placebo | 11,3 | 9,6 | 44,8 | 14,8 | 19,5 |
| Temazepam | 8,5 | 7,6 | 48,7 | 15,4 | 19,8 |

**Makna.** Komposisi kelas berbeda antarkondisi, jadi MF1 placebo dan temazepam tidak sepenuhnya sebanding. Hal ini perlu diingat di notebook 08.

### D. Pengolahan dan penyimpanan

Ada satu aturan tambahan untuk ST: *epoch* yang EEG-nya datar (sinyal hilang) diberi label abaikan. *Epoch* itu tetap ada di urutan sebagai konteks waktu.

```python
flat = d["eeg"][:, 0].std(axis=1) < 0.05              # ambang yang sama dengan QC notebook 02
d["labels"] = np.where(flat, IGNORE, d["labels"])
```

**Keluaran.**
- 44 berkas (800 MB) diproses dalam sekitar 40 detik.
- Ada 1.260 *epoch* datar, hampir semuanya di tepi malam. Hanya 62 yang tadinya berlabel Wake.
- Tersisa **42.405 *epoch* berlabel**: 21.157 placebo dan 21.248 temazepam.

### E. Pemeriksaan kesetaraan SC dan ST

Hingga 30 *epoch* acak per tahap per rekaman diambil dari SC dan ST. Dari sampel itu dibandingkan spektrum EEG/EOG serta nilai EMG.

| EMG | AUC Wake vs REM | Median Wake | Median REM |
|---|---|---|---|
| SC | 0,88 | 0,28 | −0,53 |
| ST placebo | 0,98 | 1,48 | −0,33 |
| ST temazepam | 0,99 | 1,64 | −0,33 |

| Porsi daya pada N2 (%) | SC | ST placebo | ST temazepam |
|---|---|---|---|
| EEG *sigma* 12–15 Hz | 2,0 | 3,1 | 5,5 |
| EOG 10–30 Hz | 6,5 | 9,6 | 15,6 |

**Cara membaca dan makna.**
1. **EEG setara.** Spektrum ST berimpit dengan SC di semua tahap. Satu-satunya perbedaan jelas adalah puncak *spindle*. Puncak ini adalah efek benzodiazepin yang sudah dikenal, jadi justru merupakan efek obat yang ingin diuji, bukan kesalahan pengolahan.
2. **EOG bergeser.** Aktivitas cepat EOG ST lebih tinggi di semua tahap.
3. **EMG tetap informatif tetapi skalanya bergeser.** Pemisahan Wake dari REM bahkan lebih tajam di ST. Namun nilai Wake lima sampai enam kali lebih jauh dari median rekaman, jadi bagi model EMG Wake di ST tampak "lebih ekstrem" daripada yang pernah dilihatnya.
4. **Konsekuensi.** Kesetaraan penuh hanya terpenuhi pada EEG. Karena itu notebook 08 menambahkan model **EEG saja** sebagai pembanding.

## 5. Keterbatasan yang perlu diakui

1. **Tiruan *envelope* tidak identik dengan perangkat kaset.** Orde filter asli dan cara perangkat mengambil satu nilai per detik tidak diketahui. Selain itu, ST hanya memuat frekuensi sampai 50 Hz.
2. **Kesetaraan distribusi tidak menjamin perilaku model sama.** Jawaban sebenarnya baru diperoleh di notebook 08.
3. **ST dan SC berbeda juga dalam hal lain:** umur subjek (ST lebih muda) dan protokol (laboratorium vs rumah).

## 6. Antisipasi pertanyaan

**Mengapa tidak menormalkan ulang EMG ST agar skalanya sama dengan SC?** Normalisasi semacam itu memerlukan pengetahuan tentang distribusi ST per tahap, yaitu memakai label data uji. Pengolahan dibuat identik dengan SC dan tidak disetel pada ST.

**Mengapa pembandingnya EEG saja, bukan EEG + EOG?** Rencana awalnya EEG + EOG. Pemeriksaan di bagian E menunjukkan EOG juga bergeser, jadi hanya EEG yang memenuhi syarat sebagai pembanding "bebas pergeseran perangkat".

**Apakah 62 *epoch* Wake yang dibuang mengubah hasil?** Jumlahnya 0,15% dari *epoch* berlabel. *Epoch* itu tidak punya sinyal EEG, sehingga tahapnya tidak dapat ditentukan oleh model mana pun.

**Apakah *spindle* yang lebih kuat bukan artefak perangkat?** Puncak itu hanya naik tajam pada malam temazepam, sedangkan ST placebo dekat dengan SC. Pola ini sesuai efek benzodiazepin, bukan efek perangkat yang seharusnya sama di kedua malam.

## 7. Lampiran

**Berkas:**

| Berkas | Isi |
|---|---|
| `data/processed/st/*.npz` | 44 rekaman olahan, format sama dengan SC ditambah `condition` (diabaikan git) |
| `results/tables/07_st_manifest.csv` | Kondisi, umur, jenis kelamin, jumlah *epoch*, tanda mutu per rekaman |
| `results/figures/07_st_vs_sc_spectra.png` | Spektrum EEG/EOG per tahap, SC vs ST |

**Keputusan:** K9 (uji eksternal ST), K4 (normalisasi EMG), K1 (*trimming*).

**Rujukan:** notebook 01 (istilah dan hitungan *epoch*), 02 (pengolahan SC), 08 (uji model).
