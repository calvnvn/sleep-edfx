"""Quick manuscript checks (runbook Lampiran C): words per section, forbidden phrases, non-standard spellings.

Usage: .venv/Scripts/python paper/tools/cek_naskah.py
"""
import re
from pathlib import Path

BAGIAN = Path(__file__).resolve().parents[1] / "latex" / "bagian"
FORBIDDEN = ["Di era", "Tidak dapat dipungkiri", "memegang peran", "secara komprehensif", "menariknya",
             "perlu digarisbawahi", "solusi inovatif", "revolusioner", "holistik", "sinergi", "sangat signifikan",
             "signifikan", "\u2014"]
NONSTANDARD = ["analisa", "metoda", "resiko", "praktek", "dari pada", "sistim", "obyek", "frekwensi", "kwalitas",
               "tehnik", "karakteristik-karakteristik"]
OPENERS = ["Selain itu,", "Lebih lanjut,"]


def words(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\begin\{(figure\*?|table\*?)\}.*?\\end\{\1\}", "", t, flags=re.S)
    t = re.sub(r"\\(input|label|cite|cref|Cref|ref|includegraphics)\*?(\[[^\]]*\])?\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    t = re.sub(r"[{}\[\]$~\\]", " ", t)
    return len([w for w in t.split() if re.search(r"\w", w)])


def main():
    total = 0
    for f in sorted(BAGIAN.glob("*.tex")):
        t = f.read_text(encoding="utf-8")
        if f.name.startswith("00"):
            i = t.index("{Abstract}")
            print(f"{f.stem:16s} ID {words(t[:i])} | EN {words(t[i:])}")
        else:
            n = words(t)
            total += n
            print(f"{f.stem:16s} {n}")
    print(f"isi tanpa abstrak: {total}")
    found = False
    for f in sorted(BAGIAN.glob("*.tex")):
        t = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
        for b in FORBIDDEN + NONSTANDARD:
            for m in re.finditer(re.escape(b), t, flags=re.I):
                found = True
                print(f"  {f.name}: '{b}' ... {t[max(0, m.start() - 40):m.end() + 30]!r}")
        for o in OPENERS:
            if t.count(o) > 1:
                found = True
                print(f"  {f.name}: pembuka '{o}' x{t.count(o)}")
    print("frasa/ejaan: bersih" if not found else "frasa/ejaan: lihat di atas")


if __name__ == "__main__":
    main()
