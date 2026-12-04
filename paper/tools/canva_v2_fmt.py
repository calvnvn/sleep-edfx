"""Buat operasi format_text untuk satu halaman dek v2.
Pakai: python paper/tools/canva_v2_fmt.py <no_halaman> <id_teks_1> <id_teks_2> ...
ID teks diberikan berurutan sesuai urutan add_text di pNN_add.json (ID elemen saja, mis. LBxxxx)."""
import json
import sys
from pathlib import Path

from canva_v2 import OPS, PAGE  # noqa: E402

n = int(sys.argv[1])
ids = sys.argv[2:]
fmt = json.loads((OPS / f"p{n:02d}_fmt.json").read_text(encoding="utf-8"))
assert len(ids) == len(fmt), f"jumlah id {len(ids)} != jumlah teks {len(fmt)}"
ops = [{"type": "format_text", "locator_id": f"{PAGE[n]}-{i}", "formatting": f["formatting"]}
       for i, f in zip(ids, fmt)]
print(json.dumps(ops, ensure_ascii=False))
