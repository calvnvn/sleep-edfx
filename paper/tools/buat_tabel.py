"""Generate the paper's LaTeX tables from results/tables/*.csv (and saved runs for counts).

Usage: .venv/Scripts/python paper/tools/buat_tabel.py
Writes paper/latex/tabel/*.tex. Numbers are formatted the Indonesian way (comma decimal, dot thousands,
true minus). Every table cell traces to a CSV column; the fakta_angka.md IDs are given in comments.
Read-only on results/ and data/processed/.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[2]
T = ROOT / "results" / "tables"
P = ROOT / "data" / "processed"
OUT = ROOT / "paper" / "latex" / "tabel"
STAGES = ["Wake", "N1", "N2", "N3", "REM"]
MINUS = "−"


# ----------------------------------------------------------------------------------- formatting
def f(x, d=1):
    """Indonesian number: comma decimal, dot thousands, true minus."""
    s = f"{abs(float(x)):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return (MINUS if float(x) < 0 and float(s.replace(".", "").replace(",", ".")) != 0 else "") + s


def sgn(x, d=2):
    return ("+" if x > 0 else "") + f(x, d)


def pm(m, s, d=1):
    return f"{f(m, d)} ± {f(s, d)}"


def pv(p):
    return "< 0,001" if p < 0.001 else f(p, 3)


def ci(lo, hi, d=2):
    return f"[{f(lo, d)}; {f(hi, d)}]"


def paired(a, b, n_boot=10_000, seed=0):
    """Same algorithm as src/sleep_dl.py `paired` (verified against stored results below)."""
    d = (pd.Series(a) - pd.Series(b)).dropna().to_numpy()
    rng = np.random.default_rng(seed)
    boots = d[rng.integers(0, len(d), size=(n_boot, len(d)))].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return {"mean": 100 * d.mean(), "lo": 100 * lo, "hi": 100 * hi, "better": int((d > 0).sum()),
            "n": len(d), "p": wilcoxon(d).pvalue}


def write(name, body):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.tex").write_text("% Dibangkitkan oleh paper/tools/buat_tabel.py — jangan disunting langsung.\n"
                                     + body.strip() + "\n", encoding="utf-8")
    print("wrote", name)


def pct(df_row, cols, d=1):
    return [f(100 * float(df_row[c]), d) for c in cols]


# ----------------------------------------------------------------------------------- Tabel 1: skala
def tabel_skala():
    n_dl, gpu = 0, 0.0
    for d in ["cnn_sc20_runs", "cnn_sc78_runs", "ablation_sc20_runs"]:
        for fn in (P / d).glob("*.npz"):
            with np.load(fn) as z:
                n_dl += len(z["val_mf1"]); gpu += float(z["minutes"])
    fm = pd.read_csv(T / "08_final_models.csv")
    n_dl += len(fm); gpu += fm["minutes"].sum()
    n_gbdt = 20 + 4 * 20 + 20 + 10 + 1                                   # S-06
    n_pairs = (len(pd.read_csv(T / "04_cnn_sc20_paired_tests.csv")) + len(pd.read_csv(T / "05_cnn_sc78_paired_tests.csv"))
               + len(pd.read_csv(T / "05_cnn_sc78_age_groups.csv")) + len(pd.read_csv(T / "06_ablation_paired.csv"))
               + len(pd.read_csv(T / "06_ablation_loss_contrasts.csv")) + 1 + len(pd.read_csv(T / "08_st_paired_tests.csv"))
               + 4)  # REM -> N2 per subjek: 3 model + porsi REM pakar (paper/tools/rem_n2_per_subjek.py; ST-34..ST-37)
    assert (n_dl, n_gbdt, n_pairs) == (656, 131, 31), (n_dl, n_gbdt, n_pairs)
    rows = [
        ("Himpunan data", "SC-78 (153 rekaman, 78 subjek); SC-20 (bagian SC-78); ST (44 rekaman, 22 subjek)"),
        ("\\eng{Epoch} berlabel yang dinilai", f"{f(195469, 0)} (SC-78) + {f(42405, 0)} (ST) = {f(195469 + 42405, 0)}"),
        ("Sinyal masukan", "EEG Fpz-Cz, EEG Pz-Oz, EOG horizontal, \\eng{envelope} EMG"),
        ("\\eng{Pre-processing}", "label R\\&K → AASM; \\eng{trimming} ±30 menit; filter 0,3--35 Hz; \\eng{robust scaling}; $\\operatorname{arcsinh}$ EMG; pemeriksaan mutu; ST: tiruan \\eng{envelope} EMG"),
        ("Arsitektur", "3 cabang CNN (EEG dan EOG dua skala, EMG) + Bi-LSTM 2 lapis; 1.089.477 parameter"),
        ("Eksperimen", "CNN vs \\eng{baseline} (SC-20, SC-78); 9 lengan ablasi, termasuk 2×2 \\eng{loss}; kebocoran (CNN dan GBDT); uji eksternal ST (3 model, plasebo dan temazepam)"),
        ("Model \\eng{deep learning} yang dilatih", f"{n_dl} (12 konfigurasi; 3 \\eng{{seed}}, kecuali kebocoran 1; 10--20 \\eng{{fold}}, kecuali model akhir ST)"),
        ("Model GBDT yang dilatih", f"{n_gbdt} (total {n_dl + n_gbdt} model)"),
        ("Protokol evaluasi", "per subjek: 20 \\eng{fold} (SC-20), 10 \\eng{fold} (SC-78), subjek validasi terpisah di setiap \\eng{fold} untuk penghentian dini; uji \\eng{zero-shot} (ST)"),
        ("Perbandingan berpasangan per subjek", f"{n_pairs} (IK \\eng{{bootstrap}} {f(10000, 0)} ulangan, Wilcoxon; Holm pada 3 keluarga)"),
        ("Waktu GPU tercatat", f"≈ {f(gpu / 60, 0)} jam (RTX 3050 6 GB)"),
    ]
    body = "\n".join(f"{a} & {b} \\\\" for a, b in rows)
    write("tab_skala", rf"""
\begin{{table}}[!t]
\centering
\caption{{Skala eksperimen.}}
\label{{tab:skala}}
\footnotesize
\begin{{tabular}}{{@{{}}>{{\raggedright\arraybackslash}}p{{0.30\columnwidth}}>{{\raggedright\arraybackslash}}p{{0.64\columnwidth}}@{{}}}}
\toprule
Komponen & Nilai \\
\midrule
{body}
\bottomrule
\end{{tabular}}
\end{{table}}
""")


# ----------------------------------------------------------------------------------- Tabel 2: data
def tabel_data():
    ov = pd.read_csv(T / "01_dataset_overview.csv", index_col=0)
    sc = pd.read_csv(T / "02_cache_manifest.csv")
    st = pd.read_csv(T / "07_st_manifest.csv")
    cols = ["n_wake", "n_n1", "n_n2", "n_n3", "n_rem"]

    def share(df):
        c = df[cols].sum(); return " / ".join(f(100 * v / c.sum(), 1) for v in c)

    sc20 = sc[sc["subject"] < 20]
    assert sc[cols].sum().sum() == 195469 and sc20[cols].sum().sum() == 42307 and st["n_labeled"].sum() == 42405
    rows = [
        ("SC-78", 153, 78, "25--101", ov.loc["Mean duration (h)", "SC-78"], sc[cols].sum().sum(), share(sc), "Validasi silang"),
        ("SC-20", 39, 20, "25--34", ov.loc["Mean duration (h)", "SC-20"], sc20[cols].sum().sum(), share(sc20), "Pengembangan, ablasi"),
        ("ST", 44, 22, "18--79", ov.loc["Mean duration (h)", "ST"], st["n_labeled"].sum(), share(st), "Uji eksternal"),
    ]
    body = "\n".join(f"{a} & {b} & {c} & {d} & {f(e, 1)} & {f(n, 0)} & {s} & {r} \\\\" for a, b, c, d, e, n, s, r in rows)
    write("tab_data", rf"""
\begin{{table*}}[!t]
\centering
\caption{{Himpunan data. Porsi kelas dihitung atas \eng{{epoch}} berlabel sesudah \eng{{trimming}}.}}
\label{{tab:data}}
\footnotesize
\setlength{{\tabcolsep}}{{4pt}}
\begin{{tabular}}{{@{{}}lrrcrrcl@{{}}}}
\toprule
Data & Rekaman & Subjek & Usia (tahun) & Rerata durasi (jam) & \eng{{Epoch}} berlabel & W / N1 / N2 / N3 / REM (\%) & Peran \\
\midrule
{body}
\bottomrule
\end{{tabular}}
\end{{table*}}
""")


# ----------------------------------------------------------------------------------- Tabel 3: hasil utama
def tabel_hasil_utama():
    base = pd.read_csv(T / "03_baseline_metrics.csv", index_col=0)
    r20 = pd.read_csv(T / "04_cnn_sc20_runs.csv"); r20 = r20[r20["loss"] == "ce"]
    r78 = pd.read_csv(T / "05_cnn_sc78_runs.csv")
    ps20 = pd.read_csv(T / "04_cnn_sc20_per_subject.csv", index_col=0)
    ps78 = pd.read_csv(T / "05_cnn_sc78_per_subject.csv", index_col=0)
    t20 = paired(ps20["ce"], ps20["baseline"]); t78 = paired(ps78["cnn"], ps78["baseline"])
    stored = pd.read_csv(T / "05_cnn_sc78_paired_tests.csv").iloc[0]
    assert abs(t78["lo"] - stored["CI low"]) < 1e-9 and abs(t78["hi"] - stored["CI high"]) < 1e-9, "paired() mismatch"
    assert abs(t20["mean"] - 0.637694) < 1e-5 and abs(t20["p"] - 0.474905) < 1e-5

    f1 = [f"F1_{s}" for s in STAGES]

    def base_row(label, key):
        b = base.loc[key]
        return f"{label} & GBDT & {f(100 * b['ACC'])} & {f(100 * b['MF1'])} & {f(b['kappa'], 3)} & " + " & ".join(pct(b, f1)) + " & & & \\\\"

    def cnn_row(label, r, t):
        m, s = r.mean(numeric_only=True), r.std(numeric_only=True)
        return (f"{label} & CNN + Bi-LSTM & {pm(100 * m['ACC'], 100 * s['ACC'])} & {pm(100 * m['MF1'], 100 * s['MF1'])} & "
                f"{pm(m['kappa'], s['kappa'], 3)} & " + " & ".join(f(100 * m[c]) for c in f1)
                + f" & {sgn(t['mean'])} {ci(t['lo'], t['hi'])} & {t['better']}/{t['n']} & {pv(t['p'])} \\\\")

    body = "\n".join([base_row("SC-20", "SC-20 (20 folds)"), cnn_row("", r20, t20), "\\midrule",
                      base_row("SC-78", "SC-78 (10 folds)"), cnn_row("", r78, t78)])
    write("tab_hasil_utama", rf"""
\begin{{table*}}[!t]
\centering
\caption{{Hasil utama pada validasi silang per subjek. Metrik gabungan dihitung atas seluruh \eng{{epoch}} uji; CNN: rerata ± simpangan baku tiga \eng{{seed}}. $\Delta$: selisih \MF{{}} per subjek (CNN $-$ GBDT, poin) dengan IK \eng{{bootstrap}} 95\%; Lebih baik: jumlah subjek dengan \MF{{}} CNN > GBDT; $p$: uji Wilcoxon berpasangan.}}
\label{{tab:hasil}}
\footnotesize
\setlength{{\tabcolsep}}{{3.5pt}}
\begin{{tabular}}{{@{{}}llccccccccccc@{{}}}}
\toprule
Data & Model & Akurasi & \MF{{}} & κ & F1-W & F1-N1 & F1-N2 & F1-N3 & F1-REM & $\Delta$ [IK 95\%] & Lebih baik & $p$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}
\end{{table*}}
""")
    return t20


# ----------------------------------------------------------------------------------- Tabel 4: ablasi + kebocoran
ARM_NAMES = {"ce": "Referensi (CE, jendela 20)", "focal": "\\eng{Focal loss} berbobot", "ce_w": "CE berbobot",
             "focal_uw": "\\eng{Focal loss} tanpa bobot", "cnn_only": "Tanpa Bi-LSTM", "seq10": "Jendela 10 \\eng{epoch}",
             "seq30": "Jendela 30 \\eng{epoch}", "eeg_fpz": "EEG Fpz-Cz saja", "eeg_2ch": "EEG dua kanal",
             "eeg_eog": "EEG + EOG (tanpa EMG)"}


def tabel_ablasi():
    summ = pd.read_csv(T / "06_ablation_summary.csv", index_col=0)
    pr = pd.read_csv(T / "06_ablation_paired.csv", index_col=0)
    con = pd.read_csv(T / "06_ablation_loss_contrasts.csv", index_col=0)
    leak = pd.read_csv(T / "06_ablation_leakage.csv", index_col=0)
    order = ["ce", "cnn_only", "seq10", "seq30", "ce_w", "focal_uw", "focal", "eeg_fpz", "eeg_2ch", "eeg_eog"]
    lines = []
    for arm in order:
        mf = pm(summ.loc[arm, "MF1 mean"], summ.loc[arm, "MF1 sd"])
        if arm == "ce":
            lines.append(f"{ARM_NAMES[arm]} & {mf} & & & & \\\\")
            continue
        r = pr.loc[arm]
        name = f"\\textbf{{{ARM_NAMES[arm]}}}" if r["p (Holm)"] < 0.05 else ARM_NAMES[arm]
        lines.append(f"{name} & {mf} & {sgn(r['mean diff'])} {ci(r['CI low'], r['CI high'])} & {int(r['better'])} & "
                     f"{pv(r['p'])} & {pv(r['p (Holm)'])} \\\\")
        if arm in ("seq30", "focal"):
            lines.append("\\addlinespace")
    cname = {"class weights (average over gamma)": "Efek bobot kelas",
             "focusing gamma=2 (average over weights)": "Efek γ = 2",
             "interaction (weights effect at gamma 2 minus at gamma 0)": "Interaksi"}
    clines = [f"{cname[k]} & & {sgn(r['mean diff'])} {ci(r['CI low'], r['CI high'])} & {int(r['better'])} & {pv(r['p'])} & -- \\\\"
              for k, r in con.iterrows()]
    lk = leak
    llines = []
    for model, a, b in [("CNN + Bi-LSTM", "CNN by subject (seed 0)", "CNN by epoch (leaky, seed 0)"),
                        ("GBDT", "GBDT by subject", "GBDT by epoch (leaky)")]:
        A, B = lk.loc[a], lk.loc[b]
        llines.append(f"{model} & {f(A['MF1'])} & {f(B['MF1'])} & {sgn(B['MF1'] - A['MF1'], 1)} & "
                      f"{f(A['F1_N1'])} → {f(B['F1_N1'])} & {f(A['kappa'], 3)} → {f(B['kappa'], 3)} \\\\")
    write("tab_ablasi", rf"""
\begin{{table}}[!t]
\centering
\caption{{Ablasi pada SC-20 (20 subjek, tiga \eng{{seed}}) dan eksperimen kebocoran. $\Delta$: selisih \MF{{}} per subjek terhadap referensi (poin) dengan IK \eng{{bootstrap}} 95\%; $n_{{+}}$: jumlah subjek (dari 20) yang lebih baik daripada referensi; $p$: uji Wilcoxon; $p$ Holm: dikoreksi untuk sembilan lengan. Cetak tebal: bermakna setelah koreksi Holm. Bawah: \MF{{}} gabungan dengan pembagian per subjek dan pembagian acak per \eng{{epoch}}.}}
\label{{tab:ablasi}}
\scriptsize
\setlength{{\tabcolsep}}{{1.6pt}}
\begin{{tabular}}{{@{{}}lccccc@{{}}}}
\toprule
Lengan & \MF{{}} & $\Delta$ [IK 95\%] & $n_{{+}}$ & $p$ & $p$ Holm \\
\midrule
{chr(10).join(lines)}
\midrule
\multicolumn{{6}}{{@{{}}l}}{{\textit{{Kontras desain 2×2 (γ × bobot kelas), tanpa koreksi}}}} \\
{chr(10).join(clines)}
\bottomrule
\end{{tabular}}

\vspace{{4pt}}
\begin{{tabular}}{{@{{}}lccccc@{{}}}}
\toprule
\multicolumn{{6}}{{@{{}}l}}{{\textit{{Kebocoran: per subjek vs acak per \eng{{epoch}} (CNN satu \eng{{seed}})}}}} \\
Model & Per subjek & Acak &  Selisih & F1-N1 & κ \\
\midrule
{chr(10).join(llines)}
\bottomrule
\end{{tabular}}
\end{{table}}
""")


# ----------------------------------------------------------------------------------- Tabel 5: ST
def tabel_st():
    m = pd.read_csv(T / "08_st_metrics.csv", header=[0, 1], index_col=0)
    m.columns = [f"{a}|{b}" for a, b in m.columns]
    m = m.drop(index=[i for i in m.index if not isinstance(i, str) or i == "model"])
    pt = pd.read_csv(T / "08_st_paired_tests.csv", index_col=0)
    ag = pd.read_csv(T / "08_st_age_groups.csv", index_col=0).iloc[2:]

    def cell(model, metric, data):
        v = str(m.loc[model, f"{metric}|{data}"])
        if v in ("nan", "–", "-"):
            return "--"
        parts = [float(x) for x in v.replace("±", " ").split()]
        d = 3 if metric == "kappa" else 1
        return pm(parts[0], parts[1], d) if len(parts) == 2 else f(parts[0], d)

    names = {"CNN + Bi-LSTM": "CNN + Bi-LSTM", "CNN + Bi-LSTM, EEG only": "CNN, EEG saja", "Baseline GBDT": "GBDT"}
    rows = []
    for k, nm in names.items():
        rows.append(f"{nm} & {cell(k, 'MF1', 'SC-78 (10-fold CV)')} & {cell(k, 'MF1', 'ST all')} & {cell(k, 'MF1', 'ST placebo')} & "
                    f"{cell(k, 'MF1', 'ST temazepam')} & {cell(k, 'kappa', 'ST all')} & "
                    + " & ".join(cell(k, f'F1_{s}', 'ST all').split(' ±')[0] for s in STAGES) + " \\\\")
    tname = {"temazepam - placebo, CNN + Bi-LSTM": "Temazepam $-$ plasebo, CNN + Bi-LSTM",
             "temazepam - placebo, CNN EEG only": "Temazepam $-$ plasebo, CNN EEG saja",
             "temazepam - placebo, baseline GBDT": "Temazepam $-$ plasebo, GBDT",
             "CNN + Bi-LSTM - baseline GBDT (ST all)": "CNN + Bi-LSTM $-$ GBDT",
             "CNN + Bi-LSTM - CNN EEG only (ST all)": "CNN + Bi-LSTM $-$ CNN EEG saja"}
    prow = []
    for k, r in pt.iterrows():
        nm = tname[k]
        if r["p (Holm)"] < 0.05:
            nm = f"\\textbf{{{nm}}}"
        prow.append(f"\\multicolumn{{3}}{{@{{}}l}}{{{nm}}} & \\multicolumn{{3}}{{c}}{{{sgn(r['mean diff'])} {ci(r['CI low'], r['CI high'])}}} & "
                    f"{int(r['better'])}/22 & {pv(r['p'])} & \\multicolumn{{2}}{{c}}{{{pv(r['p (Holm)'])}}} & \\\\")
    arow = [f"\\multicolumn{{2}}{{@{{}}l}}{{{age.replace('-', '--')} tahun}} & {r.iloc[0]} / {r.iloc[1]} & "
            f"{f(float(r.iloc[2]))} & {f(float(r.iloc[3]))} & {f(float(r.iloc[4]))} & {f(float(r.iloc[5]))} & & & & \\\\"
            for age, r in ag.iterrows()]
    write("tab_st", rf"""
\begin{{table*}}[!t]
\centering
\caption{{Uji eksternal \eng{{zero-shot}} pada ST (22 subjek, 44 malam). Atas: metrik gabungan (rerata ± simpangan baku tiga \eng{{seed}}; F1 per kelas untuk ST seluruhnya). Tengah: selisih \MF{{}} per subjek (poin) dengan IK \eng{{bootstrap}} 95\%, Wilcoxon, dan koreksi Holm untuk lima perbandingan; cetak tebal: bermakna setelah koreksi. Bawah: \MF{{}} per subjek menurut kelompok usia, deskriptif; kelompok 18--39 tahun di SC-78 berisi usia 25--39 tahun.}}
\label{{tab:st}}
\footnotesize
\setlength{{\tabcolsep}}{{3.5pt}}
\begin{{tabular}}{{@{{}}lcccccccccc@{{}}}}
\toprule
Model & \MF{{}} SC-78 & \MF{{}} ST & Plasebo & Temazepam & κ ST & F1-W & F1-N1 & F1-N2 & F1-N3 & F1-REM \\
\midrule
{chr(10).join(rows)}
\midrule
\multicolumn{{3}}{{@{{}}l}}{{Perbandingan berpasangan}} & \multicolumn{{3}}{{c}}{{$\Delta$ [IK 95\%]}} & Lebih baik & $p$ & \multicolumn{{2}}{{c}}{{$p$ Holm}} & \\
\midrule
{chr(10).join(prow)}
\midrule
\multicolumn{{2}}{{@{{}}l}}{{Kelompok usia}} & Subjek SC / ST & CNN SC-78 & CNN ST & GBDT SC-78 & GBDT ST & & & & \\
\midrule
{chr(10).join(arow)}
\bottomrule
\end{{tabular}}
\end{{table*}}
""")


# ----------------------------------------------------------------------------------- Tabel 6: literatur
LIT = [  # model, masukan, fold, MF1, kappa, F1-N1, cite, note   (fakta LIT-07..LIT-10f, B-05/B-06, E-02/E-03)
    ("DeepSleepNet\\textsuperscript{a}", "Fpz-Cz", "20", "71,8", "0,70", "45,0", "supratak2017deepsleepnet,eldele2021attention"),
    ("SleepTransformer", "Fpz-Cz", "10", "74,3", "0,743", "40,4", "phan2022sleeptransformer"),
    ("AttnSleep\\textsuperscript{c}", "Fpz-Cz", "20", "75,1", "0,74", "42,0\\textsuperscript{b}", "eldele2021attention"),
    ("SeqSleepNet, 3 \\eng{epoch}\\textsuperscript{a}", "Fpz-Cz", "20", "76,3", "0,76", "46,0", "phan2019seqsleepnet,eldele2021attention"),
    ("\\eng{Baseline} GBDT (penelitian ini)", "EEG\\textsuperscript{2}+EOG+EMG", "10", "76,5", "0,739", "51,0", None),
    ("EEGSNet\\textsuperscript{c}", "Fpz-Cz", "20", "77,26", "0,77", "50,03", "li2022deep"),
    ("MMASleepNet", "EEG\\textsuperscript{2}+EOG+EMG", "10", "77,60", "0,761", "49,05", "zheng2022mmasleepnet"),
    ("\\textbf{CNN + Bi-LSTM (penelitian ini)}", "EEG\\textsuperscript{2}+EOG+EMG", "10", "\\textbf{78,0}", "\\textbf{0,774}", "\\textbf{52,7}", None),
    ("AttnSleep, 3 \\eng{epoch}\\textsuperscript{c}", "Fpz-Cz", "20", "78,1", "0,77", "47,4", "eldele2021attention"),
    ("XSleepNet2", "Fpz-Cz+EOG", "10", "78,7", "0,778", "--", "phan2022xsleepnet"),
    ("CMT\\textsuperscript{c}", "Fpz-Cz+EOG", "5", "79,4", "0,785", "54,3", "pradeepkumar2024toward"),
    ("SalientSleepNet", "Fpz-Cz+EOG", "20", "79,5", "--", "54,2", "jia2021salientsleepnet"),
]


def tabel_literatur():
    rows = []
    for model, inp, k, mf, ka, n1, cite in LIT:
        c = f"~\\cite{{{cite}}}" if cite else ""
        rows.append(f"{model}{c} & {inp} & {k} & {mf} & {ka} & {n1} \\\\")
    write("tab_literatur", rf"""
\begin{{table}}[!t]
\centering
\caption{{Perbandingan dengan model terbitan pada SC-78 dengan validasi silang per subjek, diurutkan menurut \MF{{}}.}}
\label{{tab:literatur}}
\scriptsize
\setlength{{\tabcolsep}}{{3pt}}
\begin{{tabular}}{{@{{}}llcccc@{{}}}}
\toprule
Model & Masukan & \eng{{Fold}} & \MF{{}} & κ & F1-N1 \\
\midrule
{chr(10).join(rows)}
\bottomrule
\multicolumn{{6}}{{@{{}}p{{0.95\columnwidth}}@{{}}}}{{\textsuperscript{{a}}Diuji ulang oleh Eldele dkk.~\cite{{eldele2021attention}}. \textsuperscript{{b}}Tabel lain di makalah yang sama memberi 42,1. \textsuperscript{{c}}Titik penghentian pelatihan atau hiperparameter dipilih dengan \eng{{fold}} uji~\cite{{li2022deep,eldele2021attention,pradeepkumar2024toward}}. EEG\textsuperscript{{2}}: Fpz-Cz dan Pz-Oz. Protokol, aturan \eng{{trimming}}, dan sumber angka (laporan sendiri atau uji ulang) berbeda antarbaris.}}
\end{{tabular}}
\end{{table}}
""")


if __name__ == "__main__":
    tabel_skala()
    tabel_data()
    t20 = tabel_hasil_utama()
    print(f"SC-20 CNN-baseline paired: {t20}")
    tabel_ablasi()
    tabel_st()
    tabel_literatur()
