"""Tabel slide v2 (PNG) bergaya tabel makalah, palet navy.
Angka disalin dari paper/latex/tabel/*.tex (dibangkitkan buat_tabel.py dari results/tables,
sudah diaudit). Jalankan: python paper/tools/buat_tabel_slide_v2.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "slides" / "v2" / "aset"
S = 2  # skala render (2x ukuran tampil)
F = "C:/Windows/Fonts/arial.ttf"; FB = "C:/Windows/Fonts/arialbd.ttf"; FI = "C:/Windows/Fonts/ariali.ttf"
NAVY = (20, 40, 75); TEKS = (30, 38, 51); ABU = (91, 102, 119)
ZEBRA = (244, 247, 251); SOROT = (220, 231, 245); GARIS = (200, 208, 220)

def tabel(nama, kolom, baris, lebar, fs=24, rata=None, tinggi=None, sorot=(), tebal=(),
          grup=(), catatan=None, fs_cat=None):
    """kolom: [(judul, lebar_relatif)], baris: list of list str; grup: indeks baris
    yang berupa judul kelompok (satu sel membentang)."""
    fs_cat = fs_cat or int(fs * 0.78)
    f = ImageFont.truetype(F, fs * S); fb = ImageFont.truetype(FB, fs * S)
    fi = ImageFont.truetype(FI, fs_cat * S)
    th = tinggi or int(fs * 2.0)
    tot = sum(w for _, w in kolom)
    xs = [0]
    for _, w in kolom:
        xs.append(xs[-1] + w / tot * lebar)
    rata = rata or (["l"] + ["c"] * (len(kolom) - 1))
    tinggi_cat = 0
    if catatan:
        tinggi_cat = int(fs_cat * 1.45 * (catatan.count("\n") + 1) + fs * 0.6)
    H = th * (len(baris) + 1) + tinggi_cat
    im = Image.new("RGB", (int(lebar * S), int(H * S)), "white")
    d = ImageDraw.Draw(im)
    pad = fs * 0.55

    def tulis(x0, x1, y, t, font, warna, r):
        w = d.textlength(t, font=font) / S
        if r == "l":
            x = x0 + pad
        elif r == "r":
            x = x1 - pad - w
        else:
            x = (x0 + x1 - w) / 2
        d.text((x * S, (y + th / 2) * S), t, font=font, fill=warna, anchor="lm")

    d.rectangle([0, 0, lebar * S, th * S], fill=NAVY)
    for j, (k, _) in enumerate(kolom):
        tulis(xs[j], xs[j + 1], 0, k, fb, "white", rata[j])
    for i, b in enumerate(baris):
        y = th * (i + 1)
        if i in grup:
            d.rectangle([0, y * S, lebar * S, (y + th) * S], fill="white")
            d.text((pad * S, (y + th / 2) * S), b[0], font=ImageFont.truetype(FI, fs * S),
                   fill=ABU, anchor="lm")
        else:
            isi = SOROT if i in sorot else (ZEBRA if i % 2 else "white")
            d.rectangle([0, y * S, lebar * S, (y + th) * S], fill=isi)
            for j, t in enumerate(b):
                tulis(xs[j], xs[j + 1], y, t, fb if (i in sorot or (i, j) in tebal) else f,
                      NAVY if i in sorot else TEKS, rata[j])
        d.line([0, (y + th) * S, lebar * S, (y + th) * S], fill=GARIS, width=S)
    d.line([0, (th * (len(baris) + 1)) * S - S, lebar * S, (th * (len(baris) + 1)) * S - S],
           fill=NAVY, width=2 * S)
    if catatan:
        d.multiline_text((pad * S, (th * (len(baris) + 1) + fs * 0.5) * S), catatan, font=fi, fill=ABU,
                         spacing=int(fs_cat * 0.45 * S))
    im.save(OUT / f"{nama}.png")
    print(nama, im.size, "tampil", lebar, "x", H)


# T1 Himpunan data (Tabel 1 makalah)
tabel("t_data",
      [("Data", 1.0), ("Rekaman", 1.0), ("Subjek", 0.9), ("Usia (th)", 1.0), ("Durasi rerata", 1.25),
       ("Epoch berlabel", 1.3), ("W / N1 / N2 / N3 / REM (%)", 2.6), ("Peran", 1.9)],
      [["SC-78", "153", "78", "25–101", "22,7 jam", "195.469", "33,7 / 11,0 / 35,4 / 6,7 / 13,2", "Validasi silang (utama)"],
       ["SC-20", "39", "20", "25–34", "22,9 jam", "42.307", "19,6 / 6,6 / 42,1 / 13,5 / 18,2", "Pengembangan, ablasi"],
       ["ST", "44", "22", "18–79", "8,6 jam", "42.405", "9,8 / 8,6 / 46,8 / 15,1 / 19,7", "Uji eksternal (tidak dilatih)"]],
      1760, fs=25, rata=["l", "c", "c", "c", "c", "c", "c", "l"],
      catatan="SC-20 = 20 subjek pertama SC-78. Porsi kelas dihitung sesudah trimming ±30 menit. ST: 22 subjek × 2 malam (plasebo dan temazepam).")

# T2 Hasil utama (Tabel 2 makalah)
tabel("t_hasil_utama",
      [("Data", 0.8), ("Model", 1.75), ("Akurasi", 1.15), ("Macro-F1", 1.15), ("κ", 1.25),
       ("F1-W", 0.72), ("F1-N1", 0.72), ("F1-N2", 0.72), ("F1-N3", 0.72), ("F1-REM", 0.78),
       ("Δ MF1 [IK 95%]", 2.0), ("Lebih baik", 0.95), ("p", 0.7)],
      [["SC-20", "GBDT", "84,1", "79,2", "0,784", "89,8", "49,3", "86,8", "83,6", "86,5", "", "", ""],
       ["", "CNN + Bi-LSTM", "85,1 ± 0,1", "80,1 ± 0,4", "0,795 ± 0,001", "91,0", "53,0", "87,2", "82,0", "87,2", "+0,64 [−0,52; 2,07]", "12/20", "0,475"],
       ["SC-78", "GBDT", "80,7", "76,5", "0,739", "91,8", "51,0", "81,5", "74,6", "83,5", "", "", ""],
       ["", "CNN + Bi-LSTM", "83,6 ± 0,4", "78,0 ± 0,6", "0,774 ± 0,005", "93,2", "52,7", "85,0", "73,7", "85,6", "+1,06 [−0,26; 2,29]", "48/78", "0,005"]],
      1800, fs=23, sorot=(1, 3), rata=["l", "l"] + ["c"] * 11,
      catatan="Validasi silang per subjek (SC-20: 20 fold, SC-78: 10 fold). CNN: rerata ± simpangan baku 3 seed. Δ: selisih macro-F1 per subjek (CNN − GBDT), IK bootstrap 95%;\nLebih baik: jumlah subjek dengan MF1 CNN > GBDT; p: uji Wilcoxon berpasangan. Sumber: notebook 03, 04, 05.")

# T3 Literatur (Tabel 6 makalah)
tabel("t_literatur",
      [("Model", 3.2), ("Masukan", 2.2), ("Fold", 0.8), ("Macro-F1", 1.2), ("κ", 1.0), ("F1-N1", 1.0)],
      [["DeepSleepNet ᵃ", "Fpz-Cz", "20", "71,8", "0,70", "45,0"],
       ["SleepTransformer", "Fpz-Cz", "10", "74,3", "0,743", "40,4"],
       ["AttnSleep ᶜ", "Fpz-Cz", "20", "75,1", "0,74", "42,0"],
       ["SeqSleepNet, 3 epoch ᵃ", "Fpz-Cz", "20", "76,3", "0,76", "46,0"],
       ["Baseline GBDT (kami)", "EEG² + EOG + EMG", "10", "76,5", "0,739", "51,0"],
       ["EEGSNet ᶜ", "Fpz-Cz", "20", "77,26", "0,77", "50,03"],
       ["MMASleepNet", "EEG² + EOG + EMG", "10", "77,60", "0,761", "49,05"],
       ["CNN + Bi-LSTM (kami)", "EEG² + EOG + EMG", "10", "78,0", "0,774", "52,7"],
       ["AttnSleep, 3 epoch ᶜ", "Fpz-Cz", "20", "78,1", "0,77", "47,4"],
       ["XSleepNet2", "Fpz-Cz + EOG", "10", "78,7", "0,778", "–"],
       ["CMT ᶜ", "Fpz-Cz + EOG", "5", "79,4", "0,785", "54,3"],
       ["SalientSleepNet", "Fpz-Cz + EOG", "20", "79,5", "–", "54,2"]],
      1180, fs=22, sorot=(7,), tebal={(4, 0)}, rata=["l", "l", "c", "c", "c", "c"],
      catatan="SC-78, validasi silang per subjek, urut menurut macro-F1. ᵃ diuji ulang oleh Eldele dkk. (2021).\nᶜ titik henti/hiperparameter dipilih dengan fold uji. EEG²: Fpz-Cz dan Pz-Oz.\nProtokol dan sumber angka berbeda antarbaris.")

# T4 Ablasi (Tabel 4 makalah)
tabel("t_ablasi",
      [("Lengan (SC-20)", 2.7), ("Macro-F1", 1.3), ("Δ [IK 95%]", 2.1), ("Lebih baik", 1.0), ("p", 0.9), ("p Holm", 1.0)],
      [["Referensi: CE, jendela 20 epoch", "80,1 ± 0,4", "", "", "", ""],
       ["Konteks waktu", "", "", "", "", ""],
       ["Tanpa Bi-LSTM (1 epoch)", "77,6 ± 0,1", "−2,34 [−3,43; −1,37]", "3/20", "< 0,001", "< 0,001"],
       ["Jendela 10 epoch", "80,1 ± 0,3", "+0,01 [−0,73; 0,79]", "8/20", "0,674", "1,000"],
       ["Jendela 30 epoch", "80,1 ± 0,8", "−0,03 [−0,76; 0,73]", "10/20", "0,956", "1,000"],
       ["Fungsi loss", "", "", "", "", ""],
       ["CE berbobot", "80,7 ± 0,3", "+0,39 [−0,60; 1,36]", "12/20", "0,498", "1,000"],
       ["Focal loss tanpa bobot", "79,9 ± 0,2", "−0,42 [−1,42; 0,61]", "7/20", "0,522", "1,000"],
       ["Focal loss berbobot", "80,2 ± 0,9", "−0,07 [−1,13; 0,95]", "11/20", "0,927", "1,000"],
       ["Sinyal masukan", "", "", "", "", ""],
       ["EEG Fpz-Cz saja", "78,3 ± 0,4", "−1,75 [−3,21; −0,25]", "7/20", "0,044", "0,352"],
       ["EEG dua kanal", "79,0 ± 0,3", "−1,19 [−2,36; 0,07]", "7/20", "0,070", "0,487"],
       ["EEG + EOG (tanpa EMG)", "79,9 ± 0,1", "−0,11 [−0,93; 0,77]", "8/20", "0,522", "1,000"]],
      1060, fs=21, grup=(1, 5, 9), sorot=(2,), rata=["l", "c", "c", "c", "c", "c"],
      catatan="Δ: selisih MF1 per subjek terhadap referensi (poin), IK bootstrap 95%. Lebih baik: jumlah\nsubjek yang lebih baik dari referensi. p: Wilcoxon; Holm untuk 9 lengan. Sumber: notebook 06.")

# T5 Kebocoran (Tabel 4 bawah)
tabel("t_kebocoran",
      [("Model (SC-20)", 1.9), ("Per subjek", 1.2), ("Acak per epoch", 1.4), ("Selisih", 1.0), ("F1-N1", 1.5), ("κ", 1.6)],
      [["CNN + Bi-LSTM", "80,4", "90,6", "+10,2", "54,2 → 75,4", "0,796 → 0,908"],
       ["GBDT", "79,2", "86,2", "+7,0", "49,3 → 63,6", "0,784 → 0,863"]],
      1100, fs=24, tebal={(0, 3), (1, 3)},
      catatan="Macro-F1 gabungan (%). Data, model, dan hiperparameter sama; hanya cara membagi data uji yang berbeda.\nCNN: satu seed. Sumber: notebook 06.")

# T6 ST (Tabel 5 makalah)
tabel("t_st_metrik",
      [("Model", 1.7), ("MF1 SC-78", 1.1), ("MF1 ST", 1.1), ("Plasebo", 1.1), ("Temazepam", 1.2), ("κ ST", 1.3)],
      [["CNN + Bi-LSTM", "78,0 ± 0,6", "79,0 ± 0,5", "78,2 ± 0,4", "79,7 ± 0,6", "0,761 ± 0,003"],
       ["CNN, EEG saja", "–", "75,9 ± 1,2", "75,6 ± 1,2", "76,1 ± 1,2", "0,714 ± 0,019"],
       ["GBDT", "76,5", "77,6", "77,6", "77,5", "0,739"]],
      1760, fs=24, sorot=(0,))
tabel("t_st_uji",
      [("Perbandingan berpasangan per subjek (ST, 22 subjek)", 3.4), ("Δ MF1 [IK 95%]", 1.6), ("Lebih baik", 0.9), ("p", 0.7), ("p Holm", 0.8)],
      [["CNN + Bi-LSTM − CNN EEG saja", "+3,17 [1,92; 4,45]", "20/22", "< 0,001", "< 0,001"],
       ["CNN + Bi-LSTM − GBDT", "+1,91 [0,41; 3,68]", "14/22", "0,036", "0,144"],
       ["Temazepam − plasebo, CNN + Bi-LSTM", "+2,33 [−1,06; 5,68]", "13/22", "0,176", "0,529"],
       ["Temazepam − plasebo, CNN EEG saja", "+1,04 [−2,54; 4,51]", "12/22", "0,524", "1,000"],
       ["Temazepam − plasebo, GBDT", "+0,41 [−2,97; 3,80]", "13/22", "0,849", "1,000"]],
      1760, fs=24, sorot=(0,), rata=["l", "c", "c", "c", "c"],
      catatan="Model dilatih pada 70 subjek SC (validasi 8 subjek), 3 seed, diuji zero-shot. Holm untuk 5 perbandingan. Sumber: notebook 08.")

# T7 Usia (Tabel 5 bawah)
tabel("t_st_usia",
      [("Kelompok usia", 1.3), ("Subjek SC / ST", 1.3), ("CNN SC-78", 1.1), ("CNN ST", 1.0), ("GBDT SC-78", 1.1), ("GBDT ST", 1.0)],
      [["18–39 tahun", "20 / 12", "80,4", "80,4", "79,0", "78,4"],
       ["40–59 tahun", "21 / 6", "72,7", "73,0", "73,2", "70,1"],
       ["60–79 tahun", "21 / 4", "72,4", "76,5", "71,2", "76,0"]],
      1300, fs=24,
      catatan="Macro-F1 per subjek (%), deskriptif. Kelompok 18–39 di SC-78 berisi usia 25–39. Sumber: notebook 05 dan 08.")

# T8 Hiperparameter (cadangan)
tabel("t_hiperparameter",
      [("Bagian", 1.0), ("Nilai", 3.2)],
      [["Arsitektur", "3 cabang CNN (EEG, EOG dua skala; EMG) + Bi-LSTM 2 lapis, 128 unit/arah; 1.089.477 parameter"],
       ["Masukan", "jendela 20 epoch berurutan (10 menit), keluaran per epoch (many-to-many)"],
       ["Optimasi", "AdamW, laju belajar 0,001, cosine annealing, gradient clipping 1,0"],
       ["Regularisasi", "dropout 0,3"],
       ["Penghentian dini", "macro-F1 subjek validasi, kesabaran 6, maksimal 30 putaran"],
       ["Batch", "32 jendela × 20 epoch"],
       ["Loss", "cross-entropy tanpa bobot (dipilih dari validasi SC-20)"],
       ["Baseline GBDT", "HistGradientBoosting; 33 fitur per epoch ± 2 tetangga = 165 kolom"]],
      1500, fs=25, rata=["l", "l"])

# T9 Skala eksperimen
tabel("t_skala",
      [("Komponen", 1.25), ("Nilai", 3.2)],
      [["Epoch berlabel yang dinilai", "195.469 (SC-78) + 42.405 (ST) = 237.874"],
       ["Model deep learning dilatih", "656 (12 konfigurasi × 3 seed × 10–20 fold)"],
       ["Model GBDT dilatih", "131 (total 787 model)"],
       ["Perbandingan berpasangan", "31 (IK bootstrap 10.000 ulangan, Wilcoxon, Holm)"],
       ["Waktu GPU tercatat", "≈ 20 jam (RTX 3050 6 GB)"]],
      1000, fs=22, rata=["l", "l"])

# T10 Kegagalan per subjek (cadangan)
tabel("t_gagal",
      [("Subjek (usia)", 1.3), ("GBDT", 1.0), ("CNN + Bi-LSTM", 1.3), ("Selisih", 1.0)],
      [["36 (51 tahun)", "67,1", "42,1", "−25,0"],
       ["17 (31 tahun)", "69,5", "54,1", "−15,4"],
       ["25 (56 tahun)", "80,0", "64,7", "−15,3"]],
      1000, fs=25, catatan="Macro-F1 per subjek (%) pada SC-78. Penyebab belum diselidiki. Sumber: notebook 05.")
