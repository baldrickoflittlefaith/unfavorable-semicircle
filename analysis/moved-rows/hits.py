"Change 5: the further checks of every picture that passed as MOVED.   PY -B analysis/moved-rows/hits.py WORK > .../hits.txt"
import sys, pickle; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
D = pickle.load(open(sys.argv[1] + "/all.pkl", "rb")); P = load(); FULL = dict(SET)
def find(a, k, seed=1):
    z, m = prepare(a) if k[:4] != "dots" else onoff(a); sd, al = SET[k.split()[-1]]; dots = k[:4] == "dots"; S = min(60, a.shape[1] // 4); return Side(z, m, m[0] * 0 + 1, sd, max(al, 1.) if dots else al, min(S, 30) if dots else S, dots).find(seed, 20)
def halves(a, k):
    w = a.shape[1] // 2; u, v = (find(a[:, x], k) for x in (slice(0, w), slice(w, None))); return u - slow(u), v - slow(v)
def cor(u, v): return float(np.corrcoef(u, v)[0, 1]) if u.std() and v.std() else 0.
g = np.random.default_rng(2)
for (n, side), r in D.items():
    if r["real"][best(r["real"])]["cls"] != "MOVED" and (n, side) != ("LOCK", "rows"): continue
    a = P[n] if side == "rows" else P[n].transpose(1, 0, 2); k = best(r["real"]); k = "coarse" if n == "LOCK" else k; print(n, side, k, flush=True)
    u, v = halves(a, k); c = cor(u, v); q = max(cor(u, g.permutation(v)) for _ in range(2000)); d = g.integers(-10, 11, len(a)); s, t = halves(move(a, d), k); d = d - slow(d); print(f"  (a) quick parts, left against right: {c:.3f}, orders at most {q:.3f}; planted 10 pixels: left against right {cor(s, t):.3f}, against the true shifts {cor(s, d):.3f} and {cor(t, d):.3f}")
    ar = np.arange(len(a)); z, m = prepare(a) if k[:4] != "dots" else onoff(a); dots = k[:4] == "dots"; sd, al = SET[k.split()[-1]]; al = max(al, 1.) if dots else al; R, W = m.shape; S = min(60, W // 4); p = parts(W, np.random.default_rng(1)); G = {x: 0 for x in "0fs"}; L = {x: [] for x in "0fs"}; K = []
    for i in range(4):
        A = Side(z, m, (p != i).astype(np.float32), sd, al, min(S, 30) if dots else S, dots); B = Side(z, m, (p == i).astype(np.float32), sd, al, A.S, dots, p * 0 + 1); f = r["real"][k]["d"][i]; b = None
        for sl in np.arange(-4, 4.01, .25):
            base = np.round(sl * (ar - R // 2)).astype(np.int64)
            for sd0 in (0,):
                e = base.copy(); T = fit(A.Z, A.M, A.Zs, A.Ms, A.wt, A.S, A.P, e, 12, .5, 1, 0, A.bg, 1, A.dens); q = gain(A.judge(e), dots).sum()
                if b is None or q > b[0]: b = (q, sl, e)
        K.append(float(b[1]))
        for x, w in (("0", f * 0), ("f", f), ("s", b[2])): j = B.judge(w); G[x] = G[x] + gain(j, dots); L[x].append(j)
    L = {x: like(np.concatenate(y), dots) for x, y in L.items()}; print(f"  (b) likeness unmoved {L['0']:.3f}, found {L['f']:.3f}, straightened by {K} pixels a row {L['s']:.3f}; z found over straightened {zed(G['f'], G['s'], R):.1f}, straightened over unmoved {zed(G['s'], G['0'], R):.1f}")
    y = np.where(m > 0, z, 0).sum(0) if not dots else z[0]; y = y - y.mean(); print("  (c) one row down,", " ".join("%+d: %.2f" % (x, (y[1:, 8 + x:W - 8 + x] * y[:-1, 8:W - 8]).mean() / y.var()) for x in range(-6, 7)), flush=True)
