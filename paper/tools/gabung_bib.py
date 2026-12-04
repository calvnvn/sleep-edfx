"""Build paper/latex/refs.bib from verified reading notes and the standard references.

Sources: the first ```bibtex block of every paper/literatur/catatan_baca/<key>.md whose status line is not
KELUARKAN, plus paper/literatur/_standar.bib. The BibTeX key must equal the note's file name.
Prints a status table (key, status from the note) so the selection can be reviewed.

Usage: .venv/Scripts/python paper/tools/gabung_bib.py
"""
import re
import sys
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
NOTES = PAPER / "literatur" / "catatan_baca"
STANDARD = PAPER / "literatur" / "_standar.bib"
EXCLUDED = PAPER / "literatur" / "_dikeluarkan.txt"
OUT = PAPER / "latex" / "refs.bib"


def main():
    blocks, rows, problems = [], [], []
    excluded = {}
    if EXCLUDED.exists():
        for line in EXCLUDED.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                k, _, why = line.partition("|")
                excluded[k.strip()] = why.strip()
    for note in sorted(NOTES.glob("*.md")):
        if note.name.startswith("_"):
            continue
        text = note.read_text(encoding="utf-8")
        st = re.search(r"\*\*Status:\*\*\s*(.+)", text)
        status = st.group(1).strip() if st else "?"
        tag = re.search(r"\[[BAS]\]|KELUARKAN", status)
        tag = tag.group(0) if tag else "?"
        rows.append((note.stem, tag, status[:70]))
        if tag == "KELUARKAN" or note.stem in excluded:
            rows[-1] = (note.stem, "DIKELUARKAN", excluded.get(note.stem, status)[:70])
            continue
        m = re.search(r"```bibtex\s*(.*?)```", text, re.S)
        if not m:
            problems.append(f"{note.stem}: no bibtex block")
            continue
        entry = m.group(1).strip()
        key = re.match(r"@\w+\s*\{\s*([^,\s]+)", entry)
        if not key or key.group(1) != note.stem:
            problems.append(f"{note.stem}: bibtex key {key.group(1) if key else None} differs from file name")
        blocks.append(f"% {note.stem} | status {tag} | catatan_baca/{note.name}\n{entry}\n")
    std = STANDARD.read_text(encoding="utf-8")
    for k in excluded:
        std = re.sub(r"@\w+\{" + re.escape(k) + r",.*?\n\}\n", "", std, flags=re.S)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("% Dibangkitkan oleh paper/tools/gabung_bib.py — jangan disunting langsung.\n\n"
                   + "\n".join(blocks) + "\n% ---- rujukan standar ([S]) ----\n" + std, encoding="utf-8")
    n_std = len(re.findall(r"^@\w+\{", std, re.M))
    print(f"{len(blocks)} entries from notes + {n_std} standard = {len(blocks) + n_std} -> {OUT.relative_to(PAPER.parent)}")
    for k, tag, s in rows:
        print(f"  {tag:10s} {k:36s} {s}")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
