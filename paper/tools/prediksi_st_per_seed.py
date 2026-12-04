"""Re-run inference (no training) of the six saved final models on Sleep Telemetry, keeping each seed separately.

Notebook 08 saved only the seed-averaged probabilities (data/processed/st_predictions.npz). The per-seed
confusion matrices in its figure therefore cannot be redrawn from saved files; this script recomputes them.
Read-only on data/processed/final_models, data/processed/st and results/tables. Never trains: if a saved
configuration does not match the frozen notebook-08 configuration, the script stops.

Usage: .venv/Scripts/python paper/tools/prediksi_st_per_seed.py
Output: paper/_ekstrak/st_pred_per_seed.npz and a verification report on stdout.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
import sleep_dl as sd  # noqa: E402

ST_CACHE, ST_MANIFEST = ROOT / "data" / "processed" / "st", ROOT / "results" / "tables" / "07_st_manifest.csv"
MODELS_DIR = ROOT / "data" / "processed" / "final_models"
OUT = ROOT / "paper" / "_ekstrak" / "st_pred_per_seed.npz"
SEEDS = [0, 1, 2]
VAL_SUBJECTS = [27, 30, 46, 50, 64, 72, 76, 80]
CONFIG = dict(seq_len=20, train_stride=10, batch_size=32, lr=1e-3, weight_decay=1e-4, max_epochs=30, patience=6,
              grad_clip=1.0, focal_gamma=2.0, dropout=0.3, val_fraction=0.1, loss="ce")   # notebook 08, cell 1
VARIANTS = {"full": {}, "eeg": {"model": dict(eog=False, emg=False)}}


def load(variant, seed):
    cfg = {**CONFIG, **VARIANTS[variant]}
    key = json.dumps({**cfg, "seed": seed, "val": VAL_SUBJECTS}, sort_keys=True)
    saved = torch.load(MODELS_DIR / f"{variant}_seed{seed}.pt", map_location=sd.DEVICE)
    if saved["config"] != key:
        raise SystemExit(f"{variant} seed {seed}: saved configuration differs; refusing to continue (no training here)")
    model = sd.SleepNet(dropout=cfg["dropout"], **cfg.get("model", {})).to(sd.DEVICE)
    model.load_state_dict(saved["state"])
    return model


st_records = sd.load_records(ST_CACHE, ST_MANIFEST)
y = np.concatenate([r["labels"] for r in st_records])
probs = {}
for variant in VARIANTS:
    for seed in SEEDS:
        probs[f"{variant}_seed{seed}"] = np.concatenate(sd.predict_probs(load(variant, seed), st_records, CONFIG["seq_len"]))
        print(f"predicted {variant} seed {seed}")

# ---- verification 1: seed mean must equal the saved notebook-08 ensemble
ref = np.load(ROOT / "data" / "processed" / "st_predictions.npz")
assert (ref["y"] == y).all()
for variant in VARIANTS:
    mean = np.mean([probs[f"{variant}_seed{s}"] for s in SEEDS], axis=0)
    saved = ref[f"probs_{variant}"]
    print(f"{variant}: max |mean - saved| = {np.abs(mean - saved).max():.2e}; "
          f"argmax agreement {100 * (mean.argmax(1) == saved.argmax(1)).mean():.3f}%")

# ---- verification 2: per-seed metrics must equal results/tables/08_st_runs.csv
runs = pd.read_csv(ROOT / "results" / "tables" / "08_st_runs.csv")
names = {"full": "CNN + Bi-LSTM", "eeg": "CNN + Bi-LSTM, EEG only"}
keep = y >= 0
for variant in VARIANTS:
    for seed in SEEDS:
        m = sd.summarise(y[keep], probs[f"{variant}_seed{seed}"][keep].argmax(1))
        row = runs[(runs["model"] == names[variant]) & (runs["seed"] == seed) & (runs["data"].str.contains("all"))]
        print(f"{variant} seed {seed}: MF1 {100 * m['MF1']:.3f} (table {100 * float(row['MF1'].iloc[0]):.3f}), "
              f"kappa {m['kappa']:.4f} (table {float(row['kappa'].iloc[0]):.4f})")

np.savez_compressed(OUT, y=y, condition=ref["condition"], subject=ref["subject"], rec=ref["rec"], **probs)
print("saved", OUT)
