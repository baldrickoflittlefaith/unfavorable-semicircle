"""unreal_scan.py RESULT.jsonl [NAME_PART ...]: the rule offset(next) = offset + size of an Unreal export table, over every listed run of every soundtrack. See CHECKS.txt."""
import sys, json, numpy as np, judge
from confirm import load, level, rows, SR
rng = np.random.default_rng(4)
def score(M):
    n = M.shape[1]; M = M-np.median(M); s = M.std(0); w = [k for k in range(n) if s[k] > .12*s.max()]
    if len(M) < 16 or not 2 <= len(w) <= 20: return None
    W = np.linspace(.5, 3, 60)*(np.percentile(M, 99.9)-np.percentile(M, .1)); A = M[:-1][:, w]; D = np.diff(M[:, w], axis=0); ex = lambda v: np.exp(2j*np.pi*v[..., None]/W); d, a = ex(D), ex(-A); e0 = np.abs(d.mean(0)); e = np.abs(np.einsum("ria,rja->ija", a, d)/len(D)); g = e-e0[None]; k = g.argmax(2); G = np.take_along_axis(g, k[..., None], 2)[..., 0]; Ev = np.take_along_axis(e, k[..., None], 2)[..., 0]; np.fill_diagonal(G, 0); ok = np.array([[(r-p) % n == 2 for r in w] for p in w])
    if not ok.any(): return None
    i, j = np.unravel_index(np.where(ok, G, -1).argmax(), G.shape); sh = max((np.abs((a[rng.permutation(len(a)), i]*d[:, j]).mean(0))-e0[j]).max() for _ in range(20)); oth = np.where(ok, 0, G).max(); return dict(gain=float(G[i, j]), even=float(Ev[i, j]), shuffle=float(sh), other=float(oth), p=w[i], q=w[j], rows=len(M))
good = lambda r: r and r["even"] >= .6 and r["gain"] >= .3 and r["gain"] >= 2*r["shuffle"] and r["gain"] >= 2*r["other"]
if __name__ == "__main__":
    tot = {"rows of 34": 0, "upwards": 0, "33": 0, "35": 0}; runs = 0
    for l in open(sys.argv[1]):
        d = json.loads(l)
        if sys.argv[2:] and not any(p in d["f"] for p in sys.argv[2:]): continue
        R = judge.runs(d["R"]); K = {}
        for g in R:
            if g["T"] > 400: continue
            K.setdefault((round(np.log(g["T"])/.002), int(g["a"]), g["ch"]), g)
        hits = []
        for g in K.values():
            runs += 1; T0 = g["T"]/1000; a, b = g["a"], min(g["b"], g["a"]+300*T0); ch = {"both": "L", "L-R": "D"}.get(g["ch"], g["ch"]); x = load(d["f"], ch, a, b)
            if len(x) < 2000: continue
            for T in (T0, T0/2, T0*2):
                if T*SR < 24: continue
                y = level(x, 20, min(20000, 20/T*34/34*2)) if T > .01 else level(x, 20, 20000)
                for n in (34, 33, 35):
                    ph = max(np.arange(20)/20*T/n, key=lambda p: (rows(y, T, n, p)**2).mean()); M = rows(y, T, n, ph); r = score(M); u = score(M[::-1])
                    if n == 34: tot["upwards"] += bool(good(u))
                    if good(r): tot["rows of 34" if n == 34 else str(n)] += 1; (hits.append((round(r["gain"], 2), round(r["even"], 2), round(r["shuffle"], 2), round(r["other"], 2), r["rows"], g["ch"], round(a, 2), round(b, 2), round(T*1000, 4), r["p"], r["q"])) if n == 34 else None)
        if hits: hits.sort(reverse=True); print(d["f"].split("/")[-1][:34], len(hits), "hits; gain, evenness, shuffle, other pair, rows, side, from, to, row ms, size at, offset at:"); [print("   ", h) for h in hits[:12]]
        sys.stdout.flush()
    print("runs tried", runs, "| passes:", tot)
