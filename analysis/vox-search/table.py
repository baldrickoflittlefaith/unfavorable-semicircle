"""table.py SCAN.tsv [controls] : what tests A, B, C list (marks in CHECKS.txt)."""
import sys, json, numpy as np
def A(a):
    """best clock: (windows, clock r, height, phase agreement, shape, blocks, luck windows)"""
    G = {}
    for b, f, ok, n, t in a["A"]:
        key = next((k for k in G if abs(k/f-1) < 1e-4+.01/f), f); g = G.setdefault(key, {})
        for s, (m, h, r, l) in t.items(): q = g.setdefault(s, [0, [], [], set(), 0]); q[0] += m; q[4] += l; m and (q[1].extend([h]*min(m, 1000)), q[2].append((r, m)), q[3].add(b))
    o = [(q[0], round(4*f, 3), round(float(np.median(q[1])), 3), round(sum(r*m for r, m in q[2])/q[0], 2), s, len(q[3]), q[4]) for f, g in G.items() for s, q in g.items() if q[0]]; lk = max([q[4] for g in G.values() for q in g.values()] or [0]); return sorted(o, reverse=True)[:3], lk
def B(a): return [(1 << e, u, d, c, s) for e, u, d, c, s in a["B"] if u+d >= 20 and max(u, d) >= .9*(u+d) and c >= .7]
def C(a):
    R = {}
    for b, r, how, s, big, v, e in a["C"]:
        if v > .071: R.setdefault(next((k for k in R if abs(k/r-1) < 2e-3), r), {}).setdefault(b, (how, s, v))
    return [(round(r, 1), len(q), a["cb"], sorted({x[0] for x in q.values()}), round(float(np.median([x[1] for x in q.values()]))), round(float(np.median([x[2] for x in q.values()])), 2)) for r, q in R.items() if len(q) >= .5*a["cb"]]
if __name__ == "__main__":
    n = 0
    for l in open(sys.argv[1]):
        d = json.loads(l)
        for c, a in d["ch"].items():
            n += 1; x, lk = A(a); y = B(a); z = C(a); x = [q for q in x if q[0] >= 30]
            if x or y or z or lk >= 30 or "all" in sys.argv: print(d["f"].split("/")[-1][:40], "%.0f s" % d["dur"], c, "| A", x[:2], "luck", lk, "| B", y[:2], "| C", z[:3])
    print(n, "channels")
