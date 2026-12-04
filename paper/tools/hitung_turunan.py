"""Derived numbers that are not stored in results/tables (read-only on data/processed and results/).

Usage: .venv/Scripts/python paper/tools/hitung_turunan.py > paper/_ekstrak/turunan.txt
Prints: (1) row-normalised confusion / sensitivity and precision for SC-78 and ST,
        (2) experiment-scale counts (models trained, folds, seeds, GPU minutes) from the saved runs.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix

ROOT = Path(__file__).resolve().parents[2]
P, T = ROOT / "data" / "processed", ROOT / "results" / "tables"
S = ["Wake", "N1", "N2", "N3", "REM"]


def rown(y, p):
    cm = confusion_matrix(y, p, labels=range(5)).astype(float)
    return 100 * cm / cm.sum(1, keepdims=True)


def prec(y, p):
    cm = confusion_matrix(y, p, labels=range(5)).astype(float)
    return 100 * np.diag(cm) / cm.sum(0)


def show(title, m):
    print(f"\n{title}\n" + pd.DataFrame(m, index=S, columns=S).round(1).to_string())


# ---------------------------------------------------------------- SC-78
b = np.load(P / "baseline_predictions.npz")
c = np.load(P / "cnn_sc78_predictions.npz")
assert (b["rec"] == c["rec"]).all()
y = c["y"]; k = y >= 0
pb, pc = b["pred_sc78"][k], c["probs"][k].argmax(1)
print("== SC-78 (CNN = ensemble of 3 seeds' mean probabilities; notebook figures average per-seed matrices)")
for name, p in [("baseline", pb), ("CNN ensemble", pc)]:
    cm = rown(y[k], p)
    print(f"{name:13s} sensitivity", dict(zip(S, np.diag(cm).round(1))))
    print(f"{name:13s} precision  ", dict(zip(S, prec(y[k], p).round(1))))
    print(f"{name:13s} predicted share %", dict(zip(S, (100 * np.bincount(p, minlength=5) / len(p)).round(1))))
print("true share %", dict(zip(S, (100 * np.bincount(y[k], minlength=5) / k.sum()).round(2))))
# per-seed runs (for seed-averaged sensitivity like notebook 05)
runs = sorted((P / "cnn_sc78_runs").glob("ce_seed*.npz"))
sens = [np.diag(rown(y[k], np.load(r)["probs"][k].argmax(1))) for r in runs]
precs = [prec(y[k], np.load(r)["probs"][k].argmax(1)) for r in runs]
print("CNN per-seed mean sensitivity", dict(zip(S, np.mean(sens, 0).round(1))))
print("CNN per-seed mean precision  ", dict(zip(S, np.mean(precs, 0).round(1))))

# ---------------------------------------------------------------- ST
z = np.load(P / "st_predictions.npz")
y, cond = z["y"], z["condition"]
for model, pred in [("CNN full (ensemble)", z["probs_full"].argmax(1)), ("CNN EEG only (ensemble)", z["probs_eeg"].argmax(1)),
                    ("GBDT", z["pred_gbdt"])]:
    print(f"\n== ST {model}")
    for cname, cv in [("placebo", 0), ("temazepam", 1)]:
        m = (y >= 0) & (cond == cv)
        show(f"{model} {cname}: row-normalised %", rown(y[m], pred[m]))

# ---------------------------------------------------------------- experiment scale
print("\n== scale: deep-learning models trained (folds per saved run)")
total, gpu = 0, 0.0
for d in ["cnn_sc20_runs", "cnn_sc78_runs", "ablation_sc20_runs"]:
    for f in sorted((P / d).glob("*.npz")):
        with np.load(f) as r:
            n, minutes = len(r["val_mf1"]), float(r["minutes"])
        total += n; gpu += minutes
        print(f"  {d}/{f.name}: {n} folds, {minutes:.1f} min")
fm = pd.read_csv(T / "08_final_models.csv")
total += len(fm); gpu += fm["minutes"].sum()
print(f"  final models (ST): {len(fm)} models, {fm['minutes'].sum():.1f} min")
print(f"TOTAL deep-learning models trained: {total}; GPU minutes in saved logs: {gpu:.0f} ({gpu / 60:.1f} h)")


# ---------------------------------------------------------------- stage changes per hour (SC-20, notebook 06 definition)
def transitions_per_hour(stages, rec):
    changes = sum(np.sum(np.diff(stages[rec == r]) != 0) for r in np.unique(rec))
    return changes / (len(stages) * 30 / 3600)


c20 = np.load(P / "cnn_sc20_predictions.npz")
sc20 = np.isin(b["rec"], c20["rec"])
yb, rb, pb20 = b["y"][sc20], b["rec"][sc20], b["pred_sc20"][sc20]
assert (rb == c20["rec"]).all()
t = yb >= 0
print("\n== SC-20 stage changes per hour (labelled epochs only)")
print("  expert  :", round(transitions_per_hour(yb[t], rb[t]), 4))
print("  baseline:", round(transitions_per_hour(pb20[t], rb[t]), 4))


# ---------------------------------------------------------------- age correlations with the official subject table
ages = pd.read_excel(ROOT / "data" / "raw" / "sleep-edfx" / "SC-subjects.xls").groupby("subject")["age"].first()
ps = pd.read_csv(T / "05_cnn_sc78_per_subject.csv", index_col=0)
ps["age_official"] = ages.reindex(ps.index)
print("\n== SC-78 age correlations (official age; notebook 05 used the EDF header of the last night)")
print("  subjects whose header age differs:", ps.index[ps["age"] != ps["age_official"]].tolist())
for col in ["baseline", "cnn", "diff"]:
    print(f"  r(age, {col}): official {np.corrcoef(ps['age_official'], ps[col])[0, 1]:.3f}, "
          f"header {np.corrcoef(ps['age'], ps[col])[0, 1]:.3f}")


# ---------------------------------------------------------------- ST per-seed confusion (needs prediksi_st_per_seed.py first)
ps_file = ROOT / "paper" / "_ekstrak" / "st_pred_per_seed.npz"
if ps_file.exists():
    q = np.load(ps_file)
    yq, cq = q["y"], q["condition"]
    for variant in ["full", "eeg"]:
        print(f"\n== ST {variant}: mean of per-seed row-normalised matrices (notebook 08 figure definition)")
        for cname, cv in [("placebo", 0), ("temazepam", 1)]:
            m = (yq >= 0) & (cq == cv)
            cm = np.mean([rown(yq[m], q[f"{variant}_seed{s}"][m].argmax(1)) for s in range(3)], axis=0)
            show(f"{variant} {cname}", cm)


# ---------------------------------------------------------------- SC-20 loss 2x2: sensitivity, precision, predicted share (per-seed mean)
yy = np.load(P / "cnn_sc20_predictions.npz")["y"]
k20 = yy >= 0
arms = {"ce": P / "cnn_sc20_runs" / "ce_seed{}.npz", "focal": P / "cnn_sc20_runs" / "focal_seed{}.npz",
        "ce_w": P / "ablation_sc20_runs" / "ce_w_seed{}.npz", "focal_uw": P / "ablation_sc20_runs" / "focal_uw_seed{}.npz"}
print("\n== SC-20 loss arms (mean over 3 seeds): sensitivity / precision / predicted share, %")
for arm, pat in arms.items():
    preds = [np.load(str(pat).format(s))["probs"][k20].argmax(1) for s in range(3)]
    sens = np.mean([np.diag(rown(yy[k20], p)) for p in preds], 0)
    pre = np.mean([prec(yy[k20], p) for p in preds], 0)
    share = np.mean([100 * np.bincount(p, minlength=5) / len(p) for p in preds], 0)
    print(f"  {arm:9s} sens {np.round(sens, 1)}  prec {np.round(pre, 1)}  share {np.round(share, 1)}")
print("  true share", np.round(100 * np.bincount(yy[k20], minlength=5) / k20.sum(), 1), "(order W N1 N2 N3 REM)")
