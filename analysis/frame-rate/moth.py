"""moth.py DIR: part 5 of CHECKS.txt. Where in its chart square does each frame of MOTH lie? -> results/moth.txt
The place in the chart and the pass speed come from analysis/ramps/model.py. Units: one column and one row of the 99 x 99 chart; 0 is the middle of the cell.
Run: nice python -B analysis/frame-rate/moth.py DIR"""
import glob, os, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from rules import *
G = [(9, 55, 99), (1, 99, 0), (3, 0, 99), (9, 55, 0), (3, 0, 99)]; SEG = []
for f, d in ((1, 1), (3, -1), (9, 1), (3, -1)): SEG += [(3 * f * h, a, b) if d > 0 else (3 * f * h, b, a) for h, a, b in G[::d]]
S = np.array(SEG); END = np.cumsum(S[:, 0] * abs(S[:, 2] - S[:, 1]) * 99) * 2; START = np.r_[0, END[:-1]]; out = open("analysis/frame-rate/results/moth.txt", "w")
def say(*a): print(*a, flush=True); print(*a, file=out, flush=True)

def place(g):
    """row, column, place within the cell, frames a cell, direction, for frame g of the whole series"""
    g = g % END[-1]; s = np.searchsorted(END, g, "right"); hold = S[s, 0] * 2; q = (g - START[s]) // hold; fw = S[s, 2] > S[s, 1]
    c = np.where(fw, S[s, 1] * 99 + q, S[s, 1] * 99 - 1 - q); return c // 99, c % 99, (g - START[s]) % hold, hold, fw

acc = {}; say("place of the repeat (frame number in the file, mod 6) and in the whole series (mod 6)")
for k in range(56):
    p = f"{sys.argv[1]}/series_moth-{k}.vp8.npy"; p = p if os.path.exists(p) else p.replace("vp8", "h264")
    full = os.path.exists(p); q = f"viewer/composites/series/moth-{k}.rgb"
    if not os.path.exists(q): say("MOTH", k, "not held"); continue
    m = np.load(p) if full else np.c_[np.fromfile(q, np.uint8).reshape(-1, 3).astype(np.float32), np.zeros((os.path.getsize(q) // 3, 4))]; first = k * 1000000 - (1668 if k > 47 else 0); win, how = phase(m); c = np.bincount(win, minlength=6); w = int(c.argmax())
    say(f"MOTH {k}: {len(m)} frames, place {w} in {c[w]} of {len(win)} blocks; in the series {(w + first) % 6}{'' if full else ' (from the mean colours)'}")
    if not full: continue
    row, col, j, hold, fw = place(first + np.arange(len(m))); ok = m[:, 0] > 25; X = np.c_[np.ones(len(m)), col, row]; B = np.linalg.lstsq(X[ok][::7], m[ok, :3][::7], rcond=None)[0]
    off = np.linalg.lstsq(B[1:].T, (m[:, :3] - X @ B).T, rcond=None)[0].T          # in columns and rows
    for h in np.unique(hold):
        for d in (True, False):
            z = ok & (hold == h) & (fw == d) & (np.abs(off).max(1) < 3)
            if z.sum() < h * 200: continue
            a = acc.setdefault((int(h), d), np.zeros((int(h), 4))); n = np.bincount(j[z], minlength=h); a[:, 0] += n
            for i in (0, 1): a[:, 1 + i] += np.bincount(j[z], off[z, i], h)
for (h, d), a in sorted(acc.items()):
    v = a[:, 1:3] / a[:, :1]; v -= v.mean(0); say(f"\n{h} frames a cell, read {'forwards' if d else 'backwards'}, {int(a[:, 0].sum() / h)} cells: mean column and row of each place, less the cell's mean")
    for i in range(0, min(h, 54), 6): say("  ", " | ".join("%+.2f %+.2f" % tuple(x) for x in v[i:i + 6]))
    g = v[:h // 6 * 6].reshape(-1, 6, 2); say("   by six, averaged:", " | ".join("%+.2f %+.2f" % tuple(x) for x in g.mean(0)))
