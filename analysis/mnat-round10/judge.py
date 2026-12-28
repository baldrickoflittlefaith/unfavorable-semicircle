"""judge.py : reads the records of frames.c and gives each frame its height in the video's own units (marks: CHECKS.txt)."""
import numpy as np
DT = np.dtype([("t", "f8"), ("key", "i4"), ("n", "i4"), ("s", "u2", 186)]); SEG = 50000
KIND = ["within", "one frame", "two frames"]; KIN2 = ["strokes within", "strokes within, soft parts removed", "strokes, one frame", "strokes, two frames", "lines within", "lines, one frame", "lines, two frames"]; PL = ["light", "colour"]; CE = [4, 16, 64]; WI = ["8", "16", "frame"]
long = lambda K: ["%s, %s, ceiling %d, window %s" % (k, p, c, w) for k in K for p in PL for c in CE for w in WI]
NAME = long(KIND)+["whole frame, %s, ceiling %d" % (p, c) for p in PL for c in CE]+long(KIN2)
f1 = lambda n: [(8, 16, 16)[w]*(1 if c == 4 else 2 if c == 16 else 4) for k in range(n) for p in range(2) for c in CE for w in range(3)]
FLOOR = np.array(f1(3)+[16, 32, 64]*2+f1(7), "f4")   # a video without any noise: at least so many levels of difference
def top(q): return np.quantile(q, .999, axis=0) if len(q) >= 1000 else np.maximum(np.quantile(q, .9, axis=0)*1.5, np.sort(q, 0)[-min(3, len(q))])
def cls(r): k = r["key"] > 0; k = k | np.r_[False, k[:-1]]; k[:2] = True; k[-2:] = True; return k
def scale(r):
    """for each stretch: (middle, 1-in-1,000 value) of ordinary frames and of key frames with the frame behind them"""
    k = cls(r); n = max(1, round(len(r)/SEG)); e = np.linspace(0, len(r), n+1).astype(int); out = []; allk = r["s"][k].astype("f4"); K = (np.median(allk, 0), top(allk))
    for a, b in zip(e[:-1], e[1:]):
        q = r["s"][a:b][~k[a:b]].astype("f4"); q = q if len(q) > 5 else r["s"][a:b].astype("f4"); m, h = np.median(q, 0), top(q); out.append(((m, h), (K[0], np.maximum(K[1], h) if len(allk) < 1000 else K[1])))
    return e, out
def height(s, k, sc): s = s.astype("f4"); return np.where(k[:, None], (s-sc[1][0])/np.maximum(sc[1][1]-sc[1][0], FLOOR), (s-sc[0][0])/np.maximum(sc[0][1]-sc[0][0], FLOOR))
def units(r):
    """-> highest z of each frame, and which measure"""
    k = cls(r); e, sc = scale(r); m = np.zeros(len(r), "f4"); w = np.zeros(len(r), "i4")
    for (a, b), c in zip(zip(e[:-1], e[1:]), sc): z = height(r["s"][a:b], k[a:b], c); m[a:b] = z.max(1); w[a:b] = z.argmax(1)
    return m, w
