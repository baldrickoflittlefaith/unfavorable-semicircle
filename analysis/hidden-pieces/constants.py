"""constants.py [OWN | name part ...] : joins at SoundTouch's own piece lengths, by the phase-locked fold of foldp.py (CHECKS.txt). For each side: up to 6 parts of up to 600 s (long sounds: spread evenly), the likeness of the profiles of the four quarters of each part, for the 127 lengths a changed tempo or lowered pitch can give, and for 300 lengths between. Two scales: quarters of the whole part, and quarters of each 120 s. z: against the 300. SX: SoX's 3,087 and ffmpeg's 1,024 are asked too."""
import sys, time, numpy as np, numba as nb; nb.set_num_threads(4); from sounds import *; from foldp import curves
OLD = [int(44100*m/1000)-352 for m in range(50, 126)]; NEW = [int(44100*m/1000)-352 for m in range(40, 91)]; PS = np.array(sorted(set(OLD+NEW+[3087]))); rng = np.random.default_rng(3); q = rng.uniform(PS.min()-20, PS.max()+20, 4000); NUL = q[np.abs(q[:, None]-PS[None]).min(1) > 4][:300]; ALL = np.r_[PS, NUL].astype(float); h = 32; nB = 40
@nb.njit(parallel=True, cache=False)
def folds(v, Ps, ng, n):
    o = np.zeros(len(Ps)); m = len(v)
    for ip in nb.prange(len(Ps)):
        P = Ps[ip]; s = np.zeros((ng, n)); c = np.zeros((ng, n))
        for i in range(m): x = (i+.5)/P; b = int((x-np.floor(x))*n); g = i*ng//m; s[g, b] += v[i]; c[g, b] += 1
        for g in range(ng):
            for b in range(n): s[g, b] /= max(c[g, b], 1)
            a = 0.
            for b in range(n): a += s[g, b]
            a /= n; e = 1e-20
            for b in range(n): s[g, b] -= a; e += s[g, b]**2
            e = np.sqrt(e)
            for b in range(n): s[g, b] /= e
        k = 0; t = 0.
        for g in range(ng):
            for f in range(g):
                for b in range(n): t += s[g, b]*s[f, b]
                k += 1
        o[ip] = t/k
    return o
def side(x, sr):
    C = curves(x, sr, h); k = sr/44100/h; W = np.zeros((len(C), len(ALL))); S = np.zeros((len(C), len(ALL)))
    for i, v in enumerate(C.values()):
        v = v.astype("f8"); W[i] = folds(v, ALL*k, 4, nB); m = max(1, round(len(v)/(120*sr/h))); S[i] = np.mean([folds(q, ALL*k, 4, nB) for q in np.array_split(v, m)], 0) if m > 1 else W[i]
    return W, S
def zed(q): a = q[len(PS):]; return (q-a.mean())/a.std()
def tell(n, s, W, S, extra=""):
    """W, S: parts x curves x lengths"""
    o = []; hit = []
    for nm, A in (("whole", W), ("120 s", S)):
        z = np.array([zed(A[:, i].mean(0)) for i in range(A.shape[1])]); a = zed(np.sort(z, 0)[-3:].mean(0)); i = int(a[:len(PS)].argmax()); rel = np.zeros(len(NUL), bool)
        for u in range(1, 13):
            for w in range(1, 13): rel |= np.abs(NUL*u/w/PS[i]-1) < 40/4e4*max(1, 3000/PS[i])*2          # simple fractions and multiples of the best length are its relatives
        free = a[len(PS):][~rel].max(); o.append("%s: %d (z %.1f, next %.1f; between at most %.1f)" % (nm, PS[i], a[i], np.sort(a[:len(PS)])[-2], free)); hit.append((PS[i], a[i], free))
    f = any(b > 5.5 and b > c for a, b, c in hit); print("%-28s %s %d parts | %s%s%s" % (n[:44], s, len(W), " | ".join(o), "  <== JOINS" if f else "", extra), flush=True); return hit
if __name__ == "__main__":
    if sys.argv[1:2] == ["OWN"]:
        from own_show import truth; O = pathlib.Path(sys.argv[2])
        for l in open(H/"own.tsv"):
            n, c, sr, _, d, t = l.rstrip("\n").split("\t")
            if t == "none" or t.startswith("faster") or t.startswith("pitch down") or t.startswith("slowed"): x = read(O/"own/a"/(n+(".mp4" if c == "aac" else ".webm")), 0, 200, 1, int(sr))[0].astype(float); W, S = side(x, int(sr)); r = truth(t)[0]; tell(n[4:], c, W[None], S[None], "  true %s" % ("%.0f" % (44100/r) if r else "-"))
        sys.exit()
    for n, c, sr, ch, d, f in table():
        if sys.argv[1:] and not any(w in n for w in sys.argv[1:]): continue
        t = time.time(); sr, ch, d = int(sr), min(2, int(ch)), float(d); k = max(1, min(6, int(np.ceil(d/600)))); L = min(600., d/k); T = {}; same = None
        for a in np.linspace(0, d-L, k):
            x = read(P/f, a, L, ch, sr)
            if x.shape[-1] < 8*sr: continue
            if ch == 2 and same is None and x.std() > 1e-3: same = np.corrcoef(x[:, ::7])[0, 1] > .9995
            for s in range(ch):
                if (s and same) or x[s].std() < 2e-4: continue
                y = x[s].astype(float); e = np.flatnonzero(np.abs(y) > 1e-4); y = y[e[0]:e[-1]+1]
                if len(y) >= 8*sr: T.setdefault(s, []).append(side(y, sr))
        for s, v in T.items(): tell(n, s, np.array([a for a, _ in v]), np.array([b for _, b in v]), "  %.0f s" % (time.time()-t))
