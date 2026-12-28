#!/usr/bin/env python3
"""How much is known, counted over the 107 rows of analysis/compared-page/series.csv.   python3 -B analysis/one-story/known.py > analysis/one-story/known.txt"""
import collections as C, csv
R = list(csv.DictReader(open("analysis/compared-page/series.csv", encoding="utf-8"))); n = len(R); print("rows", n)
print("SOURCE", dict(C.Counter((r["source_sure"] or ("not known" if r["source"] == "unknown" else "no copy")) for r in R)))
print("  kinds, proven or likely:", dict(C.Counter(r["source"] for r in R if r["source_sure"] in ("proven", "likely"))), "| possible:", ", ".join(r["name"] for r in R if r["source_sure"] == "possible"))
def sound(r):
    k = [x for x in r["sound"].split("; ") if x]
    if not k: return "no copy"
    if k == ["silence"] or k == ["no soundtrack"]: return "silent"
    if set(k) == {"unidentified"}: return "nothing identified"
    return "partly identified" if "unidentified" in k else "every sound identified"
print("SOUND", dict(C.Counter(map(sound, R))))
print("SIZE", dict(C.Counter(r["size_sure"] or "not known" for r in R)))
b = [r["name"] for r in R if r["source"] == "unknown" and sound(r) == "nothing identified"]; print("NEITHER", len(b), ", ".join(b))
print("STATE", dict(C.Counter(r["state"] or "no state" for r in R)))
