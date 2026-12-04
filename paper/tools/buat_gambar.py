"""Generate the paper's figures from results/ and data/processed/ (read-only).

Usage:
  .venv/Scripts/python paper/tools/buat_gambar.py            # vector PDFs for the paper -> paper/latex/gambar/
  .venv/Scripts/python paper/tools/buat_gambar.py --slide    # PNG 300 dpi, larger fonts -> paper/slides/aset/
  .venv/Scripts/python paper/tools/buat_gambar.py --slide --navy --only g1,g2,s1,s3,s5
                                                             # palet navy untuk dek v2 -> paper/slides/v2/aset/

Style: serif (Times New Roman) 8 pt at column width 3.5 in / page width 7.16 in, Okabe-Ito palette (colour-blind
safe), Indonesian labels, comma decimal marks on axes and annotations.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
from sklearn.metrics import confusion_matrix  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
T, P = ROOT / "results" / "tables", ROOT / "data" / "processed"
SLIDE = "--slide" in sys.argv
NAVY = "--navy" in sys.argv
OUT = ROOT / "paper" / ("slides/v2/aset" if NAVY else "slides/aset" if SLIDE else "latex/gambar")
# isian kotak diagram: (pre-processing/masukan, model, evaluasi/urutan, ST)
KOTAK = (("#E3EBF6", "#C9D8EE", "#EEF2F8", "#DCE3EE") if NAVY else ("#DCEAF5", "#FBE9CF", "#DFF1E8", "#F2E0EB"))
S = ["W", "N1", "N2", "N3", "REM"]
COL1, COL2 = 3.5, 7.16
OK = {"blue": "#0072B2", "orange": "#E69F00", "green": "#009E73", "verm": "#D55E00", "sky": "#56B4E9",
      "purple": "#CC79A7", "yellow": "#F0E442", "grey": "#7F7F7F", "ink": "#1A1A1A", "light": "#E8E8E8"}
FS = 13 if SLIDE else 8

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": FS, "axes.labelsize": FS, "axes.titlesize": FS,
    "xtick.labelsize": FS - 1, "ytick.labelsize": FS - 1, "legend.fontsize": FS - 1,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "axes.titlelocation": "left", "axes.titleweight": "bold",
})
if SLIDE:  # sans-serif to match the Canva template; same Okabe-Ito palette
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
                         "mathtext.fontset": "dejavusans"})
MINUS = "−"


def f(x, d=1):
    s = f"{abs(x):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return (MINUS if x < 0 and round(abs(x), d) != 0 else "") + s


def comma_axis(ax, axis="y", d=0):
    fmt = FuncFormatter(lambda v, _: f(v, d))
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(fmt)


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / (f"{name}.png" if SLIDE else f"{name}.pdf")
    fig.savefig(path, dpi=300 if SLIDE else None)
    plt.close(fig)
    print("wrote", path.relative_to(ROOT))


def scale(w, h):
    return (w * 1.8, h * 1.8) if SLIDE else (w, h)


def rown(y, p):
    cm = confusion_matrix(y, p, labels=range(5)).astype(float)
    return 100 * cm / cm.sum(1, keepdims=True)


def box(ax, xy, w, h, text, fc, ec=OK["ink"], fs=None, bold=False):
    ax.add_patch(FancyBboxPatch(xy, w, h, boxstyle="round,pad=0.01,rounding_size=0.02", fc=fc, ec=ec, lw=0.6))
    ax.text(xy[0] + w / 2, xy[1] + h / 2, text, ha="center", va="center", fontsize=fs or (FS - 2.5 if SLIDE else FS - 1),
            fontweight="bold" if bold else "normal", linespacing=1.15)


def arrow(ax, a, b, color=OK["ink"]):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=0.7, color=color, shrinkA=0, shrinkB=0,
                                                    mutation_scale=7 if not SLIDE else 12))


# ----------------------------------------------------------------------------------- Gambar 1: pipeline
def it(word):
    """Italic word for mathtext labels; hyphens stay outside math so they are not turned into minus signs."""
    return "-".join(f"$\\it{{{p}}}$" for p in word.split("-"))


def gambar_pipeline():
    fig, ax = plt.subplots(figsize=scale(COL2, 2.45))
    ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis("off")
    pre, mod, ev, st = KOTAK
    fs = FS - 2.5 if SLIDE else FS - 1
    w, h, gap = 14.6, 9.0, 2.3
    x = [i * (w + gap) for i in range(6)]
    y1, y2 = 24.0, 4.0
    row1 = ["Sleep-EDF SC\n153 rekaman\n78 subjek",
            f"Label per {it('epoch')}\nR&K → AASM\ntak dinilai = −1",
            f"{it('Trimming')}\n±30 menit\n195.469 {it('epoch')}",
            f"Filter 0,3–35 Hz\nnormalisasi\nper rekaman"]
    for i, t in enumerate(row1):
        box(ax, (x[i], y1), w, h, t, pre, fs=fs)
        if i:
            arrow(ax, (x[i - 1] + w, y1 + h / 2), (x[i], y1 + h / 2))
    hh = 4.2
    box(ax, (x[4], y1 + h - hh), w, hh, f"{it('Baseline')} GBDT", mod, fs=fs)
    box(ax, (x[4], y1), w, hh, "CNN + Bi-LSTM", mod, fs=fs)
    box(ax, (x[5], y1 + h - hh), w, hh, f"SC-78: 10 {it('fold')}", ev, fs=fs)
    box(ax, (x[5], y1), w, hh, "SC-20: ablasi,\nkebocoran", ev, fs=fs)
    for yy in (y1 + h - hh / 2, y1 + hh / 2):
        arrow(ax, (x[3] + w, y1 + h / 2), (x[4], yy))
        arrow(ax, (x[4] + w, yy), (x[5], yy))
    row2 = [(0, "Sleep-EDF ST\n44 rekaman\n22 subjek", st),
            (1, f"Olah identik +\ntiruan {it('envelope')}\nEMG", st),
            (4, "Model akhir\n70 + 8 subjek SC\n3 " + it("seed"), mod),
            (5, f"Uji {it('zero-shot')}\n42.405 {it('epoch')}\nplasebo/temazepam", ev)]
    for i, t, c in row2:
        box(ax, (x[i], y2), w, h, t, c, fs=fs)
    arrow(ax, (x[0] + w, y2 + h / 2), (x[1], y2 + h / 2))
    arrow(ax, (x[1] + w, y2 + h / 2), (x[4], y2 + h / 2))
    arrow(ax, (x[4] + w, y2 + h / 2), (x[5], y2 + h / 2))
    ax.annotate("", xy=(x[4] + w / 2, y2 + h), xytext=(x[4] + w / 2, y1),
                arrowprops=dict(arrowstyle="-|>", lw=0.6, ls="--", color=OK["grey"], mutation_scale=7))
    ax.text(x[4] + w / 2 + 1, (y1 + y2 + h) / 2, "konfigurasi\nbeku", fontsize=fs - 1, color=OK["grey"], va="center")
    ax.text(0, 37.5, "Evaluasi utama: Sleep Cassette (SC)", fontsize=fs, fontweight="bold", va="center")
    ax.text(0, 17.0, "Uji eksternal: Sleep Telemetry (ST)", fontsize=fs, fontweight="bold", va="center")
    save(fig, "g1_pipeline")


# ----------------------------------------------------------------------------------- Gambar 2: arsitektur
def gambar_arsitektur():
    fig, ax = plt.subplots(figsize=scale(COL1, 3.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    inp, br, seq = KOTAK[0], KOTAK[1], KOTAK[2]
    fs = FS - 2.5 if SLIDE else FS - 1
    xs = [1, 34.5, 68]; w = 31
    ins = ["EEG Fpz-Cz, Pz-Oz\n2 × 3.000", "EOG horizontal\n1 × 3.000", f"{it('Envelope')} EMG\n1 × 30"]
    brs = ["Dua skala\nkernel 50 | 400\n→ 128\n262.400 param.",
           "Dua skala\nkernel 50 | 400\n→ 64\n65.872 param.",
           "Dua konvolusi\nkernel 5, 3\n→ 32\n1.712 param."]
    for x, a, b in zip(xs, ins, brs):
        box(ax, (x, 87), w, 11, a, inp, fs=fs)
        box(ax, (x, 60), w, 20, b, br, fs=fs)
        arrow(ax, (x + w / 2, 87), (x + w / 2, 80))
        arrow(ax, (x + w / 2, 60), (50, 54))
    box(ax, (12, 45), 76, 9, f"Gabung + {it('LayerNorm')}: 224 per {it('epoch')}", br, fs=fs)
    box(ax, (12, 24), 76, 14, f"Bi-LSTM 2 lapis, 128 unit per arah\njendela 20 {it('epoch')} (10 menit)\n757.760 param.", seq, fs=fs)
    box(ax, (12, 6), 76, 11, f"Linear → 5 kelas per {it('epoch')}\n({it('many-to-many')})", seq, fs=fs)
    arrow(ax, (50, 45), (50, 38)); arrow(ax, (50, 24), (50, 17))
    ax.text(90, 41.5, "×20", fontsize=fs, ha="left", va="center", color=OK["grey"])
    ax.text(50, 1, "Total 1.089.477 parameter", ha="center", fontsize=fs)
    save(fig, "g2_arsitektur")


# ----------------------------------------------------------------------------------- Gambar 3: distribusi kelas
def gambar_distribusi():
    recs = [r for r in json.load(open(ROOT / "results" / "eda" / "eda_records.json")) if r["set"] == "cassette"]
    full = np.sum([r["full"][:5] for r in recs], 0); trim = np.sum([r["trim"][:5] for r in recs], 0)
    assert full[0] == 285433 and trim[0] == 65941 and trim.sum() == 195469
    a, b = 100 * full / full.sum(), 100 * trim / trim.sum()
    fig, ax = plt.subplots(figsize=scale(COL1, 1.7))
    x = np.arange(5); wbar = 0.38
    ax.bar(x - wbar / 2, a, wbar, color=OK["grey"], label="Rekaman utuh (414.961 $\\it{epoch}$)")
    ax.bar(x + wbar / 2, b, wbar, color=OK["blue"], label="Sesudah $\\it{trimming}$ (195.469 $\\it{epoch}$)")
    for xi, v in zip(x, a):
        ax.text(xi - wbar / 2, v + 1, f(v), ha="center", fontsize=FS - 2)
    for xi, v in zip(x, b):
        ax.text(xi + wbar / 2, v + 1, f(v), ha="center", fontsize=FS - 2)
    ax.set_xticks(x, S); ax.set_ylabel("Porsi $\\it{epoch}$ (%)"); ax.set_ylim(0, 78)
    comma_axis(ax); ax.legend(frameon=False, loc="upper right")
    save(fig, "g3_distribusi_kelas")


# ----------------------------------------------------------------------------------- Gambar 4: konfusi SC-78
def heat(ax, m, title, cmap="Blues", vmin=0, vmax=100, signed=False):
    ax.imshow(m, cmap=cmap, vmin=vmin, vmax=vmax)
    for i in range(5):
        for j in range(5):
            v = m[i, j]
            txt = (("+" if round(v) > 0 else "") + f(v, 0)) if signed else f(v, 0)
            dark = abs(v) > (0.6 * vmax if not signed else 0.55 * vmax)
            ax.text(j, i, txt, ha="center", va="center", fontsize=FS - 1, color="white" if dark else OK["ink"])
    ax.set_xticks(range(5), S); ax.set_yticks(range(5), S)
    ax.set_xlabel("Prediksi"); ax.set_title(title, fontsize=FS)
    ax.spines[:].set_visible(False); ax.tick_params(length=0)


def gambar_konfusi_sc78():
    b = np.load(P / "baseline_predictions.npz"); y = b["y"]; k = y >= 0
    runs = sorted((P / "cnn_sc78_runs").glob("ce_seed*.npz"))
    cnn = np.mean([rown(y[k], np.load(r)["probs"][k].argmax(1)) for r in runs], 0)
    base = rown(y[k], b["pred_sc78"][k])
    assert abs(cnn[1, 1] - 50.7) < 0.06 and abs(base[1, 1] - 60.0) < 0.06
    fig, axes = plt.subplots(1, 2, figsize=scale(COL1, 1.85))
    heat(axes[0], base, "$\\it{Baseline}$ GBDT"); heat(axes[1], cnn, "CNN + Bi-LSTM")
    axes[0].set_ylabel("Label pakar"); axes[1].set_yticklabels([])
    fig.subplots_adjust(wspace=0.08)
    save(fig, "g4_konfusi_sc78")


# ----------------------------------------------------------------------------------- Gambar 5: per subjek SC-78
def gambar_per_subjek():
    d = pd.read_csv(T / "05_cnn_sc78_per_subject.csv", index_col=0)
    fig, (a, b) = plt.subplots(1, 2, figsize=scale(COL1, 1.85), gridspec_kw={"width_ratios": [1, 1.15]})
    better = d["diff"] > 0
    a.scatter(100 * d.loc[better, "baseline"], 100 * d.loc[better, "cnn"], s=9, color=OK["blue"], lw=0, label="CNN > GBDT (48)")
    a.scatter(100 * d.loc[~better, "baseline"], 100 * d.loc[~better, "cnn"], s=9, color=OK["verm"], lw=0, label="GBDT > CNN (30)")
    a.plot([38, 92], [38, 92], color=OK["grey"], lw=0.6, ls="--")
    for sid in d["diff"].nsmallest(3).index:
        a.annotate(f"S{sid}", (100 * d.loc[sid, "baseline"], 100 * d.loc[sid, "cnn"]), fontsize=FS - 2,
                   xytext=(3, -2), textcoords="offset points")
    a.set_xlim(38, 92); a.set_ylim(38, 92); a.set_aspect("equal")
    a.set_xlabel("\\MF{} GBDT"); a.set_ylabel("\\MF{} CNN + Bi-LSTM")
    a.set_xlabel("MF1 GBDT (%)"); a.set_ylabel("MF1 CNN + Bi-LSTM (%)")
    a.legend(frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), fontsize=FS - 2, handletextpad=0.1, borderaxespad=0.1)
    diff = np.sort(100 * d["diff"].to_numpy())
    b.bar(np.arange(len(diff)), diff, width=1.0, color=np.where(diff > 0, OK["blue"], OK["verm"]))
    b.axhline(0, color=OK["ink"], lw=0.5)
    b.axhline(diff.mean(), color=OK["ink"], lw=0.7, ls="--")
    b.text(2, diff.mean() + 1.2, f"rerata +{f(diff.mean(), 2)}", fontsize=FS - 2)
    b.set_xlabel("Subjek (diurutkan)"); b.set_ylabel("Selisih MF1 (poin)"); b.set_xticks([])
    comma_axis(b); comma_axis(a); comma_axis(a, "x")
    fig.subplots_adjust(wspace=0.45)
    save(fig, "g5_per_subjek_sc78")


# ----------------------------------------------------------------------------------- Gambar 6: forest plot
def gambar_forest():
    pr = pd.read_csv(T / "06_ablation_paired.csv", index_col=0)
    st = pd.read_csv(T / "08_st_paired_tests.csv", index_col=0)
    names = {"cnn_only": "Tanpa Bi-LSTM", "seq10": "Jendela 10 $\\it{epoch}$", "seq30": "Jendela 30 $\\it{epoch}$",
             "ce_w": "CE berbobot", "focal_uw": "$\\it{Focal}$ tanpa bobot", "focal": "$\\it{Focal}$ berbobot",
             "eeg_fpz": "EEG Fpz-Cz saja", "eeg_2ch": "EEG dua kanal", "eeg_eog": "EEG + EOG"}
    stn = {"CNN + Bi-LSTM - CNN EEG only (ST all)": "CNN + Bi-LSTM − CNN EEG saja",
           "CNN + Bi-LSTM - baseline GBDT (ST all)": "CNN − GBDT",
           "temazepam - placebo, CNN + Bi-LSTM": "Temazepam − plasebo (CNN)",
           "temazepam - placebo, CNN EEG only": "Temazepam − plasebo (EEG saja)",
           "temazepam - placebo, baseline GBDT": "Temazepam − plasebo (GBDT)"}
    rows = [(names[k], pr.loc[k]) for k in names] + [(None, None)] + [(stn[k], st.loc[k]) for k in stn]
    fig, ax = plt.subplots(figsize=scale(COL1, 3.2))
    ys, labels = [], []
    y = len(rows)
    for lab, r in rows:
        y -= 1
        if lab is None:
            continue
        sig = r["p (Holm)"] < 0.05
        c = OK["blue"] if sig else OK["grey"]
        ax.plot([r["CI low"], r["CI high"]], [y, y], color=c, lw=1.1)
        ax.plot(r["mean diff"], y, "o", ms=4, color=c, mfc=c if sig else "white", mew=1.0)
        ys.append(y); labels.append(lab)
    ax.axvline(0, color=OK["ink"], lw=0.6)
    ax.set_yticks(ys, labels)
    ax.axhline(len(rows) - 10.5, color=OK["light"], lw=4)
    ax.text(1.02, len(rows) - 1, "Ablasi SC-20\n(terhadap referensi)", transform=ax.get_yaxis_transform(), fontsize=FS - 2, va="top")
    ax.text(1.02, len(rows) - 11, "Uji eksternal ST", transform=ax.get_yaxis_transform(), fontsize=FS - 2, va="top")
    ax.set_xlabel("Selisih MF1 per subjek (poin), IK 95%")
    comma_axis(ax, "x")
    ax.plot([], [], "o", color=OK["blue"], ms=4, label="bermakna setelah Holm")
    ax.plot([], [], "o", color=OK["grey"], mfc="white", ms=4, label="tidak bermakna")
    ax.legend(frameon=False, loc="upper right", fontsize=FS - 2, borderaxespad=0.2)
    save(fig, "g6_forest")


# ----------------------------------------------------------------------------------- Gambar 7: ST plasebo vs temazepam
def gambar_st():
    q = np.load(ROOT / "paper" / "_ekstrak" / "st_pred_per_seed.npz")
    y, c = q["y"], q["condition"]
    mats = []
    for cv in (0, 1):
        m = (y >= 0) & (c == cv)
        mats.append(np.mean([rown(y[m], q[f"full_seed{s}"][m].argmax(1)) for s in range(3)], 0))
    assert abs(mats[0][4, 4] - 85.3) < 0.06 and abs(mats[1][4, 4] - 76.9) < 0.06
    diff = mats[1] - mats[0]
    fig, axes = plt.subplots(1, 3, figsize=scale(COL2, 2.25))
    heat(axes[0], mats[0], "Plasebo"); heat(axes[1], mats[1], "Temazepam")
    heat(axes[2], diff, "Temazepam − plasebo (poin)", cmap="RdBu", vmin=-12, vmax=12, signed=True)
    axes[0].set_ylabel("Label pakar")
    for a in axes[1:]:
        a.set_yticklabels([])
    for a in axes:
        a.add_patch(Rectangle((1.5, 3.5), 1, 1, fill=False, ec=OK["verm"], lw=1.4))
    fig.subplots_adjust(wspace=0.08)
    save(fig, "g7_st_konfusi")


# ------------------------------------------------------------------ slide-only figures (--slide)
def slide_kebocoran():
    """Leakage: subject-wise vs random epoch-wise split, SC-20 (fakta L-01..L-05; CNN one seed)."""
    lk = pd.read_csv(T / "06_ablation_leakage.csv", index_col=0)
    cnn = lk.loc["CNN by subject (seed 0)", "MF1"], lk.loc["CNN by epoch (leaky, seed 0)", "MF1"]
    gb = lk.loc["GBDT by subject", "MF1"], lk.loc["GBDT by epoch (leaky)", "MF1"]
    assert round(cnn[1] - cnn[0], 1) == 10.2 and round(gb[1] - gb[0], 1) == 7.0
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    x, w = np.arange(2), 0.36
    for i, (vals, name) in enumerate([(cnn, "CNN + Bi-LSTM"), (gb, "GBDT")]):
        ax.bar(i - w / 2, vals[0], w, color=OK["blue"], label="Per subjek (benar)" if i == 0 else None)
        ax.bar(i + w / 2, vals[1], w, color=OK["verm"], label="Acak per $\it{epoch}$ (bocor)" if i == 0 else None)
        for dx, v in [(-w / 2, vals[0]), (w / 2, vals[1])]:
            ax.text(i + dx, v + 0.6, f(v), ha="center", va="bottom", fontsize=FS)
        ax.annotate(f"+{f(vals[1] - vals[0])} poin", xy=(i, max(vals) + 4.2), ha="center", fontsize=FS + 2,
                    fontweight="bold", color=OK["verm"])
    ax.set_xticks(x, ["CNN + Bi-LSTM", "GBDT"])
    ax.set_ylim(60, 100); ax.set_ylabel("Macro-F1 (%)"); comma_axis(ax)
    ax.legend(loc="upper right", frameon=False, bbox_to_anchor=(1.0, 1.12), ncol=2)
    save(fig, "s1_kebocoran")


def slide_st_sinyal():
    """ST: per-subject MF1, CNN all signals vs EEG only (fakta ST-19: +3,17, 20 dari 22)."""
    d = pd.read_csv(T / "08_st_per_subject.csv", index_col=0)
    a, b = 100 * d["full all"], 100 * d["eeg all"]
    assert int((a > b).sum()) == 20 and len(d) == 22
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    for i in d.index:
        up = a[i] > b[i]
        ax.plot([0, 1], [b[i], a[i]], color=OK["blue"] if up else OK["verm"], lw=1.2, alpha=0.8, marker="o", ms=4)
    ax.plot([0, 1], [b.mean(), a.mean()], color=OK["ink"], lw=3, marker="o", ms=7)
    ax.set_xticks([0, 1], ["EEG saja", "EEG + EOG + EMG"]); ax.set_xlim(-0.25, 1.25)
    ax.set_ylabel("Macro-F1 per subjek di ST (%)"); comma_axis(ax)
    ax.text(1.06, a.mean(), "rerata", va="center", fontsize=FS - 1)
    ax.set_title("Naik pada 20 dari 22 subjek", fontsize=FS + 1)
    save(fig, "s2_st_sinyal")


def slide_rem_n2():
    """Temazepam: per-subject share of expert REM predicted N2, CNN (fakta ST-34: 16 dari 22)."""
    d = pd.read_csv(ROOT / "paper" / "_ekstrak" / "rem_n2_per_subjek.csv", index_col=0)
    a, b = 100 * d["CNN + Bi-LSTM|rem_n2_temazepam"], 100 * d["CNN + Bi-LSTM|rem_n2_plasebo"]
    assert int((a > b).sum()) == 16 and len(d) == 22
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    for i in d.index:
        up = a[i] > b[i]
        ax.plot([0, 1], [b[i], a[i]], color=OK["verm"] if up else OK["grey"], lw=1.2, alpha=0.8, marker="o", ms=4)
    ax.plot([0, 1], [b.median(), a.median()], color=OK["ink"], lw=3, marker="o", ms=7)
    ax.set_xticks([0, 1], ["Plasebo", "Temazepam"]); ax.set_xlim(-0.25, 1.25)
    ax.set_ylabel("REM pakar yang terbaca N2 (%)"); comma_axis(ax)
    ax.text(1.06, a.median(), "median", va="center", fontsize=FS - 1)
    ax.set_title("Naik pada 16 dari 22 subjek", fontsize=FS + 1)
    save(fig, "s3_rem_n2")


def slide_sinyal():
    """One 30-s epoch of N2 and REM from SC4001E (pre-processed cache, robust-scaled): the four input channels."""
    import sys as _s
    _s.path.insert(0, str(ROOT / "src"))
    import sleep_dl as sd
    rec = [r for r in sd.load_records(P / "sc", T / "02_cache_manifest.csv", subjects=[0]) if r["rec"].startswith("SC4001")][0]
    y = rec["labels"]
    mid = len(y) // 2
    pick = {k: mid + int(np.argmax(y[mid:] == k)) for k in (2, 4)}  # first N2 / REM epoch after mid-night
    fig, axes = plt.subplots(4, 2, figsize=(11, 5.2), sharex="col", sharey="row")
    t, te = np.arange(3000) / 100, np.arange(30) + 0.5
    rows = [("EEG Fpz-Cz", lambda i: rec["eeg"][i, 0], t), ("EEG Pz-Oz", lambda i: rec["eeg"][i, 1], t),
            ("EOG", lambda i: rec["eog"][i, 0], t), ("EMG", lambda i: rec["emg"][i, 0], te)]
    for c, (k, name) in enumerate([(2, "N2"), (4, "REM")]):
        for r, (lab, get, tt) in enumerate(rows):
            ax = axes[r, c]
            ax.plot(tt, np.asarray(get(pick[k]), dtype=float), color=[OK["blue"], OK["blue"], OK["green"], OK["verm"]][r],
                    lw=0.6 if r < 3 else 1.6)
            ax.set_yticks([]); ax.spines["left"].set_visible(False)
            if c == 0:
                ax.set_ylabel(lab, rotation=0, ha="right", va="center")
        axes[0, c].set_title(f"{name} (satu $\it{{epoch}}$ 30 detik)")
        axes[-1, c].set_xlabel("detik")
    fig.subplots_adjust(hspace=0.15, wspace=0.08)
    save(fig, "s4_sinyal")


def slide_fold():
    """Schematic of one SC-78 fold (fakta E-01: 10 folds, 7-8 test, 7-8 validation, rest training): one square per subject."""
    n, n_te, n_va = 78, 8, 8
    rng = np.random.default_rng(0)
    role = np.array(["latih"] * n, dtype=object)
    idx = rng.permutation(n)
    role[idx[:n_te]], role[idx[n_te:n_te + n_va]] = "uji", "validasi"
    col = ({"latih": "#D6E0EE", "validasi": "#6F8FBF", "uji": "#14284B"} if NAVY else
           {"latih": "#f3d9c8", "validasi": "#e9a36b", "uji": "#db4a2b"})
    fig, ax = plt.subplots(figsize=(13, 2.6))
    for i in range(n):
        r, c = divmod(i, 39)
        ax.add_patch(plt.Rectangle((c * 1.15, -r * 1.25), 1, 1, color=col[role[i]], lw=0))
    for j, (k, lab) in enumerate([("latih", "Latih (sisanya)"), ("validasi", "Validasi (7–8 subjek, penghentian dini)"),
                                  ("uji", "Uji (7–8 subjek)")]):
        x0 = [0, 9.5, 27][j]
        ax.add_patch(plt.Rectangle((x0, -3.1), 0.9, 0.9, color=col[k], lw=0))
        ax.text(x0 + 1.3, -2.65, lab, va="center", fontsize=FS + 1, color="#14284B" if NAVY else "#7a2a18")
    ax.set_xlim(-0.2, 39 * 1.15); ax.set_ylim(-3.4, 1.2); ax.set_aspect("equal"); ax.axis("off")
    fig.patch.set_facecolor("white" if NAVY else "#fcfaf4")
    save(fig, "s5_fold")


if __name__ == "__main__" and "--only" in sys.argv:
    pilih = sys.argv[sys.argv.index("--only") + 1].split(",")
    peta = {"g1": gambar_pipeline, "g2": gambar_arsitektur, "s1": slide_kebocoran, "s3": slide_rem_n2,
            "s5": slide_fold}
    for k in pilih:
        peta[k]()
elif __name__ == "__main__":
    gambar_pipeline()
    gambar_arsitektur()
    gambar_distribusi()
    gambar_konfusi_sc78()
    gambar_per_subjek()
    gambar_forest()
    gambar_st()
    if SLIDE:
        slide_kebocoran()
        slide_st_sinyal()
        slide_rem_n2()
        slide_sinyal()
        slide_fold()
