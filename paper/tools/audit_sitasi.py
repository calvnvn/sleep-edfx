"""Citation audit for paper/latex/refs.bib.

Checks
  1. every entry with a DOI resolves on Crossref, and Crossref's title and year match the entry;
  2. no duplicates (same DOI or same normalised title);
  3. every key has a status in paper/literatur/matriks_literatur.md; keys whose status is not [B] or [S] are listed;
  4. (when .tex files exist) every \cite key is in refs.bib and every refs.bib entry is cited.

Crossref is queried with a generic User-Agent and no personal data; answers are cached in
paper/_ekstrak/crossref_cache.json so repeated runs do not hit the API again.

Usage: .venv/Scripts/python paper/tools/audit_sitasi.py [--offline]
"""
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
BIB = PAPER / "latex" / "refs.bib"
MATRIX = PAPER / "literatur" / "matriks_literatur.md"
CACHE = PAPER / "_ekstrak" / "crossref_cache.json"
TEX_DIRS = [PAPER / "latex"]
UA = "paper-citation-audit/1.0 (academic project; contact withheld)"


def parse_bib(text):
    """Minimal BibTeX parser: @type{key, field = {..} or ".." or number, ...} with nested braces."""
    entries, i = {}, 0
    while (m := re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.S).search(text, i)):
        etype, key, j, depth = m.group(1).lower(), m.group(2), m.end(), 1
        start = j
        while depth and j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body, fields, k = text[start:j - 1], {}, 0
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            if fm.start() < k:
                continue
            name, k = fm.group(1).lower(), fm.end()
            if body[k] == "{":
                d, s = 0, k
                while True:
                    d += {"{": 1, "}": -1}.get(body[k], 0)
                    k += 1
                    if d == 0:
                        break
                fields[name] = body[s + 1:k - 1]
            elif body[k] == '"':
                e = body.index('"', k + 1)
                fields[name], k = body[k + 1:e], e + 1
            else:
                e = re.search(r"[,\n}]|$", body[k:]).start() + k
                fields[name], k = body[k:e].strip(), e
        entries[key] = {"type": etype, **fields}
        i = j
    return entries


def norm(s):
    s = unicodedata.normalize("NFKD", re.sub(r"[{}\]|\$[^$]*\$", "", s or "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()


def crossref(doi, cache, offline):
    if doi in cache:
        return cache[doi]
    if offline:
        return None
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
            msg = json.load(r)["message"]
        rec = {"title": (msg.get("title") or [""])[0],
               "year": (msg.get("issued", {}).get("date-parts") or [[None]])[0][0],
               "container": (msg.get("container-title") or [""])[0]}
    except urllib.error.HTTPError as e:
        rec = {"error": f"HTTP {e.code}"}
        if e.code == 404:                       # not a Crossref DOI (e.g. DataCite/PhysioNet): ask the DOI handle API
            try:
                h = "https://doi.org/api/handles/" + urllib.parse.quote(doi, safe="/")
                with urllib.request.urlopen(urllib.request.Request(h, headers={"User-Agent": UA}), timeout=30) as r:
                    if json.load(r).get("responseCode") == 1:
                        rec = {"title": None, "year": None, "container": "(registered DOI, not in Crossref)"}
            except Exception:
                pass
    except Exception as e:  # network problems are reported, not fatal
        return {"error": f"{type(e).__name__}: {e}"}
    cache[doi] = rec
    time.sleep(0.5)
    return rec


def matrix_status():
    """key -> status token found on the matrix row that starts with that key (or contains it in column 1)."""
    out = {}
    if MATRIX.exists():
        for line in MATRIX.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) > 3:
                st = next((c.replace("\\", "") for c in cells if re.fullmatch(r"\[[BASUK][^\]]*\]|KELUARKAN", c)), None)
                for key in re.findall(r"[a-z]+\d{4}[a-z0-9]*", cells[0]):
                    out[key] = st
    return out


def main():
    offline = "--offline" in sys.argv
    entries = parse_bib(BIB.read_text(encoding="utf-8"))
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    problems = []
    print(f"{len(entries)} entries in {BIB.relative_to(PAPER.parent)}")

    # 1. Crossref
    for key, e in entries.items():
        doi = e.get("doi", "").strip()
        if not doi:
            print(f"  [no DOI] {key} ({e['type']})")
            continue
        rec = crossref(doi, cache, offline)
        if rec is None:
            print(f"  [skipped offline] {key}")
            continue
        if "error" in rec:
            problems.append(f"{key}: Crossref {rec['error']} for {doi}")
            continue
        if rec["title"] is None:
            print(f"  [DOI] {key}: {rec['container']}; check title/year by hand")
            continue
        sim = difflib.SequenceMatcher(None, " ".join(norm(e.get("title"))), " ".join(norm(rec["title"]))).ratio()
        year_ok = str(rec["year"]) == str(e.get("year", "")).strip()
        flag = "OK " if sim >= 0.9 and year_ok else "CEK"
        if flag == "CEK":
            problems.append(f"{key}: title similarity {sim:.2f}, year bib {e.get('year')} vs Crossref {rec['year']}")
        print(f"  [{flag}] {key}: sim {sim:.2f}, year {e.get('year')}/{rec['year']}, {rec['container'][:50]}")
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")

    # 2. duplicates
    seen_doi, seen_title = {}, {}
    for key, e in entries.items():
        d, t = e.get("doi", "").lower().strip(), " ".join(norm(e.get("title")))
        for store, val in [(seen_doi, d), (seen_title, t)]:
            if val and val in store:
                problems.append(f"duplicate: {key} and {store[val]}")
            elif val:
                store[val] = key

    # 3. verification status
    status, notes = matrix_status(), []
    for key in entries:
        st = status.get(key)
        if st in ("[B]", "[S]"):
            continue
        if st in ("[A]", "[B*]"):
            notes.append(f"{key}: {st} -> must not carry numbers from the paper text (check in Tahap 4)")
        else:
            problems.append(f"{key}: status in matrix = {st}")

    # 4. citations in .tex
    tex = [p for d in TEX_DIRS for p in d.rglob("*.tex")]
    if tex:
        cited = set()
        for p in tex:
            for grp in re.findall(r"\\cite[a-z]*\*?(?:\[[^\]]*\])?\{([^}]*)\}", p.read_text(encoding="utf-8")):
                cited |= {k.strip() for k in grp.split(",") if k.strip()}
        problems += [f"cited but missing in refs.bib: {k}" for k in sorted(cited - entries.keys())]
        problems += [f"in refs.bib but never cited: {k}" for k in sorted(entries.keys() - cited)]
        print(f"{len(cited)} distinct keys cited in {len(tex)} .tex files")

    if notes:
        print("\nATTENTION (allowed, but check usage):")
        for n in notes:
            print("  -", n)
    print("\nPROBLEMS:" if problems else "\nNo problems found.")
    for p in problems:
        print("  -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
