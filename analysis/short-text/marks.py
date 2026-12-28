"""marks.py RESULTS : marks by the rule of CHECKS.txt from random.jsonl and negative.jsonl, and what positive.jsonl shows with them. Writes marks.json"""
import sys, json, collections, os, numpy as np
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: [json.loads(l) for l in open(D+"/"+f)]
cl = lambda n: "12-20" if n <= 20 else "21-45" if n <= 45 else "46+"; CL = ("12-20", "21-45", "46+")
A = collections.defaultdict(list); neg = collections.defaultdict(list)
for r in rd("random.jsonl"): A[cl(r["n"]), r["mode"]].append(r["C"])
for r in rd("negative.jsonl"):
    for h in r["hits"]: neg[cl(h["n"]), "hi" if r["sig"] < .9 else "lo"].append((h["L"], h["C"], r["kind"], h["mode"], h["text"], h["R"]))
MA = {"%s/%d" % k: max(.5, float(np.quantile(v, .999))) for k, v in A.items()}; ML = {c: max([x[0] for x in neg[c, "hi"]] or [0]) for c in CL}
print("mark A", {k: round(v, 2) for k, v in sorted(MA.items())}); print("mark L", ML)
for c in CL: print(c, "strongest negatives:", sorted(neg[c, "hi"], reverse=True)[:4]); print("   with A passed:", sorted([x for x in neg[c, "hi"] if x[1] >= MA["%s/%d" % (c, x[3])]], reverse=True)[:3])
json.dump(dict(A=MA, L=ML), open(H+"/marks.json", "w"), indent=1)
def agree(h, r):
    if abs(h["R"]/r["R"]-1) > .02: return 0
    k0 = round((h["t"]-r["t"])*r["R"]); s = h["text"]; n = sum(1 for i, c in enumerate(s) if 0 <= i+k0 < len(r["text"]) and r["text"][i+k0] == c); return n/max(len(s), 1)
T = collections.defaultdict(list)
for r in rd("positive.jsonl"):
    good = [(h, agree(h, r)) for h in r["hits"]]; l = [h for h, a in good if a >= .8 and h["L"] > ML[cl(h["n"])] and h["O"] > 0]; a = [h for h in l if h["C"] >= MA["%s/%d" % (cl(h["n"]), h["mode"])]]; T[r["codec"], r["way"], r["n"], r["R"]].append((bool(a), bool(l), any(x >= .8 for _, x in good)))
RS = (50, 100, 300, 1000, 3000, 8000, 12000); print("each cell: passed both marks / passed letters / read right at all / trials; rates", RS)
for k in sorted({k[:3] for k in T}): print("%-7s %-5s %4d" % k, "  ".join("%d/%d/%d/%d" % (*(sum(x[i] for x in T[k+(R,)]) for i in range(3)), len(T[k+(R,)])) for R in RS))
