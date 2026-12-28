"""validate.py RESULTS : the revised marks of CHECKS.txt (set on seed 7) judged on the new controls of seed 8"""
import sys, json, collections
D = sys.argv[1]; rd = lambda f: [json.loads(l) for l in open(D+"/"+f)]; cl = lambda n: 0 if n <= 20 else 1 if n <= 45 else 2
A = ((.87, .60, .50), (.96, .50, .50), (.96, .54, .50)); LH = (30., 59.2, 59.5); LL = (56., 78.3, 231.6)
hit = lambda h: h["C"] >= A[h["mode"]][cl(h["n"])] and h["L"] > LH[cl(h["n"])] and h["O"] > 0
lead = lambda h: h["L"] > LL[cl(h["n"])] and h["O"] > 0
def agree(h, r):
    if abs(h["R"]/r["R"]-1) > .02: return 0
    k0 = round((h["t"]-r["t"])*r["R"]+(.5 if r["way"] == "soxr" else 0)); return sum(1 for i, c in enumerate(h["text"]) if 0 <= i+k0 < len(r["text"]) and r["text"][i+k0] == c)/max(len(h["text"]), 1)
if __name__ == "__main__":
    N = rd("negative8.jsonl"); c = collections.Counter(r["kind"] for r in N); print("negatives", dict(c)); fh = [(r["kind"], r.get("R"), h) for r in N for h in r["hits"] if hit(h)]; fl = [(r["kind"], r.get("R"), h) for r in N for h in r["hits"] if lead(h)]
    print("false hits", len(fh)); [print("  ", *x) for x in fh[:20]]; print("false leads", len(fl), collections.Counter(x[0] for x in fl)); [print("  ", *x) for x in fl[:8]]
    T = collections.defaultdict(list); wrong = away = 0
    for r in rd("positive8.jsonl"):
        g = [(h, agree(h, r)) for h in r["hits"]]; wrong += sum(hit(h) and a < .5 for h, a in g); away += sum(hit(h) and not r["t"]-10/r["R"]-.02 < h["t"] < r["t"]+(len(r["text"])+10)/r["R"]+.02 for h, a in g); T[r["codec"], r["other"], r["way"], r["n"], r["R"]].append((any(hit(h) and a >= .8 for h, a in g), any(lead(h) and a >= .8 for h, a in g), any(a >= .8 for _, a in g)))
    RS = (50, 100, 300, 1000, 3000, 8000, 12000); print("wrong readings that count as hits, in the known texts:", wrong, "of them away from the text:", away); print("codec, other side, way, length; for each rate H = hit, l = lead only, r = read right without a mark, . = not read; rates", RS)
    for k in sorted({k[:4] for k in T}): print("%-7s %-6s %-5s %4d  " % k, " ".join("H" if v[0] else "l" if v[1] else "r" if v[2] else "." for R in RS for v in T[k+(R,)]))
