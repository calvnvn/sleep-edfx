"""Aset slide v3 (arah A, "navy tegas"): grafik dan tabel dirender ulang dengan gaya seragam.

Semua angka berasal dari results/tables/*.csv (keluaran notebook) atau dari tabel makalah yang
sudah diaudit. Gambar dirender pada 2x ukuran tampil di slide (1920x1080) agar tidak buram.
Huruf: Inter (isi) dan Montserrat (angka besar), lisensi SIL OFL, di paper/slides/v3/fonts.

Jalankan: .venv/Scripts/python paper/tools/buat_aset_v3.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
TAB = ROOT / "results" / "tables"
FONT = ROOT / "paper" / "slides" / "v3" / "fonts"
OUT = ROOT / "paper" / "slides" / "v3" / "aset"
OUT.mkdir(parents=True, exist_ok=True)

# Palet arah A
NAVY = "#14284B"; GELAP = "#0F1F3D"; LANGIT = "#4FA3E0"; LANGIT_MUDA = "#BFDDF4"
TEKS = "#1E2633"; ABU = "#5B6677"; ABU_MUDA = "#A7B0BE"; GARIS = "#E3E8EF"; SOROT = "#EAF2FC"

for f in FONT.glob("*.ttf"):
    fm.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "Inter", "font.size": 17, "axes.edgecolor": ABU_MUDA, "axes.labelcolor": ABU,
    "xtick.color": ABU, "ytick.color": ABU, "text.color": TEKS, "axes.linewidth": 1.0,
    "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
})
DPI = 240  # figsize (inci) x 240; bbox ketat memangkas margin sehingga hasil ±2x ukuran tampil


def koma(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def simpan(fig, nama, transparan=False):
    p = OUT / f"{nama}.png"
    fig.savefig(p, dpi=DPI, transparent=transparan, facecolor="none" if transparan else "white")
    plt.close(fig)
    w, h = Image.open(p).size
    print(f"{nama}: {w}x{h} px (tampil ±{w // 2}x{h // 2})")


# ---------------------------------------------------------------- hero: EEG asli SC4001E
def hero_eeg():
    d = np.load(ROOT / "data" / "processed" / "sc" / "SC4001E.npz")
    lab = d["labels"]
    # tiga epoch N2 berurutan pertama (label 2 = N2)
    i = next(k for k in range(len(lab) - 2) if (lab[k:k + 3] == 2).all())
    eeg = d["eeg"][i:i + 3, 0].astype(np.float32).reshape(-1)  # Fpz-Cz, 90 detik
    eog = d["eog"][i:i + 3].astype(np.float32).reshape(-1)
    t = np.arange(eeg.size) / 100
    fig, ax = plt.subplots(figsize=(19.2, 3.0))
    ax.plot(t, eog * 0.6 - 4.5, color=LANGIT, lw=1.1, alpha=0.35)
    ax.plot(t, eeg, color=LANGIT, lw=1.4, alpha=0.9)
    ax.set_xlim(t[0], t[-1]); ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    p = OUT / "hero_eeg.png"
    fig.savefig(p, dpi=DPI, transparent=True, bbox_inches=None, pad_inches=0)
    plt.close(fig)
    print("hero_eeg:", Image.open(p).size, f"(epoch {i}-{i + 2}, N2, Fpz-Cz + EOG, notebook 02)")


# ---------------------------------------------------------------- kebocoran (notebook 06)
def kebocoran():
    df = pd.read_csv(TAB / "06_ablation_leakage.csv", index_col=0)
    baris = [("CNN + Bi-LSTM", df.loc["CNN by subject (seed 0)", "MF1"], df.loc["CNN by epoch (leaky, seed 0)", "MF1"]),
             ("GBDT", df.loc["GBDT by subject", "MF1"], df.loc["GBDT by epoch (leaky)", "MF1"])]
    fig, ax = plt.subplots(figsize=(10.8, 4.6))
    for y, (nama, benar, bocor) in zip([1, 0], baris):
        ax.plot([benar, bocor], [y, y], color=LANGIT_MUDA, lw=14, solid_capstyle="butt", zorder=1)
        ax.scatter([benar], [y], s=520, color=NAVY, zorder=3)
        ax.scatter([bocor], [y], s=520, color=LANGIT, zorder=3)
        ax.text(benar, y - 0.24, koma(benar), ha="center", va="top", fontsize=20, color=NAVY, weight="bold")
        ax.text(bocor, y - 0.24, koma(bocor), ha="center", va="top", fontsize=20, color=LANGIT, weight="bold")
        ax.text((benar + bocor) / 2, y + 0.2, f"+{koma(round(bocor, 1) - round(benar, 1))} poin palsu",
                ha="center", va="bottom", fontsize=19, color=TEKS, weight="semibold")
    ax.set_yticks([1, 0], [b[0] for b in baris], fontsize=20, color=TEKS)
    ax.tick_params(axis="y", length=0, pad=14)
    ax.set_ylim(-0.75, 1.65); ax.set_xlim(75, 93)
    ax.set_xticks(range(76, 94, 4), [str(v) for v in range(76, 94, 4)], fontsize=16)
    ax.set_xlabel("Macro-F1 (%)", fontsize=16, labelpad=8)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=GARIS, lw=1); ax.set_axisbelow(True)
    ax.scatter([], [], s=200, color=NAVY, label="Per subjek (benar)")
    ax.scatter([], [], s=200, color=LANGIT, label="Acak per epoch (bocor)")
    ax.legend(loc="upper left", bbox_to_anchor=(-0.02, 1.16), ncol=2, frameon=False, fontsize=17,
              handletextpad=0.3, columnspacing=1.6)
    simpan(fig, "g_kebocoran")


# ---------------------------------------------------------------- tabel bergaya v3
FI = {k: str(FONT / f"Inter-{k}.ttf") for k in ["Regular", "Medium", "SemiBold", "Bold", "Italic"]}


def tabel(nama, kolom, baris, lebar, fs=24, rata=None, sorot=(), grup=(), catatan=None, S=2):
    """kolom: [(judul, lebar_relatif)]; baris: list baris str; sorot: indeks baris disorot;
    grup: indeks baris judul kelompok. Ukuran tampil = lebar px; render S x."""
    f = ImageFont.truetype(FI["Regular"], fs * S); fsb = ImageFont.truetype(FI["SemiBold"], fs * S)
    fh = ImageFont.truetype(FI["SemiBold"], int(fs * 0.82) * S)
    fc = ImageFont.truetype(FI["Italic"], int(fs * 0.72) * S); fg = ImageFont.truetype(FI["Italic"], int(fs * 0.9) * S)
    th = int(fs * 2.05); hh = int(fs * 1.9)
    tot = sum(w for _, w in kolom)
    xs = [0]
    for _, w in kolom:
        xs.append(xs[-1] + w / tot * lebar)
    rata = rata or (["l"] + ["c"] * (len(kolom) - 1))
    hc = int(fs * 0.72 * 1.5 * (catatan.count("\n") + 1) + fs * 0.7) if catatan else 0
    H = hh + th * len(baris) + hc
    im = Image.new("RGB", (int(lebar * S), int(H * S)), "white")
    d = ImageDraw.Draw(im)
    pad = fs * 0.5

    def tulis(x0, x1, ytengah, t, font, warna, r):
        w = d.textlength(t, font=font) / S
        x = x0 + pad if r == "l" else (x1 - pad - w if r == "r" else (x0 + x1 - w) / 2)
        d.text((x * S, ytengah * S), t, font=font, fill=warna, anchor="lm")

    for j, (k, _) in enumerate(kolom):
        tulis(xs[j], xs[j + 1], hh / 2, k, fh, ABU, rata[j])
    d.rectangle([0, (hh - 2) * S, lebar * S, hh * S], fill=NAVY)
    for i, b in enumerate(baris):
        y = hh + th * i
        if i in grup:
            d.text((pad * S, (y + th / 2) * S), b[0], font=fg, fill=ABU, anchor="lm")
        else:
            if i in sorot:
                d.rectangle([0, y * S, lebar * S, (y + th) * S], fill=SOROT)
                d.rectangle([0, y * S, 6 * S, (y + th) * S], fill=NAVY)
            for j, t in enumerate(b):
                tulis(xs[j], xs[j + 1], y + th / 2, t, fsb if i in sorot else f,
                      NAVY if i in sorot else TEKS, rata[j])
        if i < len(baris) - 1:
            d.line([0, (y + th) * S, lebar * S, (y + th) * S], fill=GARIS, width=S)
    yb = hh + th * len(baris)
    d.rectangle([0, (yb - 2) * S, lebar * S, yb * S], fill=NAVY)
    if catatan:
        d.multiline_text((0, (yb + fs * 0.55) * S), catatan, font=fc, fill=ABU, spacing=int(fs * 0.3 * S))
    im.save(OUT / f"{nama}.png")
    print(f"{nama}: {im.size[0]}x{im.size[1]} px (tampil {lebar}x{H})")


def tabel_hasil_utama():
    tabel("t_hasil_utama",
          [("Data", 0.8), ("Model", 1.75), ("Akurasi", 1.15), ("Macro-F1", 1.15), ("κ", 1.25),
           ("F1-W", 0.72), ("F1-N1", 0.72), ("F1-N2", 0.72), ("F1-N3", 0.72), ("F1-REM", 0.78),
           ("Δ MF1 [IK 95%]", 2.0), ("Lebih baik", 0.95), ("p", 0.7)],
          [["SC-20", "GBDT", "84,1", "79,2", "0,784", "89,8", "49,3", "86,8", "83,6", "86,5", "", "", ""],
           ["", "CNN + Bi-LSTM", "85,1 ± 0,1", "80,1 ± 0,4", "0,795 ± 0,001", "91,0", "53,0", "87,2", "82,0", "87,2", "+0,64 [−0,52; 2,07]", "12/20", "0,475"],
           ["SC-78", "GBDT", "80,7", "76,5", "0,739", "91,8", "51,0", "81,5", "74,6", "83,5", "", "", ""],
           ["", "CNN + Bi-LSTM", "83,6 ± 0,4", "78,0 ± 0,6", "0,774 ± 0,005", "93,2", "52,7", "85,0", "73,7", "85,6", "+1,06 [−0,26; 2,29]", "48/78", "0,005"]],
          1728, fs=22, sorot=(1, 3), rata=["l", "l"] + ["c"] * 11,
          catatan="Validasi silang per subjek (SC-20: 20 fold, SC-78: 10 fold). CNN: rerata ± simpangan baku 3 seed. Δ: selisih macro-F1 per subjek (CNN − GBDT), IK bootstrap 95%;\n"
                  "Lebih baik: jumlah subjek dengan MF1 CNN > GBDT; p: uji Wilcoxon berpasangan. Sumber: notebook 03, 04, dan 05.")


def tabel_kebocoran():
    tabel("t_kebocoran",
          [("Model (SC-20)", 1.9), ("Per subjek", 1.2), ("Acak per epoch", 1.45), ("F1-N1", 1.5), ("κ", 1.6)],
          [["CNN + Bi-LSTM", "80,4", "90,6", "54,2 → 75,4", "0,796 → 0,908"],
           ["GBDT", "79,2", "86,2", "49,3 → 63,6", "0,784 → 0,863"]],
          1080, fs=22,
          catatan="Macro-F1 gabungan (%). Data, model, dan hiperparameter sama; hanya cara membagi data uji yang berbeda.\nCNN: satu seed. Sumber: notebook 06 (06_ablation_leakage).")


def tabel_lain():
    """Tabel lain dek v3; angka sama dengan buat_tabel_slide_v2.py (dari paper/latex/tabel, sudah diaudit)."""
    tabel("t_data",
          [("Data", 0.9), ("Rekaman", 1.0), ("Subjek", 0.9), ("Usia (th)", 1.0), ("Durasi rerata", 1.25),
           ("Epoch berlabel", 1.3), ("W / N1 / N2 / N3 / REM (%)", 2.6), ("Peran", 2.0)],
          [["SC-78", "153", "78", "25–101", "22,7 jam", "195.469", "33,7 / 11,0 / 35,4 / 6,7 / 13,2", "Validasi silang (utama)"],
           ["SC-20", "39", "20", "25–34", "22,9 jam", "42.307", "19,6 / 6,6 / 42,1 / 13,5 / 18,2", "Pengembangan, ablasi"],
           ["ST", "44", "22", "18–79", "8,6 jam", "42.405", "9,8 / 8,6 / 46,8 / 15,1 / 19,7", "Uji eksternal (tidak dilatih)"]],
          1728, fs=22, sorot=(0,), rata=["l", "c", "c", "c", "c", "c", "c", "l"],
          catatan="SC-20 = 20 subjek pertama SC-78. Porsi kelas sesudah trimming ±30 menit. ST: 22 subjek × 2 malam (plasebo dan temazepam). Sumber: notebook 01 dan 07.")
    tabel("t_skala",
          [("Skala eksperimen", 1.3), ("", 2.2)],
          [["Epoch berlabel dinilai", "195.469 (SC-78) + 42.405 (ST) = 237.874"],
           ["Model deep learning", "656 (12 konfigurasi × 3 seed × 10–20 fold)"],
           ["Model GBDT", "131 (total 787 model)"],
           ["Perbandingan berpasangan", "31 (bootstrap 10.000 ulangan, Wilcoxon, Holm)"],
           ["Waktu GPU tercatat", "≈ 20 jam (RTX 3050 6 GB)"]],
          860, fs=21, rata=["l", "l"])
    tabel("t_literatur",
          [("Model", 3.0), ("Masukan", 2.3), ("Fold", 0.75), ("Macro-F1", 1.2), ("κ", 1.0), ("F1-N1", 1.0)],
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
          1160, fs=21, sorot=(4, 7), rata=["l", "l", "c", "c", "c", "c"],
          catatan="SC-78, validasi silang per subjek, urut menurut macro-F1. ᵃ diuji ulang oleh Eldele dkk. (2021).\n"
                  "ᶜ titik henti/hiperparameter dipilih dengan fold uji. EEG²: Fpz-Cz dan Pz-Oz. Protokol berbeda antarbaris.")
    tabel("t_ablasi",
          [("Lengan (SC-20)", 2.7), ("Macro-F1", 1.3), ("Δ [IK 95%]", 2.15), ("Lebih baik", 1.0), ("p", 0.85), ("p Holm", 0.95)],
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
          1180, fs=20, grup=(1, 5, 9), sorot=(2,), rata=["l", "c", "c", "c", "c", "c"],
          catatan="Δ: selisih MF1 per subjek terhadap referensi (poin), IK bootstrap 95%. Lebih baik: jumlah subjek yang\n"
                  "lebih baik dari referensi. p: Wilcoxon; Holm untuk 9 lengan. 3 seed per lengan. Sumber: notebook 06.")
    tabel("t_st_metrik",
          [("Model", 1.7), ("MF1 SC-78", 1.1), ("MF1 ST", 1.1), ("Plasebo", 1.1), ("Temazepam", 1.2), ("κ ST", 1.3)],
          [["CNN + Bi-LSTM", "78,0 ± 0,6", "79,0 ± 0,5", "78,2 ± 0,4", "79,7 ± 0,6", "0,761 ± 0,003"],
           ["CNN, EEG saja", "–", "75,9 ± 1,2", "75,6 ± 1,2", "76,1 ± 1,2", "0,714 ± 0,019"],
           ["GBDT", "76,5", "77,6", "77,6", "77,5", "0,739"]],
          1728, fs=21, sorot=(0,))
    tabel("t_st_uji",
          [("Perbandingan berpasangan per subjek (ST, 22 subjek)", 3.4), ("Δ MF1 [IK 95%]", 1.6), ("Lebih baik", 0.9), ("p", 0.7), ("p Holm", 0.8)],
          [["CNN + Bi-LSTM − CNN EEG saja", "+3,17 [1,92; 4,45]", "20/22", "< 0,001", "< 0,001"],
           ["CNN + Bi-LSTM − GBDT", "+1,91 [0,41; 3,68]", "14/22", "0,036", "0,144"],
           ["Temazepam − plasebo, CNN + Bi-LSTM", "+2,33 [−1,06; 5,68]", "13/22", "0,176", "0,529"],
           ["Temazepam − plasebo, CNN EEG saja", "+1,04 [−2,54; 4,51]", "12/22", "0,524", "1,000"],
           ["Temazepam − plasebo, GBDT", "+0,41 [−2,97; 3,80]", "13/22", "0,849", "1,000"]],
          1728, fs=21, sorot=(0,), rata=["l", "c", "c", "c", "c"],
          catatan="Model dilatih pada 70 subjek SC (validasi 8 subjek), 3 seed, diuji zero-shot. Holm untuk 5 perbandingan. Sumber: notebook 08.")
    tabel("t_st_usia",
          [("Kelompok usia", 1.3), ("Subjek SC / ST", 1.3), ("CNN SC-78", 1.1), ("CNN ST", 1.0), ("GBDT SC-78", 1.1), ("GBDT ST", 1.0)],
          [["18–39 tahun", "20 / 12", "80,4", "80,4", "79,0", "78,4"],
           ["40–59 tahun", "21 / 6", "72,7", "73,0", "73,2", "70,1"],
           ["60–79 tahun", "21 / 4", "72,4", "76,5", "71,2", "76,0"]],
          1400, fs=22,
          catatan="Macro-F1 per subjek (%), deskriptif. Kelompok 18–39 di SC-78 berisi usia 25–39. Sumber: notebook 05 dan 08.")
    tabel("t_gagal",
          [("Subjek (usia)", 1.3), ("GBDT", 1.0), ("CNN + Bi-LSTM", 1.3), ("Selisih", 1.0)],
          [["36 (51 tahun)", "67,1", "42,1", "−25,0"],
           ["17 (31 tahun)", "69,5", "54,1", "−15,4"],
           ["25 (56 tahun)", "80,0", "64,7", "−15,3"]],
          1000, fs=22, catatan="Macro-F1 per subjek (%) pada SC-78. Penyebab belum diselidiki. Sumber: notebook 05.")
    tabel("t_hiperparameter",
          [("Bagian", 1.0), ("Nilai", 3.4)],
          [["Arsitektur", "3 cabang CNN (EEG, EOG dua skala; EMG) + Bi-LSTM 2 lapis, 128 unit/arah; 1.089.477 parameter"],
           ["Masukan", "jendela 20 epoch berurutan (10 menit), keluaran per epoch (many-to-many)"],
           ["Optimasi", "AdamW, laju belajar 0,001, cosine annealing, gradient clipping 1,0"],
           ["Regularisasi", "dropout 0,3"],
           ["Penghentian dini", "macro-F1 subjek validasi, kesabaran 6, maksimal 30 putaran"],
           ["Batch", "32 jendela × 20 epoch"],
           ["Loss", "cross-entropy tanpa bobot (dipilih dari validasi SC-20)"],
           ["Baseline GBDT", "HistGradientBoosting; 33 fitur per epoch ± 2 tetangga = 165 kolom"]],
          1728, fs=23, rata=["l", "l"])


# ---------------------------------------------------------------- grafik v3 (porting buat_gambar.py)
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

P = ROOT / "data" / "processed"
TAHAP = ["W", "N1", "N2", "N3", "REM"]
CM_SEQ = LinearSegmentedColormap.from_list("v3seq", ["#FFFFFF", "#D6E8F7", "#7FB8E6", "#2F6DB5", NAVY])
CM_DIV = LinearSegmentedColormap.from_list("v3div", ["#5B6677", "#C9D0DB", "#FFFFFF", "#9CC7EC", NAVY])
plt.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Inter", "mathtext.it": "Inter:italic",
                     "mathtext.bf": "Inter:bold", "axes.unicode_minus": False})


def fk(x, d=1):
    s = f"{abs(x):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return ("−" if x < 0 and round(abs(x), d) != 0 else "") + s


def sumbu_koma(ax, axis="y", d=0):
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(FuncFormatter(lambda v, _: fk(v, d)))


def rown(y, p):
    from sklearn.metrics import confusion_matrix
    cm = confusion_matrix(y, p, labels=range(5)).astype(float)
    return 100 * cm / cm.sum(1, keepdims=True)


def kotak(ax, xy, w, h, teks, fc, fs=12.5, bold=False, warna=TEKS):
    ax.add_patch(FancyBboxPatch(xy, w, h, boxstyle="round,pad=0.01,rounding_size=0.6", fc=fc, ec="none"))
    ax.text(xy[0] + w / 2, xy[1] + h / 2, teks, ha="center", va="center", fontsize=fs, color=warna,
            fontweight="bold" if bold else "normal", linespacing=1.3)


def panah(ax, a, b, warna=ABU_MUDA, ls="-"):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=1.6, color=warna, ls=ls,
                                                    shrinkA=0, shrinkB=0, mutation_scale=18))


def g_alur():
    """Alur penelitian (Gambar 1 makalah), gaya v3."""
    fig, ax = plt.subplots(figsize=(17.28, 5.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis("off")
    PRE, MOD, EV, ST = "#EEF3FA", NAVY, "#DCEBF8", "#F3F4F6"
    w, h, gap = 14.6, 9.4, 2.3
    x = [i * (w + gap) for i in range(6)]
    y1, y2 = 23.0, 3.0
    baris1 = ["Sleep-EDF SC\n153 rekaman\n78 subjek", "Label per epoch\nR&K → AASM\ntak dinilai = −1",
              "Trimming ±30 menit\n195.469 epoch", "Filter 0,3–35 Hz\nnormalisasi\nper rekaman"]
    for i, t in enumerate(baris1):
        kotak(ax, (x[i], y1), w, h, t, PRE)
        if i:
            panah(ax, (x[i - 1] + w, y1 + h / 2), (x[i], y1 + h / 2))
    hh = 4.4
    kotak(ax, (x[4], y1 + h - hh), w, hh, "Baseline GBDT", MOD, bold=True, warna="white")
    kotak(ax, (x[4], y1), w, hh, "CNN + Bi-LSTM", MOD, bold=True, warna="white")
    kotak(ax, (x[5], y1 + h - hh), w, hh, "SC-78: 10 fold", EV)
    kotak(ax, (x[5], y1), w, hh, "SC-20: ablasi,\nkebocoran", EV)
    for yy in (y1 + h - hh / 2, y1 + hh / 2):
        panah(ax, (x[3] + w, y1 + h / 2), (x[4], yy))
        panah(ax, (x[4] + w, yy), (x[5], yy))
    for i, t, c, wt in [(0, "Sleep-EDF ST\n44 rekaman\n22 subjek", ST, TEKS),
                        (1, "Olah identik +\ntiruan envelope EMG", ST, TEKS),
                        (4, "Model akhir\n70 + 8 subjek SC\n3 seed", MOD, "white"),
                        (5, "Uji zero-shot\n42.405 epoch\nplasebo / temazepam", EV, TEKS)]:
        kotak(ax, (x[i], y2), w, h, t, c, warna=wt, bold=(c == MOD))
    panah(ax, (x[0] + w, y2 + h / 2), (x[1], y2 + h / 2))
    panah(ax, (x[1] + w, y2 + h / 2), (x[4], y2 + h / 2))
    panah(ax, (x[4] + w, y2 + h / 2), (x[5], y2 + h / 2))
    panah(ax, (x[4] + w / 2, y1), (x[4] + w / 2, y2 + h), warna=LANGIT, ls="--")
    ax.text(x[4] + w / 2 + 1.2, (y1 + y2 + h) / 2, "konfigurasi beku", fontsize=15, color="#2F6DB5", va="center",
            fontweight="semibold")
    ax.text(0, 37.6, "EVALUASI UTAMA · SLEEP CASSETTE (SC)", fontsize=15, fontweight="bold", color=ABU, va="center")
    ax.text(0, 16.6, "UJI EKSTERNAL · SLEEP TELEMETRY (ST)", fontsize=15, fontweight="bold", color=ABU, va="center")
    simpan(fig, "g_alur")


def g_arsitektur():
    """Arsitektur CNN multi-cabang + Bi-LSTM (Gambar 2 makalah), gaya v3."""
    fig, ax = plt.subplots(figsize=(8.4, 8.0))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    xs = [0, 34.5, 69]; w = 31
    masuk = ["EEG Fpz-Cz, Pz-Oz\n2 × 3.000", "EOG horizontal\n1 × 3.000", "Envelope EMG\n1 × 30"]
    cabang = ["Dua skala\nkernel 50 | 400\n→ 128\n262.400 param.", "Dua skala\nkernel 50 | 400\n→ 64\n65.872 param.",
              "Dua konvolusi\nkernel 5, 3\n→ 32\n1.712 param."]
    for x, a, b in zip(xs, masuk, cabang):
        kotak(ax, (x, 87), w, 11, a, "#F3F4F6", fs=13.5)
        kotak(ax, (x, 59), w, 21, b, "#EEF3FA", fs=13.5)
        panah(ax, (x + w / 2, 87), (x + w / 2, 80))
        panah(ax, (x + w / 2, 59), (50, 54))
    kotak(ax, (10, 45), 80, 9, "Gabung + LayerNorm: 224 fitur per epoch", "#DCEBF8", fs=14)
    kotak(ax, (10, 23), 80, 15, "Bi-LSTM 2 lapis, 128 unit per arah\njendela 20 epoch (10 menit) · 757.760 param.",
          NAVY, fs=14, warna="white", bold=True)
    kotak(ax, (10, 6), 80, 10, "Linear → 5 kelas per epoch (many-to-many)", "#DCEBF8", fs=14)
    panah(ax, (50, 45), (50, 38)); panah(ax, (50, 23), (50, 16))
    ax.text(92, 41.5, "×20", fontsize=15, ha="left", va="center", color=ABU)
    ax.text(50, 1, "Total 1.089.477 parameter (69,6% di Bi-LSTM)", ha="center", fontsize=14, color=ABU)
    simpan(fig, "g_arsitektur")


def g_kelas():
    """Porsi kelas SC-78 sebelum/sesudah trimming (notebook 01; sama dengan Gambar 3 makalah)."""
    import json
    recs = [r for r in json.load(open(ROOT / "results" / "eda" / "eda_records.json")) if r["set"] == "cassette"]
    full = np.sum([r["full"][:5] for r in recs], 0); trim = np.sum([r["trim"][:5] for r in recs], 0)
    assert full[0] == 285433 and trim[0] == 65941 and trim.sum() == 195469
    a, b = 100 * full / full.sum(), 100 * trim / trim.sum()
    assert round(a[0], 1) == 68.8 and round(b[0], 1) == 33.7
    fig, ax = plt.subplots(figsize=(8.8, 4.0))
    x = np.arange(5); wb = 0.38
    ax.bar(x - wb / 2, a, wb, color="#C9D0DB", label="Rekaman utuh (414.961 epoch)")
    ax.bar(x + wb / 2, b, wb, color=NAVY, label="Sesudah trimming (195.469 epoch)")
    for xi, v in zip(x, a):
        ax.text(xi - wb / 2, v + 1.2, fk(v), ha="center", fontsize=14, color=ABU)
    for xi, v in zip(x, b):
        ax.text(xi + wb / 2, v + 1.2, fk(v), ha="center", fontsize=14, color=NAVY, fontweight="bold")
    ax.set_xticks(x, TAHAP, fontsize=16, color=TEKS); ax.set_ylim(0, 80); ax.set_yticks([])
    ax.spines["left"].set_visible(False); ax.tick_params(axis="x", length=0)
    ax.set_ylabel("")
    ax.legend(frameon=False, loc="upper right", fontsize=15)
    ax.text(0, 1.0, "Porsi epoch per tahap (%)", transform=ax.transAxes, fontsize=15, color=ABU, va="bottom")
    simpan(fig, "g_kelas")


def g_sinyal():
    """Satu epoch Wake, N3, REM SC4001E sesudah pre-processing (cache notebook 02): EEG, EOG, EMG."""
    d = np.load(P / "sc" / "SC4001E.npz")
    lab = d["labels"]
    mid = len(lab) // 2
    pilih = {"Wake": int(np.argmax(lab == 0)), "N3": mid + int(np.argmax(lab[mid:] == 3)),
             "REM": mid + int(np.argmax(lab[mid:] == 4))}
    if lab[pilih["N3"]] != 3:
        pilih["N3"] = int(np.argmax(lab == 3))
    assert [lab[i] for i in pilih.values()] == [0, 3, 4]
    fig, axes = plt.subplots(4, 3, figsize=(9.2, 6.4), sharex="col", sharey="row")
    t, te = np.arange(3000) / 100, np.arange(30) + 0.5
    baris = [("EEG Fpz-Cz", lambda i: d["eeg"][i, 0], t, NAVY, 0.7), ("EEG Pz-Oz", lambda i: d["eeg"][i, 1], t, NAVY, 0.7),
             ("EOG", lambda i: d["eog"][i], t, NAVY, 0.7), ("EMG", lambda i: d["emg"][i], te, LANGIT, 2.6)]
    for c, (nama, i) in enumerate(pilih.items()):
        for r, (lb, ambil, tt, warna, lw) in enumerate(baris):
            ax = axes[r, c]
            ax.plot(tt, np.asarray(ambil(i), dtype=float), color=warna, lw=lw)
            ax.set_yticks([]); ax.spines["left"].set_visible(False)
            if r < 3:
                ax.spines["bottom"].set_color(GARIS)
            ax.tick_params(axis="x", length=0)
            if c == 0:
                ax.set_ylabel(lb, rotation=0, ha="right", va="center", fontsize=14, color=TEKS)
        axes[0, c].set_title(nama, fontsize=17, fontweight="bold", color=NAVY, loc="left")
        axes[-1, c].set_xticks([0, 15, 30]); axes[-1, c].set_xlabel("detik", fontsize=13)
    fig.subplots_adjust(hspace=0.12, wspace=0.06)
    simpan(fig, "g_sinyal")
    print("  epoch:", pilih)


def g_fitur():
    """Kepentingan fitur GBDT (notebook 03, permutasi): per sinyal dan 12 fitur terpenting."""
    d = pd.read_csv(TAB / "03_baseline_importance.csv", index_col=0)["mf1_drop"] * 100
    grup = d[["fpz", "pz", "eog", "emg"]]
    fitur = d.drop(index=["fpz", "pz", "eog", "emg"]).nlargest(12)
    nm = {"fpz": "EEG Fpz-Cz", "pz": "EEG Pz-Oz", "eog": "EOG", "emg": "EMG"}
    def rapi(s):
        k, rest = s.split("_", 1)
        return f"{ {'fpz': 'Fpz', 'pz': 'Pz', 'eog': 'EOG', 'emg': 'EMG'}[k]} · {rest}"
    fig, (a, b) = plt.subplots(2, 1, figsize=(10.0, 6.4), gridspec_kw={"height_ratios": [1, 2.4]})
    yy = np.arange(4)[::-1]
    a.barh(yy, grup.values, color=[NAVY, NAVY, "#7F9CC8", "#C9D0DB"], height=0.62)
    a.set_yticks(yy, [nm[k] for k in grup.index], fontsize=14, color=TEKS)
    for y, v in zip(yy, grup.values):
        a.text(v + 0.3, y, fk(v), va="center", fontsize=13, color=TEKS)
    a.set_title("Per sinyal (semua fitur sinyal diacak)", fontsize=14, color=ABU, loc="left")
    y2 = np.arange(len(fitur))[::-1]
    b.barh(y2, fitur.values, color=[NAVY] * 3 + ["#C9D0DB"] * 9, height=0.66)
    b.set_yticks(y2, [rapi(k) for k in fitur.index], fontsize=12.5, color=TEKS)
    for y, v in zip(y2, fitur.values):
        b.text(v + 0.08, y, fk(v), va="center", fontsize=12, color=TEKS)
    b.set_title("12 fitur terpenting", fontsize=14, color=ABU, loc="left")
    b.set_xlabel("Penurunan macro-F1 bila diacak (poin)", fontsize=13)
    for ax in (a, b):
        ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
        sumbu_koma(ax, "x"); ax.grid(axis="x", color=GARIS); ax.set_axisbelow(True)
    fig.subplots_adjust(hspace=0.35)
    simpan(fig, "g_fitur")


def g_fold():
    """Skema satu fold SC-78 (fakta E-01): satu kotak = satu subjek."""
    n, n_te, n_va = 78, 8, 8
    rng = np.random.default_rng(0)
    peran = np.array(["latih"] * n, dtype=object)
    idx = rng.permutation(n)
    peran[idx[:n_te]], peran[idx[n_te:n_te + n_va]] = "uji", "validasi"
    col = {"latih": "#E3E8EF", "validasi": LANGIT, "uji": NAVY}
    fig, ax = plt.subplots(figsize=(17.28, 2.3))
    for i in range(n):
        r, c = divmod(i, 39)
        ax.add_patch(Rectangle((c * 1.15, -r * 1.25), 1, 1, color=col[peran[i]], lw=0))
    for j, (k, lb) in enumerate([("latih", "Latih (sisanya)"), ("validasi", "Validasi (7–8 subjek, penghentian dini)"),
                                 ("uji", "Uji (7–8 subjek, tidak pernah dilihat)")]):
        x0 = [0, 9.5, 27][j]
        ax.add_patch(Rectangle((x0, -3.1), 0.9, 0.9, color=col[k], lw=0))
        ax.text(x0 + 1.3, -2.65, lb, va="center", fontsize=16, color=TEKS)
    ax.set_xlim(-0.2, 39 * 1.15); ax.set_ylim(-3.4, 1.2); ax.set_aspect("equal"); ax.axis("off")
    simpan(fig, "g_fold")


def g_per_subjek():
    """SC-78 per subjek (notebook 05): CNN vs GBDT, dan selisih terhadap usia."""
    d = pd.read_csv(TAB / "05_cnn_sc78_per_subject.csv", index_col=0)
    lebih = d["diff"] > 0
    assert int(lebih.sum()) == 48 and len(d) == 78
    fig, (a, b) = plt.subplots(1, 2, figsize=(17.28, 6.2), gridspec_kw={"width_ratios": [1, 1.55]})
    a.scatter(100 * d.loc[lebih, "baseline"], 100 * d.loc[lebih, "cnn"], s=60, color=NAVY, lw=0, label="CNN lebih baik (48)")
    a.scatter(100 * d.loc[~lebih, "baseline"], 100 * d.loc[~lebih, "cnn"], s=60, color="#A7B0BE", lw=0, label="GBDT lebih baik (30)")
    a.plot([38, 92], [38, 92], color=ABU_MUDA, lw=1.2, ls="--")
    terburuk = d["diff"].nsmallest(3).index
    assert list(terburuk) == [36, 17, 25]
    for sid in terburuk:
        a.annotate(f"S{sid}", (100 * d.loc[sid, "baseline"], 100 * d.loc[sid, "cnn"]), fontsize=14, color=TEKS,
                   xytext=(7, -4), textcoords="offset points", fontweight="semibold")
    a.set_xlim(38, 92); a.set_ylim(38, 92); a.set_aspect("equal")
    a.set_xlabel("Macro-F1 GBDT (%)", fontsize=15); a.set_ylabel("Macro-F1 CNN + Bi-LSTM (%)", fontsize=15)
    a.legend(frameon=False, loc="upper left", fontsize=14, handletextpad=0.2)
    diff = 100 * d["diff"]
    b.axhline(0, color=ABU, lw=1)
    b.scatter(d.loc[lebih, "age"], diff[lebih], s=60, color=NAVY, lw=0)
    b.scatter(d.loc[~lebih, "age"], diff[~lebih], s=60, color="#A7B0BE", lw=0)
    for sid in terburuk:
        b.annotate(f"S{sid}: {fk(diff[sid])}", (d.loc[sid, "age"], diff[sid]), fontsize=14, color=TEKS,
                   xytext=(8, 0), textcoords="offset points", va="center", fontweight="semibold")
    b.axhline(diff.mean(), color=LANGIT, lw=1.6, ls="--")
    b.text(36, -7.5, f"rerata +{fk(diff.mean(), 2)} (garis putus)", fontsize=14, color="#2F6DB5", ha="left", va="center")
    b.set_xlabel("Usia subjek (tahun)", fontsize=15); b.set_ylabel("Selisih MF1, CNN − GBDT (poin)", fontsize=15)
    b.grid(axis="y", color=GARIS); b.set_axisbelow(True)
    for ax in (a, b):
        sumbu_koma(ax); sumbu_koma(ax, "x")
    fig.subplots_adjust(wspace=0.22)
    simpan(fig, "g_per_subjek")


def peta(ax, m, judul, cmap=CM_SEQ, vmin=0, vmax=100, tanda=False, fs=15):
    ax.imshow(m, cmap=cmap, vmin=vmin, vmax=vmax)
    for i in range(5):
        for j in range(5):
            v = m[i, j]
            t = (("+" if round(v) > 0 else "") + fk(v, 0)) if tanda else fk(v, 0)
            gelap = (v > 0.55 * vmax) if not tanda else (abs(v) > 0.55 * vmax)
            ax.text(j, i, t, ha="center", va="center", fontsize=fs, color="white" if gelap else TEKS,
                    fontweight="semibold" if i == j else "normal")
    ax.set_xticks(range(5), TAHAP, fontsize=13); ax.set_yticks(range(5), TAHAP, fontsize=13)
    ax.set_xlabel("Prediksi", fontsize=13)
    ax.set_title(judul, fontsize=16, fontweight="bold", color=NAVY, loc="left")
    ax.spines[:].set_visible(False); ax.tick_params(length=0)


def g_konfusi_sc78():
    """Konfusi SC-78 (notebook 05): GBDT, CNN (rerata 3 seed), selisih. Logika sama dengan Gambar 4 makalah."""
    b = np.load(P / "baseline_predictions.npz"); y = b["y"]; k = y >= 0
    runs = sorted((P / "cnn_sc78_runs").glob("ce_seed*.npz"))
    cnn = np.mean([rown(y[k], np.load(r)["probs"][k].argmax(1)) for r in runs], 0)
    base = rown(y[k], b["pred_sc78"][k])
    assert abs(cnn[1, 1] - 50.7) < 0.06 and abs(base[1, 1] - 60.0) < 0.06
    fig, ax = plt.subplots(1, 3, figsize=(17.28, 5.8))
    peta(ax[0], base, "Baseline GBDT"); peta(ax[1], cnn, "CNN + Bi-LSTM")
    peta(ax[2], cnn - base, "Selisih (CNN − GBDT, poin)", cmap=CM_DIV, vmin=-15, vmax=15, tanda=True)
    ax[0].set_ylabel("Label pakar", fontsize=13)
    for a in ax[1:]:
        a.set_yticklabels([])
    fig.subplots_adjust(wspace=0.06)
    simpan(fig, "g_konfusi_sc78")


def g_st_konfusi():
    """Konfusi ST plasebo vs temazepam (notebook 08), rerata 3 seed; sel REM→N2 disorot (Gambar 7 makalah)."""
    q = np.load(ROOT / "paper" / "_ekstrak" / "st_pred_per_seed.npz")
    y, c = q["y"], q["condition"]
    mats = []
    for cv in (0, 1):
        m = (y >= 0) & (c == cv)
        mats.append(np.mean([rown(y[m], q[f"full_seed{s}"][m].argmax(1)) for s in range(3)], 0))
    assert abs(mats[0][4, 4] - 85.3) < 0.06 and abs(mats[1][4, 4] - 76.9) < 0.06
    fig, ax = plt.subplots(1, 3, figsize=(17.28, 5.8))
    peta(ax[0], mats[0], "Plasebo"); peta(ax[1], mats[1], "Temazepam")
    peta(ax[2], mats[1] - mats[0], "Selisih (temazepam − plasebo, poin)", cmap=CM_DIV, vmin=-12, vmax=12, tanda=True)
    ax[0].set_ylabel("Label pakar", fontsize=13)
    for a in ax:
        a.add_patch(Rectangle((1.5, 3.5), 1, 1, fill=False, ec=LANGIT, lw=4))
    for a in ax[1:]:
        a.set_yticklabels([])
    fig.subplots_adjust(wspace=0.06)
    simpan(fig, "g_st_konfusi")


def g_konteks():
    """Ablasi konteks (notebook 06): MF1 vs panjang konteks, dan pergantian tahap per jam."""
    d = pd.read_csv(TAB / "06_ablation_context.csv", index_col=0)
    n = [1, 10, 20, 30]
    mf, sd = d["MF1 mean"].to_numpy(), d["MF1 sd"].to_numpy()
    tr = d["transitions per hour"]
    assert round(tr["cnn_only"], 1) == 19.5 and round(tr["ce"], 1) == 10.6
    # pembanding dari keluaran sel notebook 06: pakar 12,3 dan baseline 15,1 pergantian per jam; GBDT SC-20 MF1 79,2
    pakar, gbdt_tr, gbdt_mf1 = 12.3, 15.1, 79.2
    fig, (a, b) = plt.subplots(1, 2, figsize=(17.28, 5.6), gridspec_kw={"width_ratios": [1, 1.15]})
    a.axhline(gbdt_mf1, color=ABU_MUDA, lw=1.6, ls="--")
    a.text(30.5, gbdt_mf1 - 0.12, f"GBDT {fk(gbdt_mf1)}", fontsize=14, color=ABU, ha="right", va="top")
    a.errorbar(n, mf, yerr=sd, color=NAVY, lw=2.6, marker="o", ms=11, capsize=5)
    for xi, v, e in zip(n, mf, sd):
        a.text(xi + 1.2, v - 0.3, fk(v), ha="left", fontsize=15, color=NAVY, fontweight="bold")
    a.set_xticks(n, ["1\n(tanpa Bi-LSTM)", "10", "20", "30"], fontsize=14)
    a.set_xlabel("Jumlah epoch yang dilihat model", fontsize=14)
    a.set_ylabel("Macro-F1 SC-20 (%)", fontsize=14); a.set_ylim(76.5, 81.6); a.set_xlim(-1.5, 32)
    a.grid(axis="y", color=GARIS); a.set_axisbelow(True); sumbu_koma(a)
    lab = ["Pakar", "Baseline GBDT", "Tanpa Bi-LSTM", "CNN + Bi-LSTM (20 epoch)"]
    val = [pakar, gbdt_tr, tr["cnn_only"], tr["ce"]]
    col = [LANGIT, "#C9D0DB", "#8A94A6", NAVY]
    yy = np.arange(4)[::-1]
    b.barh(yy, val, color=col, height=0.6)
    for y, v in zip(yy, val):
        b.text(v + 0.3, y, fk(v), va="center", fontsize=16, color=TEKS, fontweight="semibold")
    b.set_yticks(yy, lab, fontsize=15, color=TEKS); b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False); b.set_xlim(0, 23)
    b.set_xlabel("Pergantian tahap per jam pada hipnogram", fontsize=14)
    b.grid(axis="x", color=GARIS); b.set_axisbelow(True)
    fig.subplots_adjust(wspace=0.42)
    simpan(fig, "g_konteks")


def g_modalitas():
    """Ablasi sinyal masukan (notebook 06): menambah satu sinyal setiap langkah."""
    d = pd.read_csv(TAB / "06_ablation_modality.csv", index_col=0)
    x = np.arange(4)
    fig, ax = plt.subplots(figsize=(15.0, 6.2))
    ax.axhline(79.2, color=ABU_MUDA, lw=1.6, ls="--")
    ax.text(3.15, 79.2, "GBDT dengan\nkonteks 79,2", fontsize=13, color=ABU, va="center")
    ax.plot(x, d["GBDT MF1 (no context)"], color="#A7B0BE", lw=2.4, marker="o", ms=10, label="GBDT tanpa konteks")
    ax.errorbar(x, d["CNN + Bi-LSTM MF1"], yerr=d["CNN + Bi-LSTM sd"], color=NAVY, lw=2.8, marker="o", ms=11,
                capsize=5, label="CNN + Bi-LSTM")
    for xi, v in zip(x, d["CNN + Bi-LSTM MF1"]):
        ax.text(xi, v + 0.7, fk(v), ha="center", fontsize=15, color=NAVY, fontweight="bold")
    for xi, v in zip(x, d["GBDT MF1 (no context)"]):
        ax.text(xi, v - 1.0, fk(v), ha="center", va="top", fontsize=14, color=ABU)
    ax.set_xticks(x, ["EEG Fpz-Cz", "+ EEG Pz-Oz", "+ EOG", "+ EMG"], fontsize=15); ax.set_xlim(-0.3, 3.75)
    ax.set_ylabel("Macro-F1 SC-20 (%)", fontsize=14); ax.set_ylim(64, 84)
    ax.grid(axis="y", color=GARIS); ax.set_axisbelow(True); sumbu_koma(ax)
    ax.legend(frameon=False, loc="lower right", fontsize=14, bbox_to_anchor=(0.9, 0.02))
    simpan(fig, "g_modalitas")


def g_rem_n2():
    """Porsi REM pakar yang terbaca N2, plasebo vs temazepam, per subjek (dari prediksi notebook 08)."""
    d = pd.read_csv(ROOT / "paper" / "_ekstrak" / "rem_n2_per_subjek.csv", index_col=0)
    a, b = 100 * d["CNN + Bi-LSTM|rem_n2_temazepam"], 100 * d["CNN + Bi-LSTM|rem_n2_plasebo"]
    assert int((a > b).sum()) == 16 and len(d) == 22
    fig, ax = plt.subplots(figsize=(9.0, 6.6))
    for i in d.index:
        naik = a[i] > b[i]
        ax.plot([0, 1], [b[i], a[i]], color=LANGIT if naik else "#C9D0DB", lw=1.8, marker="o", ms=6)
    ax.plot([0, 1], [b.median(), a.median()], color=NAVY, lw=4.5, marker="o", ms=12)
    ax.text(1.06, a.median(), f"median {fk(a.median())}", va="center", fontsize=15, color=NAVY, fontweight="bold")
    ax.text(-0.06, b.median(), f"median {fk(b.median())}", va="center", ha="right", fontsize=15, color=NAVY, fontweight="bold")
    ax.set_xticks([0, 1], ["Plasebo", "Temazepam"], fontsize=16); ax.set_xlim(-0.45, 1.45)
    ax.set_ylabel("REM pakar yang terbaca N2 (%)", fontsize=15); sumbu_koma(ax)
    ax.grid(axis="y", color=GARIS); ax.set_axisbelow(True)
    ax.set_title("Naik pada 16 dari 22 subjek", fontsize=17, fontweight="bold", color=NAVY, loc="left")
    simpan(fig, "g_rem_n2")


if __name__ == "__main__":
    import sys
    semua = {"hero": hero_eeg, "kebocoran": kebocoran, "t_utama": tabel_hasil_utama, "t_bocor": tabel_kebocoran,
             "tabel": tabel_lain, "alur": g_alur, "arsitektur": g_arsitektur, "kelas": g_kelas, "sinyal": g_sinyal,
             "fitur": g_fitur, "fold": g_fold, "per_subjek": g_per_subjek, "konfusi": g_konfusi_sc78,
             "st_konfusi": g_st_konfusi, "konteks": g_konteks, "modalitas": g_modalitas, "rem_n2": g_rem_n2}
    pilih = sys.argv[1].split(",") if len(sys.argv) > 1 else list(semua)
    for k in pilih:
        semua[k]()
