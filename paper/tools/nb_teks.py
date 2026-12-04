"""Extract markdown, code, and text outputs (no images) from notebooks.

Usage: .venv/Scripts/python paper/tools/nb_teks.py notebooks/01_eda.ipynb ... 
Writes paper/_ekstrak/nbXX.md for each notebook (XX = first two characters of the file name).
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "_ekstrak"
MAX_OUT_LINES = 400  # guard against very long text outputs


def text_of(src):
    return "".join(src) if isinstance(src, list) else str(src)


def outputs_text(outputs):
    parts = []
    for o in outputs:
        kind = o.get("output_type")
        if kind == "stream":
            parts.append(text_of(o.get("text", "")))
        elif kind in ("execute_result", "display_data"):
            data = o.get("data", {})
            if "text/plain" in data:
                parts.append(text_of(data["text/plain"]))
            elif "image/png" in data:
                parts.append("[gambar PNG dilewati]")
        elif kind == "error":
            parts.append(f"ERROR {o.get('ename')}: {o.get('evalue')}")
    txt = "\n".join(p.rstrip("\n") for p in parts if p)
    lines = txt.splitlines()
    if len(lines) > MAX_OUT_LINES:
        lines = lines[:MAX_OUT_LINES] + [f"... ({len(lines) - MAX_OUT_LINES} baris dipotong)"]
    return "\n".join(lines)


def convert(path: Path) -> Path:
    nb = json.loads(path.read_text(encoding="utf-8"))
    out = [f"# Ekstrak teks: {path.name}\n"]
    for i, cell in enumerate(nb["cells"]):
        src = text_of(cell.get("source", "")).rstrip()
        if cell["cell_type"] == "markdown":
            out.append(f"\n<!-- sel {i} markdown -->\n{src}\n")
        elif cell["cell_type"] == "code":
            out.append(f"\n<!-- sel {i} kode -->\n```python\n{src}\n```\n")
            res = outputs_text(cell.get("outputs", []))
            if res.strip():
                out.append(f"<!-- sel {i} keluaran -->\n```text\n{res}\n```\n")
    dest = OUT / f"nb{path.name[:2]}.md"
    dest.write_text("\n".join(out), encoding="utf-8")
    return dest


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for arg in sys.argv[1:]:
        d = convert(Path(arg))
        print(f"{arg} -> {d.name} ({d.stat().st_size / 1024:.1f} KB)")
