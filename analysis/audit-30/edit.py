"""Replace exact passages in wiki pages; stop if one is not found exactly once. Usage: edit.py EDITS.json (list of [page, old, new])"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "wiki/pages"
bad = 0
for page, old, new in json.load(open(sys.argv[1])):
    f = P / page; t = f.read_text()
    if t.count(old) != 1: print("NOT DONE", t.count(old), page, old[:70]); bad += 1; continue
    f.write_text(t.replace(old, new))
print("failed:", bad)
