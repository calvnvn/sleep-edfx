"""Descriptive look at the three large per-subject failures in SC-78 (subjects 36, 17, 25), no retraining.

Reads saved predictions only (baseline_predictions.npz, cnn_sc78_runs/ce_seed*.npz) and reports, per failing subject:
label composition (% of scored epochs) vs the median of the other 75 subjects, per-class sensitivity for GBDT and
CNN + Bi-LSTM (CNN averaged over 3 seeds), the share of CNN predictions per class, and the largest CNN confusions.
Output feeds paper/fakta_angka.md (IDs E-16..) for the Discussion subsection on per-subject failures.

Usage: .venv/Scripts/python paper/tools/analisis_kegagalan.py
"""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "data" / "processed"
S = ["W", "N1", "N2", "N3", "REM"]
FAIL = [36, 17, 25]

b = np.load(P / "baseline_predictions.npz")
y, rec = b["y"].astype(int), b["rec"]
k = y >= 0
subj = np.array([int(r[3:5]) for r in rec])
runs = sorted((P / "cnn_sc78_runs").glob("ce_seed*.npz"))
cnn = [np.load(r)["probs"].argmax(1) for r in runs]
assert len(cnn) == 3


def comp(m):
    return np.array([100 * np.mean(y[m] == c) for c in range(5)])


def sens(pred, m):
    return np.array([100 * np.mean(pred[m & (y == c)] == c) if np.any(m & (y == c)) else np.nan for c in range(5)])


others = [s for s in np.unique(subj[k]) if s not in FAIL]
med = np.median([comp(k & (subj == s)) for s in others], 0)
print("median composition, other subjects:", " / ".join(f"{S[c]} {med[c]:.1f}" for c in range(5)))
cnn_med = np.nanmedian([np.mean([sens(p, k & (subj == s)) for p in cnn], 0) for s in others], 0)
print("median CNN sensitivity, other subjects:", " / ".join(f"{S[c]} {cnn_med[c]:.1f}" for c in range(5)))

for s in FAIL:
    m = k & (subj == s)
    recs = sorted(set(rec[m]))
    print(f"\nsubject {s}: recordings {recs}, scored epochs {m.sum()}")
    print("  composition:", " / ".join(f"{S[c]} {v:.1f}" for c, v in enumerate(comp(m))))
    print("  sens GBDT:  ", " / ".join(f"{S[c]} {v:.1f}" for c, v in enumerate(sens(b['pred_sc78'], m))))
    sc = np.mean([sens(p, m) for p in cnn], 0)
    print("  sens CNN:   ", " / ".join(f"{S[c]} {v:.1f}" for c, v in enumerate(sc)))
    share = np.mean([[100 * np.mean(p[m] == c) for c in range(5)] for p in cnn], 0)
    print("  CNN predicted share:", " / ".join(f"{S[c]} {v:.1f}" for c, v in enumerate(share)))
    # largest off-diagonal CNN confusions, as % of the true class (mean over seeds)
    conf = []
    for t in range(5):
        mt = m & (y == t)
        if mt.sum() == 0:
            continue
        for q in range(5):
            if q != t:
                conf.append((np.mean([100 * np.mean(p[mt] == q) for p in cnn]), S[t], S[q], int(mt.sum())))
    for v, t, q, n in sorted(conf, reverse=True)[:3]:
        print(f"  CNN {t} -> {q}: {v:.1f}% of {n} {t} epochs")
    for r in recs:
        mr = k & (rec == r)
        mf = []
        for p in cnn:
            f1 = []
            for c in range(5):
                tp = np.sum((p[mr] == c) & (y[mr] == c)); fp = np.sum((p[mr] == c) & (y[mr] != c)); fn = np.sum((p[mr] != c) & (y[mr] == c))
                f1.append(2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) else np.nan)
            mf.append(100 * np.nanmean(f1))
        print(f"  night {r}: epochs {mr.sum()}, CNN MF1 per night {np.mean(mf):.1f}")
