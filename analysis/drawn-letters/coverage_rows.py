"""Rows for analysis/coverage/coverage.tsv from plant2-0.tsv and plant2-1.tsv.   PY -B analysis/drawn-letters/coverage_rows.py > analysis/drawn-letters/coverage_rows.tsv"""
import csv, re
S = {}; T = {}
for p in (0, 1):
    for r in csv.DictReader(open(f"analysis/drawn-letters/plant2-{p}.tsv"), delimiter="\t"):
        if r["contrast"] == "1.0": T.setdefault(r["picture"], {})[int(r["height"])] = int(r["found"]) / int(r["of"])
for k, v in T.items():                      # the lowest height from which every tested height up to 24 (or 40) was found in 8 of 10 places
    h = [c for c in sorted(v) if c <= 24]; ok = [c for i, c in enumerate(h) if all(v[q] >= .8 for q in h[i:])]; S[k] = str(ok[0]) if ok and min(v[q] for q in h if q >= ok[0]) >= .8 else "40" if v.get(40, 0) >= .8 else "none"
S["UPRIGHT, frames 166 to 235"] = "none"
A = "test-log-pictures#does-any-other-flat-picture-hold-drawn-letters"; old = {r["video"]: r for r in csv.DictReader(open("analysis/coverage/coverage.tsv", encoding="utf-8"), delimiter="\t") if r["technique"] == "small-marks"}
V = {"LOCK": ["LOCK"], "RELOCK": ["RELOCK"], "BRILL": ["BRILL"], "BRILL 49999 (long)": ["BRILL 49999"], "BRINE": ["BRINE"], "NIL": ["NIL"], "BROTHER": ["BROTHER"], "CLEAN": ["CLEAN"], "FOND": ["FOND lines", "FOND bands"], "DEPTH": ["DEPTH"], "BROAD": ["BROAD"], "RAPID": ["RAPID"], "LOYAL": ["LOYAL"], "BRING": ["BRING"], "PORT": ["PORT"], "RUN": ["RUN"], "NODE": ["NODE"], "CFO": ["CFO"], "GEN": ["GEN"], "COEF": ["COEF"], "FORM": ["FORM"], "FMI": ["FMI"], "REVI": ["REVI"], "CAB": ["CAB"], "LEE": ["LEE"], "EL": ["EL"], "RIA": ["RIA"], "MUL": ["MUL"],
     "⊕BROTHER": ["SN BROTHER"], "⊕RATE": ["SN RATE"], "⊕BELT": ["SN BELT"], "GOLDEN": [k for k in S if k.startswith("GOLDEN ")], "HARVEST": [k for k in S if k.startswith("HARVEST ")], "JALVINSACH": ["JALVINSACH, rows moved back"], "SECOND": ["SECOND"], "STRAND": ["STRAND 0 to 99"], "DELOCK": [k for k in S if k.startswith("DELOCK")], "LANYARD": ["LANYARD, average"], "UPRIGHT": ["UPRIGHT, frames 166 to 235"], "DUAL": ["DUAL, flat"], **{f"Season {n}": [f"Season {n}, straightened"] for n in ("4", "5", "6", "7b", "16", "17")}}
print("video\ttechnique\tstate\tpart\ttests\tnote")
for v, ks in V.items():
    n = [S[k] for k in ks]; o = old.get(v); t = "; ".join([o["tests"]] if o and o["tests"] else []) ; t = (t + "; " if t else "") + A; num = [int(x) for x in n if x != "none"]
    if v.startswith("Season"): st, note = "nothing found" if num else "undecided", "Large shapes only: no lettering " + (f"{num[0]} or more videos high" if num else "seen, but control words were not found reliably") + " in the straightened picture, whose layout is approximate"
    elif not num: st, note = "undecided", "The picture is too small, too full or too incomplete: drawn control words were not found reliably at any height"
    elif v == "HARVEST": st, note = "found", o["note"] + ". No second text found in the other panels"
    elif v == "GOLDEN": st, note = "undecided", o["note"] + f". No other lettering; control words found from, by panel, {min(num)} to {max(num)} pixels" + (", none in some" if "none" in n else "")
    elif v == "BROTHER": st, note = "undecided", "A band of outlined bars at the left edge resembles letters; no word fits it. Elsewhere none of 16 pixels or more"
    else: st, note = "undecided" if v == "DELOCK" else "nothing found", f"No drawn letters {max(num)} pixels high or more at full contrast. Smaller or fainter ones may be missed" + (". Under the grid the control words were not found" if v == "DELOCK" else "")
    if o and o["state"] == "found" and v != "HARVEST": note = o["note"] + ". " + note
    if v == "BROAD": note += ". DOG and LUNA are no better than chance"
    print("\t".join([v, "small-marks", o["state"] if o and o["state"] == "found" else st, "" if v not in ("STRAND", "LANYARD", "UPRIGHT") else {"STRAND": "Clips 0 to 99", "LANYARD": "The average picture; the ten averages of the rhythm were scanned", "UPRIGHT": "Nine frames and an average"}[v], t, note]))
