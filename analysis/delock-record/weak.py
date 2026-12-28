"""The stretches in which DELOCK is not like the record: is something else there? python weak.py SOUNDS DELOCK REDLOC DELOCKLINE(s,c,p) REDLOCLINE(s,c,p) > weak.txt
Every figure: likeness of 5 s of notes, best within 0.12 s of the place. Dated in CHECKS.txt; for description, no marks."""
import sys, numpy as np, lib
SND = sys.argv[1]; hop = .01; n = 500; a, b = [tuple(float(v) for v in q.split(",")) for q in sys.argv[4:6]]
G = {"h1": lib.notes(*lib.spec(lib.load(f"{SND}/h1.wav"), hop, 1.), hop, 0.)}
for k, f, (s, c, p) in (("D", sys.argv[2], a), ("R", sys.argv[3], b)): G[k] = lib.notes(*lib.spec(lib.load(f), hop, s), hop, p)
off = {"h1": 0., "D": a[1], "R": b[1]}                         # the record's second at which each sound begins
def lk(A, B): A = A - A.mean(1, keepdims=True); B = B - B.mean(1, keepdims=True); return float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum()))
def at(k, l, t, lag=0., bands=slice(None), r=12):              # sound k at the record's second t against sound l at t + lag
    i = int(round((t - off[k]) / hop)); j = int(round((t + lag - off[l]) / hop)); X, Y = G[k], G[l]
    if i < 0 or i + n > len(X): return np.nan
    v = [lk(X[i:i + n, bands], Y[j + d:j + d + n, bands]) for d in range(-r, r + 1) if 0 <= j + d <= len(Y) - n]; return max(v) if v else np.nan
o1, o2, o3 = slice(0, 24), slice(24, 48), slice(48, 72)
print("record second | DELOCK-record | in 330-660, 660-1320, 1320-2640 Hz of the record | DELOCK-record 21.6 s later, earlier | REDLOC-record | DELOCK-REDLOC | record with itself 21.6 s later, earlier | highest DELOCK-record at 40 other places")
for t in np.arange(5, 176, 5.):
    far = max(at("D", "h1", t, w, r=0) for w in list(np.arange(-15, -1, .7)) + list(np.arange(1.2, 15, .7)))
    print(f"{t:6.0f} | {at('D','h1',t):+.2f} | {at('D','h1',t,0,o1):+.2f} {at('D','h1',t,0,o2):+.2f} {at('D','h1',t,0,o3):+.2f} | {at('D','h1',t,21.57):+.2f} {at('D','h1',t,-21.57):+.2f} | {at('R','h1',t):+.2f} | {at('D','R',t):+.2f} | {at('h1','h1',t,21.57):+.2f} {at('h1','h1',t,-21.57):+.2f} | {far:+.2f}", flush=True)
