"""Number audit (Tahap 4.1): every number in the manuscript must trace to paper/fakta_angka.md.

Extracts every number from paper/latex/bagian/*.tex and paper/latex/tabel/*.tex (Indonesian format: comma decimal,
dot thousands; the English abstract uses point decimals and comma thousands), and checks it against all numbers
written in fakta_angka.md, allowing rounding of a more precise fact (e.g. fact 0,637694 matches text 0,64).
Excluded: years 1900-2030, cite/label/ref/cref arguments, figure file names, LaTeX lengths (pt, columnwidth).

Usage: .venv/Scripts/python paper/tools/audit_angka.py [--all] [--slides]
  --all     also lists matched numbers
  --slides  audits paper/slides/*.md instead (slide labels S1/C1/P1, timestamps m:ss, list numbering removed)
Output: unmatched numbers with context, to be reviewed one by one (paper/review/audit_angka.md).
"""
import re
import sys
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
FAKTA = PAPER / "fakta_angka.md"
SOURCES = sorted((PAPER / "latex" / "bagian").glob("*.tex")) + sorted((PAPER / "latex" / "tabel").glob("*.tex"))
OUT = PAPER / "review" / "audit_angka.md"
if "--slides" in sys.argv:
    SOURCES = sorted((PAPER / "slides").glob("*.md"))
    OUT = PAPER / "review" / "audit_angka_slide.md"

NUM_ID = re.compile(r"(?<![\w.,])[−-]?\d{1,3}(?:\.\d{3})+(?:,\d+)?(?![\w])|(?<![\w.,])[−-]?\d+(?:,\d+)?(?![\w])")


def parse_id(tok):
    """Indonesian token -> (value, decimals)."""
    tok = tok.replace("−", "").replace("-", "")
    intpart, _, dec = tok.partition(",")
    return float(intpart.replace(".", "") + ("." + dec if dec else "")), len(dec)


def parse_en(tok):
    tok = tok.replace("−", "").replace("-", "")
    intpart, _, dec = tok.partition(".")
    return float(intpart.replace(",", "") + ("." + dec if dec else "")), len(dec)


def fact_values():
    text = FAKTA.read_text(encoding="utf-8")
    vals = set()
    for tok in NUM_ID.findall(text):
        vals.add(parse_id(tok))
    return vals


def matches(v, d, facts):
    for fv, fd in facts:
        if fd >= d and round(fv, d) == round(v, d):
            return True
        if fd < d and abs(fv - v) < 1e-9:          # fact 78,0 vs text 78,00
            return True
    return False


def clean(t):
    if "--slides" in sys.argv:
        t = re.sub(r"\b[SCPT]\d+\b|\b\d+:\d\d\b|^\s*\d+\.\s|^#+.*$|\b0[1-4]\b|\b[123]D\b", " ", t, flags=re.M)
        return t
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(cite|label|ref|cref|Cref|includegraphics|input)\*?(\[[^\]]*\])?\{[^}]*\}", " ", t)
    t = re.sub(r"\\(setlength|tabcolsep|columnwidth|textwidth|vspace)[^\n]*?(pt|\})", " ", t)
    t = re.sub(r"\{@\{\}[^}]*\}|p\{0\.\d+\\columnwidth\}|\d+(\.\d+)?\\columnwidth|\d+(\.\d+)?pt", " ", t)
    t = re.sub(r"\\textsuperscript\{\w\}|EEG\\textsuperscript\{2\}", " ", t)
    t = re.sub(r"\\num\{([^}]*)\}", lambda m: m.group(1).replace(".", ","), t)
    return t


def main():
    facts = fact_values()
    unmatched, n_total = [], 0
    for f in SOURCES:
        raw = f.read_text(encoding="utf-8")
        english = f.name.startswith("00")
        if english:
            i = raw.index("{Abstract}")
            parts = [(clean(raw[:i]), False), (clean(raw[i:]), True)]
        else:
            parts = [(clean(raw), False)]
        for text, en in parts:
            pattern = re.compile(r"(?<![\w.,])[−-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w])|(?<![\w.,])[−-]?\d+(?:\.\d+)?(?![\w])") if en else NUM_ID
            for m in pattern.finditer(text):
                tok = m.group(0)
                v, d = (parse_en if en else parse_id)(tok)
                if d == 0 and 1900 <= v <= 2030:
                    continue
                n_total += 1
                ok = matches(v, d, facts)
                if not ok:
                    ctx = text[max(0, m.start() - 45):m.end() + 25].replace("\n", " ")
                    unmatched.append((f.name, tok, ctx))
                elif "--all" in sys.argv:
                    print(f"  ok {f.name}: {tok}")
    lines = [f"# Audit angka\n", f"{n_total} bilangan diperiksa; {len(unmatched)} tidak ditemukan di fakta_angka.md.\n",
             "| Berkas | Bilangan | Konteks | Tindakan |", "|---|---|---|---|"]
    for fn, tok, ctx in unmatched:
        lines.append(f"| {fn} | {tok} | {ctx.replace('|', '/')} | |")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{n_total} numbers checked, {len(unmatched)} unmatched -> {OUT.relative_to(PAPER.parent)}")
    for fn, tok, ctx in unmatched:
        print(f"  {fn:24s} {tok:>10s} | {ctx}")


if __name__ == "__main__":
    main()
