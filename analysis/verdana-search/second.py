"""Second check (change 7): the places that passed, against 300 other places of the same picture as it stands.   PY -B analysis/verdana-search/second.py > analysis/verdana-search/second.txt"""
import sys, csv; sys.path.insert(0, "analysis/verdana-search")
from scan import *
for r in csv.DictReader(open(HERE + "candidates.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE):
    if not (float(r["sum when read"]) > float(r["highest of the shuffled"]) and int(r["letters in words"]) > int(r["most of the shuffled"])): continue
    a = np.load(f"{WORK}/pics/{r['picture']}.npy"); b = [int(r[k]) for k in ("row0", "column0", "row1", "column1")]; R = search(a, sizes=(int(r["size"]),), styles=(r["style"],), only=(r["view"],), keep=40, top=600); dark = r["polarity"] == "dark"; o = []
    for q in R:
        u = q["box"]
        if q["dark"] != dark or (u[0] < b[2] + 12 and u[2] > b[0] - 12 and u[1] < b[3] + 24 and u[3] > b[1] - 24): continue
        o.append(reading(a, q))
        if len(o) == 300: break
    S = max(x["S"] for x in o); L = [letters(x["text"]) for x in o]; k = int(np.argmax(L)); s, n = float(r["sum when read"]), int(r["letters in words"]); print(f"{r['picture']}, rows {b[0]}-{b[2]} columns {b[1]}-{b[3]}: sum {s:.0f}, other places at most {S:.0f} | letters in words {n}, other places at most {L[k]} ({sum(x >= n for x in L)} of {len(o)} as many; {o[k]['text']!r}) | {'PASSED' if s > S and n > L[k] else 'fails'}", flush=True)
