"""One table of the results, and the rows for analysis/coverage/coverage.tsv.   python3 -B analysis/verdana-search/table.py     -> table.tsv, coverage_rows.tsv"""
import csv
H = "analysis/verdana-search/"; Lim = {r["picture"]: r for r in csv.DictReader(open(H + "limits.tsv"), delimiter="\t")}; rows = {}
small = lambda r, c: next((s for s in (4, 6, 8, 12) if r[f"{s} px, {c}"] != "-" and float(r[f"{s} px, {c}"]) >= .8), None); known = {"HARVEST", "HARVEST top right", "GOLDEN, video", "GOLDEN, 2022 copy", "GOLDEN top right, first"}
with open(H + "table.tsv", "w") as f:
    f.write("picture\tgroup\tbest sum\tlimit there\tshare of the limit\tplace\tsmallest found, full strength\thalf\tquarter\tverdict\n")
    for l in open(H + "scan.txt"):
        q = l.rstrip("\n").split("\t"); n = q[0]
        if len(q) < 8: rows[n] = (0, None); f.write(f"{n}\t{q[1]}\t-\t-\t-\ttoo small\t-\t-\t-\tnot searched\n"); continue
        s = [small(Lim[n], c) for c in ("1", "0.5", "0.25")]; v = "the known line" if n in known else "above the limit, not read" if q[6] == "CANDIDATE" else "nothing"; rows[n] = (float(q[5]), s[0]); f.write("\t".join([n, q[1], q[3], q[4], q[5], q[7], *[str(x or "none") for x in s], v]) + "\n")
A = "test-log-pictures#does-any-other-picture-hold-tiny-writing-drawn-like-goldens-and-harvests"
V = {"LOCK": ["LOCK"], "RELOCK": ["RELOCK"], "BRILL": ["BRILL"], "BRILL 49999 (long)": ["BRILL 49999"], "BRINE": ["BRINE"], "NIL": ["NIL"], "BROTHER": ["BROTHER"], "CLEAN": ["CLEAN"], "FOND": ["FOND lines", "FOND bands"], "DEPTH": ["DEPTH"], "BROAD": ["BROAD"], "RAPID": ["RAPID"], "LOYAL": ["LOYAL"], "BRING": ["BRING"], "PORT": ["PORT"], "RUN": ["RUN"], "NODE": ["NODE"], "CFO": ["CFO"], "GEN": ["GEN"], "COEF": ["COEF"], "FORM": ["FORM"], "FMI": ["FMI"], "REVI": ["REVI"], "CAB": ["CAB"], "LEE": ["LEE"], "EL": ["EL"], "RIA": ["RIA"], "MUL": ["MUL"], "⊕BROTHER": ["SN BROTHER", "SN brother-all-50-columns"], "⊕RATE": ["SN RATE", "SN rate-all-50-columns"], "⊕BELT": ["SN BELT", "SN belt-all-50-columns"], "GOLDEN": [k for k in rows if k.startswith("GOLDEN ")], "HARVEST": [k for k in rows if k.startswith("HARVEST ")], "JALVINSACH": ["JALVINSACH, rows moved back"], "SECOND": ["SECOND"], "STRAND": ["STRAND 0 to 99", "shared, STRAND"], "DELOCK": [k for k in rows if k.startswith("DELOCK")], "LANYARD": ["LANYARD, average"], "UPRIGHT": ["UPRIGHT, frames 166 to 235"], "DUAL": ["DUAL, flat"], "BREADTH": ["BREADTH, flat"], "CULLET": ["CULLET, 960 wide"], "DIAGONAL": ["DIAGONAL, 210 wide"], "STEM": ["STEM, 1000 wide"], "FEND": ["FEND, 297 wide"], "MOTH": ["MOTH 0, 297 wide"], "LOCUS": ["LOCUS 0, 887 wide"], "ROOT": ["ROOT, 887 wide"], "SLIM": ["SLIM, 294 wide"], "POINT": ["POINT, 506 wide"]}
guess = {"DIAGONAL", "STEM", "LOCUS", "ROOT", "SLIM", "POINT"}; old = {}
for r in csv.DictReader(open("analysis/coverage/coverage.tsv", encoding="utf-8"), delimiter="\t"):
    if r["technique"] == "small-marks" and (r["video"] not in old or "drawn-letters" in r["tests"]): old[r["video"]] = r
with open(H + "coverage_rows.tsv", "w", encoding="utf-8") as f:
    f.write("video\ttechnique\tstate\tpart\ttests\tnote\n")
    for v, ks in V.items():
        s = [rows[k][1] for k in ks]; num = [x for x in s if x]; o = old.get(v)
        if v in ("HARVEST", "GOLDEN"): note = "Only the known line was found again" + (f"; own test lines found from {min(num)} to {max(num)} pixels, by panel" if num else "")
        elif not num: note = "Tiny Verdana: undecided, own test lines were not found reliably"
        else: note = f"No line of tiny outlined Verdana; own test lines found from {max(num)} pixels" + (", not in every part" if None in s else "") + (". The row length is assumed" if v in guess else "")
        st = o["state"] if o and o["state"] == "found" else "found" if v in ("HARVEST", "GOLDEN") else o["state"] if o else "nothing found" if num and v not in guess else "undecided"
        f.write("\t".join([v, "small-marks", st, o["part"] if o else "", "; ".join(filter(None, [o["tests"] if o else "", A])), (o["note"].rstrip(".") + ". " if o and o["note"] else "") + note]) + "\n")
