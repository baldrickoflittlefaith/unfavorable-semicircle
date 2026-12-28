"""speeds.py WORK/all UNSTRETCHED : sounds whose change of speed is known. Every rate within 1% of the expected one is tried; the same number of rates around 40 other centres is the luck."""
import sys, numpy as np; from judge import *; from measure import rows, blocks
A = sys.argv[1]; L = .3
def hits(v, fit, R): u, h, p = fit(v, R); return int((u & h).sum()), int(u.sum())
def scan(name, D, s, R0, span=.01, n=201):
    for t in ("tones", "rows1", "rowsq"):
        r = D[t+"_"+s]
        if t == "tones": v = once(r[:, 1], lambda a: a*5e-4)[0]; fit = tone_fit
        else: r = r[(r[:, 2] >= L) & (r[:, 1] > 0)]; v = once(r[:, 1], lambda a: .3/44100)[0]; fit = row_fit
        if len(v) < 4: print(f"{name} {s} {t}: only {len(v)} different, can't judge"); continue
        d = np.linspace(-span, span, n) if span else np.zeros(1); h = [hits(v, fit, R0*(1+a)) for a in d]; b = max(h); at = R0*(1+d[h.index(b)])
        C = [c for c in np.linspace(.75, 1.25, 41) if abs(c-1) > 2.5*max(span, .003) and abs(c*R0/44100-1) > .02]; o = [max(hits(v, fit, R0*c*(1+a))[0] for a in d) for c in C]
        print(f"{name} {s} {t}: best {b[0]} of {b[1]} at {at:.0f}; other centres middle {np.median(o):.0f}, best {max(o)} {'<- above all' if b[0] > max(o) else ''}")
ids = [l.rstrip("\n").split("\t") for l in open("../depth-elsewhere/list.tsv")]
for i, _, _, _, f in ids:
    n = f.split("/")[-1][:9]
    if "MOTH" in n and f.endswith("webm"): D = np.load(f"{A}/{i}.npz"); [scan(n, D, s, .919*44100) for s in sides(D)]
    if "HARVEST" in n: D = np.load(f"{A}/{i}.npz"); [scan(n, D, s, 5000, 0) for s in sides(D)]
    if "CLEAN" in n:                                                   # left side: 0:42 to 1:24 is the loop slowed 4.0013 x 4.0013 x 4.0013 times; heard at that rate
        B = [(sr, a[0]) for t, sr, a in blocks(f, 1) if 42 <= t < 84]; sr = B[0][0]; x = np.concatenate([a for _, a in B]); R = sr/4.0013**3; r = rows(np.lib.stride_tricks.sliding_window_view(x, sr*4)[::sr*4].copy().astype("f4"), sr, sr*2)
        print(n, "left, 0:42 slowed 64.06 times: rate then %.1f a second; widths in original samples (likeness):"%R, " ".join("%.3f (%.2f)"%(w*sr/64.06, v) for w, v in r))
