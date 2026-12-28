"""levels.py SCANDIR OUT.tsv [k/n]: search A. Finds stretches where the wave stands still at several heights, and asks whether the heights are whole
characters counted from silence (0) in one unit. Marks in CHECKS.txt."""
import sys, pathlib, json, numpy as np, numba as nb
from scipy.signal import lfilter
D = pathlib.Path(sys.argv[1]); rng = np.random.default_rng(3)
@nb.njit(cache=True)
def runs(m, tol):
    out = []; i = 0; n = len(m)
    while i < n:
        lo = hi = m[i]; j = i+1
        while j < n and max(hi, m[j])-min(lo, m[j]) <= tol: lo = min(lo, m[j]); hi = max(hi, m[j]); j += 1
        if j-i >= 4:
            s = 0.
            for k in range(i, j): s += m[k]
            out.append((i, j, s/(j-i)))
        i = j if j-i >= 4 else i+1
    return out
U = np.exp(np.arange(np.log(.2/128), np.log(1.05/128), 4e-4)); 
@nb.njit(cache=True)
def best(v, U, lo, hi):
    b = 9.; bu = 0.
    for u in U:
        s = 0.; ok = True
        for a in v:
            c = 128+a/u if a < 0 else a/u; r = np.floor(c+.5)
            if r < lo or r > hi: ok = False; break
            s += (c-r)**2
        if ok and s < b: b = s; bu = u
    return ((b/len(v))**.5 if bu > 0 else 9.), bu
def pval(v, got, UU, N):
    lo, hi = v.min(), v.max(); k = 0
    for i in range(N):
        w = rng.uniform(lo, hi, len(v)); w[0] = lo; w[-1] = hi   # the ends stay, so that the range of units is as wide
        k += best(w, UU, 9, 126)[0] <= got
        if k >= 20: return k/(i+1)
    return (k+1)/(N+1)
rows = []; ng = 0
K, N = map(int, sys.argv[3].split("/")) if len(sys.argv) > 3 else (0, 1)
for f in sorted(D.glob("*.json"))[K::N]:
    d = json.load(open(f)); print(d["name"], ng, flush=True)
    if "DUAL" in d["name"] and "test" not in str(D): continue   # known, read in the first run; its thousands of good groups cost hours
    for q in range(1 if d["same"] else d["ch"]):
        x0 = np.load(D/"ms"/("%s_%d.npy" % (d["id"], q))).astype(float)
        if len(x0) < 500 or np.abs(x0).max() < .02: continue
        for fc in (0, 3, 20):   # a high-pass filter of 3 Hz (Opus has one) or 20 Hz is undone first; the undoing forgets after 120 s
          w = 2*np.pi*fc/1000; x = x0*(1-w/2)+lfilter([w], [1, -(1-1/120000)], x0) if fc else x0
          if fc and np.abs(x).max() > 40: x = np.clip(x, -40, 40)
          for b in (2, 5, 25, 125, 625):
              m = x[:len(x)//b*b].reshape(-1, b).mean(1).astype(float)
              if len(m) < 20: continue
              for tol in ((.005, .012) if b == 2 else (.0015, .005)):
                  H = [h for h in runs(m, tol) if abs(h[2]) > .02]
                  H = [h for i, h in enumerate(H) if not (i and h[0]-H[i-1][1] <= 1 and abs(h[2]-H[i-1][2]) < 2*tol) and not (i+1 < len(H) and H[i+1][0]-h[1] <= 1 and abs(h[2]-H[i+1][2]) < 2*tol)]
                  g = []
                  for h in H+[None]:
                      if g and (h is None or h[0]-g[-1][1] > 6*np.median([a[1]-a[0] for a in g]) or len(g) >= 400):
                          v = np.sort([a[2] for a in g]); c = np.split(v, np.flatnonzero(np.diff(v) > tol)+1); lev = np.array([np.mean(z) for z in c])
                          if len(g) >= 5 and len(lev) >= 4 and (lev < 0).all() | (lev > 0).all():
                              for drop in (0, 1):
                                  G = g
                                  if drop:
                                      k = int(np.argmax([len(z) for z in c])); lev2 = np.delete(lev, k)
                                      if len(lev2) < 4: continue
                                      G = [a for a in g if abs(a[2]-lev[k]) > tol]
                                  else: lev2 = lev
                                  ng += 1; lv = lev2[np.linspace(0, len(lev2)-1, min(len(lev2), 40)).astype(int)]; e, u = best(lv, U, 9, 126); U1 = U[np.abs(U*128-1) < .012]; e1, _ = best(lv, U1, 9, 126)
                                  p = pval(lv, e, U, 200) if e < .12 else 1; p = pval(lv, e, U, 10000) if p < .02 else p
                                  p1 = pval(lv, e1, U1, 10000) if e1 < .3 else 1
                                  ch = lambda a, u: int(np.floor((128 if a[2] < 0 else 0)+a[2]/u+.5)); t = "".join(chr(max(1, min(255, ch(a, u)))) if e < 1 else "?" for a in G[:80]); t1 = "".join(chr(max(32, min(126, ch(a, 1/128)))) for a in G[:80])
                                  few = len(G) >= 15 and len(lev2) <= 40 and len(G) >= 3*len(lev2)
                                  rows.append((min(p, p1), d["name"], q, fc, b, tol, round(g[0][0]*b/1000, 2), round(g[-1][1]*b/1000, 2), len(G), len(lev2), round(float(np.median([a[1]-a[0] for a in G]))*b/1000, 3), round(e, 3), round(u*128, 4), p, round(e1, 3), p1, drop, "few" if few else "", (128+128*lev2[:12]).round(1).tolist(), repr(t), repr(t1)))
                          g = []
                      if h: g.append(h)
rows.sort(key=lambda r: r[0]); open(sys.argv[2], "w").write("p\tname\tch\tundone_hz\tblock_ms\ttol\tfrom\tto\tholds\tlevels\thold_s\tmiss\tgain\tp_free\tmiss_gain1\tp_gain1\tdropped\tfew\tlevels\ttext\ttext_gain1\n"+"\n".join("\t".join(map(str, r)) for r in rows)); print("groups", ng)
