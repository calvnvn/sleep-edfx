"""Per-subject test of the REM -> N2 shift under temazepam on Sleep Telemetry (Tahap 4, follow-up to R1-12).

The paper reported the shift only on pooled epochs (seed-averaged confusion matrices). Here the same quantity is
computed per subject and night: the share of expert-REM epochs that a model predicts as N2. For the CNN models it is
computed per seed and then averaged over the three seeds (as DEF-06); GBDT has a single prediction. The paired
difference temazepam - placebo is summarised with sleep_dl.paired (bootstrap CI over subjects, 10,000 resamples,
seed 0; count of subjects with an increase; two-sided Wilcoxon), i.e. the same protocol as every other comparison.
Exploratory: no new model, no tuning, read-only on saved predictions.

Usage: .venv/Scripts/python paper/tools/rem_n2_per_subjek.py
Output: stdout summary and paper/_ekstrak/rem_n2_per_subjek.csv (one row per subject).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
import sleep_dl as sd  # noqa: E402

N2, REM = 2, 4
PLACEBO, TEMAZEPAM = 0, 1
MIN_REM = 20          # sensitivity analysis: at least 10 minutes of expert REM in each night

ps = np.load(ROOT / "paper" / "_ekstrak" / "st_pred_per_seed.npz")
ref = np.load(ROOT / "data" / "processed" / "st_predictions.npz")
y, subj, cond = ps["y"], ps["subject"], ps["condition"]
assert (ref["y"] == y).all() and (ref["subject"] == subj).all() and (ref["condition"] == cond).all()

preds = {
    "CNN + Bi-LSTM": [ps[f"full_seed{s}"].argmax(1) for s in range(3)],
    "CNN EEG saja": [ps[f"eeg_seed{s}"].argmax(1) for s in range(3)],
    "GBDT": [ref["pred_gbdt"].astype(int)],
}


def share(pred_list, mask):
    """Mean over seeds of (#REM predicted as N2) / (#expert REM) and REM sensitivity, within mask."""
    rem = mask & (y == REM)
    n = int(rem.sum())
    if n == 0:
        return np.nan, np.nan, 0
    to_n2 = np.mean([(p[rem] == N2).mean() for p in pred_list])
    sens = np.mean([(p[rem] == REM).mean() for p in pred_list])
    return to_n2, sens, n


rows = []
for s in np.unique(subj):
    row = {"subject": int(s)}
    for c, cname in [(PLACEBO, "plasebo"), (TEMAZEPAM, "temazepam")]:
        m = (subj == s) & (cond == c)
        lab = m & (y >= 0)
        row[f"n_rem_{cname}"] = int((m & (y == REM)).sum())
        row[f"porsi_rem_pakar_{cname}"] = (y[lab] == REM).mean()
        for model, pl in preds.items():
            to_n2, sens, _ = share(pl, m)
            row[f"{model}|rem_n2_{cname}"] = to_n2
            row[f"{model}|sens_rem_{cname}"] = sens
    rows.append(row)
df = pd.DataFrame(rows).set_index("subject")

# consistency check against the pooled figures in the paper (ST-24, ST-28, ST-29)
for model, pl in preds.items():
    pooled = [share(pl, cond == c)[0] for c in (PLACEBO, TEMAZEPAM)]
    print(f"pooled check {model}: REM->N2 {100 * pooled[0]:.1f}% -> {100 * pooled[1]:.1f}%")

print(f"\nexpert REM epochs per night: min {df[['n_rem_plasebo', 'n_rem_temazepam']].min().min()}, "
      f"median {np.median(df[['n_rem_plasebo', 'n_rem_temazepam']].values):.0f}")

out = []
for label, sub in [("semua subjek", df), (f">= {MIN_REM} epoch REM per malam",
                                            df[(df.n_rem_plasebo >= MIN_REM) & (df.n_rem_temazepam >= MIN_REM)])]:
    print(f"\n== {label}: {len(sub)} subjek")
    for model in preds:
        for q, name in [("rem_n2", "REM->N2 (naik = memburuk)"), ("sens_rem", "sensitivitas REM")]:
            a, b = sub[f"{model}|{q}_temazepam"], sub[f"{model}|{q}_plasebo"]
            r = sd.paired(a, b)
            med_p, med_t = 100 * b.median(), 100 * a.median()
            print(f"  {model:14s} {name:26s} median {med_p:5.1f} -> {med_t:5.1f}; "
                  f"temazepam - plasebo {r['mean diff']:+.2f} [{r['CI low']:.2f}; {r['CI high']:.2f}] poin, "
                  f"naik pada {r['better']}/{r['subjects']}, p = {r['p']:.4f}")
            out.append({"himpunan": label, "model": model, "besaran": q, **r,
                        "median plasebo": med_p, "median temazepam": med_t})
    d = 100 * (sub["porsi_rem_pakar_temazepam"] - sub["porsi_rem_pakar_plasebo"])
    r = sd.paired(sub["porsi_rem_pakar_temazepam"], sub["porsi_rem_pakar_plasebo"])
    print(f"  porsi REM pakar: temazepam - plasebo {r['mean diff']:+.2f} [{r['CI low']:.2f}; {r['CI high']:.2f}] "
          f"poin persentase, naik pada {r['better']}/{r['subjects']}, p = {r['p']:.4f}")

# Holm over the three models for the main quantity (REM->N2, all subjects), as one exploratory family
main = [o for o in out if o["himpunan"] == "semua subjek" and o["besaran"] == "rem_n2"]
for o, adj in zip(main, sd.holm([o["p"] for o in main])):
    print(f"Holm (3 model) REM->N2 {o['model']}: p = {o['p']:.4f}, Holm {adj:.4f}")

df.to_csv(ROOT / "paper" / "_ekstrak" / "rem_n2_per_subjek.csv")
pd.DataFrame(out).to_csv(ROOT / "paper" / "_ekstrak" / "rem_n2_ringkasan.csv", index=False)
print("\nsaved paper/_ekstrak/rem_n2_per_subjek.csv and rem_n2_ringkasan.csv")
