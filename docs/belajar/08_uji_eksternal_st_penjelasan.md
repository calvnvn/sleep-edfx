# Notebook 08: Uji Eksternal pada Sleep Telemetry, Bahan Presentasi

Dokumen ini untuk tim yang akan mempresentasikan `notebooks/08_uji_eksternal_st.ipynb`. Istilah mengikuti tabel istilah di notebook 01.

---

## 1. Pesan utama

1. **Model tetap akurat di luar data latihnya.** Dilatih hanya pada SC, model mencapai hasil berikut di ST:

   | | ST | Validasi silang SC-78 |
   |---|---|---|
   | MF1 | 79,0 ± 0,5 | 78,0 ± 0,6 |
   | κ | 0,761 | 0,774 |

2. **Angka ST yang sedikit lebih tinggi berasal dari umur, bukan dari model yang lebih baik.** Subjek ST lebih muda (median 35 vs 57 tahun). Pada kelompok umur yang sama, hasilnya setara (18–39 tahun: 80,4 vs 80,4). Jadi model **tidak kehilangan akurasi**.
3. **Temazepam tidak menurunkan akurasi, tetapi menggeser kesalahan.** Selisih MF1 +2,3 poin (*p* = 0,18). Di balik angka itu, REM lebih sering tertukar dengan N2 (sensitivitas REM 85% → 77%), sedangkan N3 lebih mudah dikenali (81% → 89%).
4. **EOG dan EMG tetap membantu meskipun skalanya bergeser.** Model dengan semua sinyal unggul +3,2 poin per subjek atas model EEG saja, membaik pada 20 dari 22 subjek. Ini satu-satunya selisih yang terbukti setelah koreksi Holm (*p* = 0,0004).
5. **CNN unggul +1,9 poin atas GBDT,** tetapi belum terbukti setelah koreksi (*p* = 0,14). Hasil ini sejalan dengan SC-78.

## 2. Posisi dalam proyek

Notebook 03–06 hanya menguji di dalam SC, dan konfigurasi model dipilih pada sebagian subjek SC. Notebook 08 adalah **uji akhir pada data yang tidak pernah dipakai untuk keputusan apa pun**. Data ST sudah diolah setara di notebook 07.

**Mengapa model harus dilatih ulang.** Validasi silang SC-78 (notebook 05) hanya menyimpan prediksi per *fold*, bukan bobot model. Karena itu dilatih satu model akhir per *seed* pada seluruh SC.

```
SC: 70 subjek latih + 8 subjek validasi  →  3 model (CNN semua sinyal, CNN EEG saja, GBDT)  →  prediksi 44 malam ST  →  analisis
```

**Pengaturan dibekukan.** Semua pengaturan sama dengan notebook 04–05, dan tidak ada yang disetel memakai ST.

## 3. Alur presentasi

| Urutan | Yang ditampilkan | Yang diucapkan | Angka kunci |
|---|---|---|---|
| 1 | Tabel hasil keseluruhan (E) | Tidak ada model yang turun di ST | CNN 79,0; GBDT 77,6; EEG saja 75,9 |
| 2 | Tabel kelompok umur (F) | Angka ST lebih tinggi karena subjeknya lebih muda; pada umur yang sama setara | 80,4 vs 80,4; 73,0 vs 72,7 |
| 3 | Grafik placebo vs temazepam (H) | Obat tidak menurunkan akurasi; perbedaan antarsubjek jauh lebih besar | +2,33 [−1,06; +5,68], *p* = 0,18 |
| 4 | Matriks konfusi (I) | Di balik MF1 yang tetap, REM tertukar ke N2 | REM 85 → 77%; N3 81 → 89% |
| 5 | Tabel komposisi tahap (I) | Jika dipakai untuk riset obat, model akan bias ke "REM berkurang" | REM: pakar +0,3, model −1,5 |
| 6 | Tabel uji berpasangan (H) | EOG dan EMG tetap berguna; CNN vs GBDT belum terbukti | +3,17 (Holm 0,0004); +1,91 (Holm 0,14) |

## 4. Penjelasan per bagian

### A–B. Pengaturan dan data

Ada dua varian CNN dengan pengaturan beku yang sama:

```python
CONFIG = dict(seq_len=20, train_stride=10, batch_size=32, lr=1e-3, weight_decay=1e-4,
              max_epochs=30, patience=6, grad_clip=1.0, dropout=0.3, val_fraction=0.1, loss="ce")
VARIANTS = {"full": {},                                         # EEG, EOG, EMG
            "eeg":  {"model": dict(eog=False, emg=False)}}      # EEG saja
```

Pembagian datanya sebagai berikut:
- **Latih:** 70 subjek SC (137 rekaman).
- **Validasi:** 8 subjek SC, dipilih acak dengan aturan yang sama seperti validasi silang. Data ini hanya dipakai untuk *early stopping*.
- **Uji:** 22 subjek ST (42.405 *epoch* berlabel).

**Hal yang perlu diakui.** Model akhir dilatih pada 70 subjek, sedikit lebih banyak daripada tiap *fold* SC-78 (sekitar 63). Perbandingan dengan SC-78 jadi sedikit menguntungkan model akhir.

### C. Pelatihan model akhir

Setiap model dilatih sekali per *seed*. Bobotnya disimpan, sehingga menjalankan ulang notebook tidak melatih ulang:

```python
def final_model(variant, seed):
    """Latih pada subjek latih SC (early stopping pada subjek validasi), atau muat bobot tersimpan."""
    ...
    model, history, val_mf1, best_epoch = sd.train_fold(train_recs, val_recs, cfg, seed=seed)
    torch.save(dict(state=model.state_dict(), config=key, val_mf1=val_mf1, ...), path)

for variant in VARIANTS:
    for seed in [0, 1, 2]:
        model, info = final_model(variant, seed)
        probs[(variant, seed)] = sd.predict_probs(model, st_records, seq_len=20)
```

| Model | MF1 validasi | Putaran terbaik | Waktu per *seed* |
|---|---|---|---|
| CNN, semua sinyal | 73,7–74,8 | 7–12 | 6,8–10,1 menit |
| CNN, EEG saja | 72,7–74,4 | 8–15 | 5,1–8,0 menit |

Total waktu GPU sekitar 45 menit.

### D. *Baseline* GBDT

Fungsi fitur notebook 03 disalin tanpa perubahan, dan kesamaannya diperiksa pada satu rekaman SC. GBDT dilatih pada data latih yang sama dalam 78 detik. Sebagian fitur tidak terdefinisi pada *epoch* ST yang EEG-nya datar, tetapi semua *epoch* itu berlabel abaikan.

**Mengapa GBDT tetap diikutkan.** Jika CNN dan GBDT sama-sama bertahan (atau sama-sama turun) di ST, penyebabnya ada pada data, bukan pada jenis model.

### E. Kinerja keseluruhan

| Model | MF1 SC-78 | MF1 ST | Placebo | Temazepam | κ SC-78 | κ ST |
|---|---|---|---|---|---|---|
| CNN, semua sinyal | 78,0 ± 0,6 | **79,0 ± 0,5** | 78,2 | 79,7 | 0,774 | 0,761 |
| CNN, EEG saja | – | 75,9 ± 1,2 | 75,6 | 76,1 | – | 0,714 |
| *Baseline* GBDT | 76,5 | 77,6 | 77,6 | 77,5 | 0,739 | 0,739 |

**Makna.** Urutan model sama dengan di SC, dan malam temazepam tidak lebih sulit bagi model mana pun. Bagian F memeriksa apakah ST hanya lebih "mudah".

### F. Pembanding seusia

| Umur | Subjek SC / ST | CNN SC-78 | CNN ST | GBDT SC-78 | GBDT ST |
|---|---|---|---|---|---|
| 18–39 | 20 / 12 | 80,4 | 80,4 | 79,0 | 78,4 |
| 40–59 | 21 / 6 | 72,7 | 73,0 | 73,2 | 70,1 |
| 60–79 | 21 / 4 | 72,4 | 76,5 | 71,2 | 76,0 |

**Makna.** Dalam kelompok umur yang sama, kinerja CNN di ST setara dengan di SC. Kesimpulan yang tepat adalah "tidak turun", bukan "lebih baik di ST". Kelompok 60–79 di ST hanya berisi 4 subjek.

### G. Kinerja per tahap

| F1 CNN semua sinyal | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| SC-78 | 93,2 | 52,7 | 85,0 | 73,7 | 85,6 |
| ST seluruhnya | 83,9 | 55,9 | 86,6 | 80,8 | 87,6 |

**Makna.**
- **Wake lebih sulit di ST.** Di ST, Wake hanya sekitar 10% *epoch* (di SC sekitar sepertiga), dan kelas yang jarang lebih mudah kehilangan *precision*.
- **REM paling bergantung pada EOG dan EMG.** Tanpa keduanya, F1-REM turun 7,8 poin (ke 79,8). Ini sesuai fisiologi: REM dikenali dari gerakan mata cepat dan lumpuhnya otot.

### H. Placebo vs temazepam, berpasangan per subjek

Setiap subjek punya kedua malam, jadi selisih dihitung **di dalam** subjek yang sama. Lima perbandingan dikoreksi bersama dengan metode Holm:

```python
TESTS = {"temazepam - placebo, CNN":      ("full temazepam", "full placebo"),
         "temazepam - placebo, CNN EEG":  ("eeg temazepam",  "eeg placebo"),
         "temazepam - placebo, GBDT":     ("gbdt temazepam", "gbdt placebo"),
         "CNN - GBDT (ST)":               ("full all", "gbdt all"),
         "CNN - CNN EEG saja (ST)":       ("full all", "eeg all")}
paired = pd.DataFrame({n: sd.paired(per_subject[a], per_subject[b]) for n, (a, b) in TESTS.items()}).T
paired["p (Holm)"] = sd.holm(paired["p"])
```

| Perbandingan | Selisih | Interval 95% | Subjek membaik | *p* | *p* (Holm) |
|---|---|---|---|---|---|
| Temazepam − placebo, CNN | +2,33 | −1,06 sampai +5,68 | 13/22 | 0,18 | 0,53 |
| Temazepam − placebo, CNN EEG saja | +1,04 | −2,54 sampai +4,51 | 12/22 | 0,52 | 1,00 |
| Temazepam − placebo, GBDT | +0,41 | −2,97 sampai +3,80 | 13/22 | 0,85 | 1,00 |
| CNN − GBDT | +1,91 | +0,41 sampai +3,68 | 14/22 | 0,036 | 0,14 |
| CNN semua sinyal − EEG saja | **+3,17** | **+1,92 sampai +4,45** | **20/22** | **0,00008** | **0,0004** |

**Cara membaca.**
- Ketiga selisih obat positif, tetapi intervalnya mencakup nol. MF1 per subjek berkisar sekitar 48–93, jauh lebih lebar daripada efek obat.
- Satu subjek (53 tahun) sulit bagi semua model di kedua malam. Masalahnya ada pada rekaman subjek itu, bukan pada obat.
- Selisih sinyal (+3,17) lebih besar daripada di 20 subjek SC (sekitar 1,2 poin, notebook 06). Pergeseran skala EOG/EMG di notebook 07 tidak merusak model. Dugaannya, model memakai pola relatif di dalam rekaman, bukan nilai mutlaknya.

### I. Di mana kesalahan berpindah

Matriks konfusi CNN per kondisi (persen per baris, rerata tiga *seed*):

| Tahap sebenarnya | Placebo | Temazepam |
|---|---|---|
| REM dikenali sebagai REM | 85% | 77% |
| REM ditebak N2 | 11% | 21% |
| N3 dikenali sebagai N3 | 81% | 89% |

Perubahan porsi tahap dari placebo ke temazepam (poin persentase):

| | Wake | N1 | N2 | N3 | REM |
|---|---|---|---|---|---|
| Pakar | −2,6 | −2,1 | +3,9 | +0,5 | +0,3 |
| CNN | −3,3 | −1,9 | +5,9 | +0,7 | −1,5 |
| GBDT | −2,8 | −2,3 | +5,0 | +1,6 | −1,5 |

**Makna.**
1. **Model menangkap arah efek obat pada Wake, N1, dan N2,** tetapi melebihkan kenaikan N2.
2. **Model menunjukkan REM berkurang padahal pakar tidak.** Dugaan penyebabnya adalah *spindle* yang lebih kuat di bawah temazepam (notebook 07). *Spindle* adalah penanda khas N2, sehingga *epoch* REM yang memuatnya terbaca sebagai N2. Dugaan ini belum diuji.
3. **GBDT melakukan kesalahan yang sama,** jadi ini sifat data, bukan kelemahan khusus CNN.
4. **Implikasi praktis.** Model aman untuk *staging* umum, tetapi belum cocok untuk mengukur efek obat tidur pada REM.

## 5. Keterbatasan yang perlu diakui

1. **Sampel kecil.** Dengan 22 subjek, interval efek obat selebar sekitar ±3,4 poin, sehingga efek kecil tidak terdeteksi.
2. **"Eksternal" hanya dalam arti perangkat, kondisi, dan subjek.** Basis data, kanal, dan aturan penilaian pakar (Rechtschaffen dan Kales) masih sama. Pusat tidur lain mungkin memberi hasil lain.
3. **Komposisi kelas berbeda antara placebo dan temazepam,** jadi selisih MF1 antarkondisi ikut dipengaruhi proporsi tahap.
4. ***Early stopping* memakai hanya 8 subjek validasi,** sehingga titik hentinya berisik (putaran 7–15).
5. **Penjelasan REM → N2 lewat *spindle* masih dugaan.**
6. **Kelompok umur 60–79 di ST hanya berisi 4 subjek.**

## 6. Antisipasi pertanyaan

**Mengapa skor di ST lebih tinggi daripada di SC? Apakah ada kebocoran?** Tidak ada subjek ST di data latih maupun validasi. Skor lebih tinggi karena subjek ST lebih muda. Pada umur yang sama, skornya setara (bagian F).

**Mengapa tidak *fine-tune* model pada ST?** Tujuannya mengukur generalisasi tanpa adaptasi. Setelah *fine-tune*, ST tidak lagi menjadi uji independen. Lagi pula, hasilnya tidak menunjukkan penurunan yang perlu diperbaiki.

**Mengapa obat tidak menurunkan akurasi kalau REM memburuk?** Karena N3 dan N2 membaik pada malam yang sama, sehingga MF1 keseluruhan tetap. Inilah alasan analisis per tahap diperlukan.

**Jika EOG/EMG bergeser, mengapa model lengkap justru unggul?** Normalisasi dilakukan per rekaman, sehingga model melihat perubahan relatif di dalam satu malam, misalnya EMG turun saat REM. Pola relatif ini tetap ada di ST (AUC Wake vs REM 0,98–0,99).

**Apakah CNN lebih baik daripada GBDT?** Pada kedua data, CNN unggul (+1,1 poin di SC-78 dan +1,9 di ST), tetapi keduanya belum terbukti secara statistik. Keunggulan yang konsisten di dua data lebih meyakinkan daripada satu angka, tetapi tetap bukan bukti.

**Mengapa memakai rerata tiga *seed* per subjek?** Agar variasi pelatihan tidak tercampur dengan variasi antarsubjek dan antarmalam yang sedang diuji.

## 7. Lampiran

**Fungsi di `src/sleep_dl.py`:** `load_records`, `train_fold`, `predict_probs`, `SleepNet`, `summarise`, `per_subject_mf1`, `paired`, `holm`.

**Berkas:**

| Berkas | Isi |
|---|---|
| `results/tables/08_st_metrics.csv`, `08_st_runs.csv` | MF1, κ, F1 per tahap per model dan per *seed* |
| `results/tables/08_st_age_groups.csv` | MF1 per kelompok umur, SC-78 vs ST |
| `results/tables/08_st_per_subject.csv` | MF1 per subjek per kondisi |
| `results/tables/08_st_paired_tests.csv` | Lima uji berpasangan |
| `results/tables/08_st_stage_mix.csv` | Komposisi tahap menurut pakar dan model |
| `results/tables/08_final_models.csv` | Ringkasan pelatihan model akhir |
| `results/figures/08_st_placebo_vs_temazepam.png`, `08_st_confusion.png` | Grafik |
| `data/processed/final_models/*.pt`, `data/processed/st_predictions.npz` | Bobot dan prediksi (diabaikan git) |

**Keputusan:** K9 (uji eksternal), K6/K7 (konfigurasi beku), K8 (varian EEG saja).

**Rujukan:** notebook 03 (*baseline*), 05 (SC-78), 06 (ablasi), 07 (pengolahan ST).
