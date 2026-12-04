"""Siapkan aset slide v2: gambar keluaran notebook (results/figures) dengan latar
putih dan tanpa judul-kalimat (suptitle) bahasa Inggris. Isi grafik tidak diubah."""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "results" / "figures"
OUT = ROOT / "paper" / "slides" / "v2" / "aset"
OUT.mkdir(parents=True, exist_ok=True)
BG = np.array([252, 252, 251])

# nama berkas -> potong suptitle (pita teks pertama) atau tidak
FIG = {
    "01_class_share_before_after.png": True,
    "02_normalised_signals_by_stage_SC4001E.png": True,
    "02_trim_window_SC4001E.png": True,
    "03_feature_importance.png": True,
    "03_baseline_confusion.png": True,
    "04_cnn_sc20_hypnogram.png": True,
    "04_cnn_sc20_training.png": False,
    "05_cnn_sc78_confusion.png": True,
    "05_cnn_sc78_per_subject.png": False,
    "05_cnn_sc78_training.png": False,
    "06_ablation_context.png": False,
    "06_ablation_modality.png": True,
    "06_ablation_loss.png": True,
    "07_st_vs_sc_spectra.png": True,
    "08_st_confusion.png": True,
    "08_st_placebo_vs_temazepam.png": True,
}

def bersihkan(nama, potong):
    a = np.array(Image.open(SRC / nama).convert("RGB")).astype(int)
    isi = (np.abs(a - BG).sum(axis=2) > 30).sum(axis=1) > 60  # baris berisi teks judul
    if potong:
        r = int(np.argmax(isi))            # awal pita suptitle
        while r < len(isi) and isi[r]:     # lewati pita teks
            r += 1
        n = (np.abs(a - BG).sum(axis=2) > 30).sum(axis=1)
        kosong = [i for i in range(r, r + 16) if n[i] == 0]
        if kosong:                         # ada baris kosong di bawah judul
            a = a[kosong[0]:]
        else:                              # judul menempel pada sumbu (01):
            a[r:r + 9, 130:] = BG          # hapus sisa huruf, sisakan label sumbu kiri
            a = a[r:]
    # pangkas tepi kosong
    tinta = np.abs(a - BG).sum(axis=2) > 30
    ys, xs = np.where(tinta)
    a = a[max(ys.min() - 12, 0): ys.max() + 12, max(xs.min() - 12, 0): xs.max() + 12]
    # latar -> putih
    m = np.abs(a - BG).sum(axis=2) <= 3
    a[m] = 255
    Image.fromarray(a.astype(np.uint8)).save(OUT / ("nb" + nama))
    return a.shape

for n, p in FIG.items():
    print(n, bersihkan(n, p))
