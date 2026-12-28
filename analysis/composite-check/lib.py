"""Shared by the scripts here. Run everything from the project folder. Rules: CHECKS.txt, parts B and C."""
import glob, itertools, json, re
import numpy as np
from PIL import Image
from scipy.fft import rfft, irfft, next_fast_len
Image.MAX_IMAGE_PIXELS = None
D = "sources/community-wiki/docs/"; C = "viewer/composites/"
PERMS = list(itertools.permutations(range(3))); NAME = lambda p: "".join("RGB"[i] for i in p)
# what each order means, if p[a] is the video's channel found in the picture's channel a
MEANS = {"RGB": "right", "BGR": "red and blue exchanged", "GRB": "red and green exchanged", "RBG": "green and blue exchanged", "GBR": "channels moved round (G,B,R)", "BRG": "channels moved round (B,R,G)"}
TURNS = ["as it is", "mirrored left-right", "upside down (mirrored)", "turned 180", "turned on its side (rows are columns)", "turned 90 one way", "turned 90 the other way", "on its side, turned 180"]
def turn(a, k):
    return [a, a[:, ::-1], a[::-1], a[::-1, ::-1], a.swapaxes(0, 1), a.swapaxes(0, 1)[:, ::-1], a.swapaxes(0, 1)[::-1], a.swapaxes(0, 1)[::-1, ::-1]][k]
def key(p): return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
def rgb(*pats): return np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for q in pats for f in sorted(glob.glob(C + q), key=key) if "2b" not in f]).astype(np.float32)
def pic(path):
    """Colours, and which pixels are not see-through."""
    a = np.asarray(Image.open(path).convert("RGBA")); return a[..., :3].astype(np.float32), a[..., 3] > 0
def shrink(a, ok):
    """Undo a whole-number enlargement."""
    for k in range(40, 1, -1):
        h, w = a.shape[0] // k, a.shape[1] // k
        if h * k == a.shape[0] and w * k == a.shape[1] and h > 1 and w > 1:
            b = a.reshape(h, k, w, k, 3)
            if np.abs(b - b[:, :1, :, :1]).max() == 0: return b[:, 0, :, 0], ok[::k, ::k], k
    return a, ok, 1
def bright(a): return a.mean(-1)
class Finder:
    """Lays a run of pixels on every place of a list of colours."""
    def __init__(s, y):
        s.y = np.asarray(y, np.float32); s.n = len(s.y); s.m = next_fast_len(s.n + 2048, True); z = s.y - s.y.mean(); s.f = rfft(z, s.m); s.z = z
        s.c1 = np.r_[0, np.cumsum(z, dtype=np.float64)]; s.c2 = np.r_[0, np.cumsum(z.astype(np.float64) ** 2)]
    def scores(s, x):
        k = len(x); x = np.asarray(x, np.float64) - np.mean(x); e = (x ** 2).sum()
        if e < 4 * k * .25: return None
        q = irfft(s.f * np.conj(rfft(x.astype(np.float32), s.m)), s.m)[:s.n - k + 1]; v = s.c2[k:] - s.c2[:-k] - (s.c1[k:] - s.c1[:-k]) ** 2 / k
        return np.where(v > k * .25, q / np.sqrt(np.maximum(v, 1e-6) * e), 0)
    def near(s, x, at, r):
        k = len(x); lo, hi = max(0, at - r), min(s.n - k, at + r)
        if hi < lo: return None
        w = np.lib.stride_tricks.sliding_window_view(s.z[lo:hi + k], k); x = np.asarray(x, np.float64) - np.mean(x); e = (x ** 2).sum()
        if e < k: return None
        v = w.var(1) * k; q = np.where(v > k * .25, w @ x / np.sqrt(np.maximum(v, 1e-6) * e), 0); i = int(np.argmax(np.abs(q))); return lo + i, float(q[i])
def direction(P, ok, F, rows=24, longest=400):
    """B2: for each of the 8 turns, the middle of the best scores of the rows, times the share of steps that go down the video (F1), with its sign, and the places."""
    d = runs(P, ok, F, rows, longest)
    if max(x[0] for x in d) < .9 and longest > 48:   # F2 and F6
        e = [local(turn(P, k), turn(ok, k), F, x[2]) for k, x in enumerate(runs(P, ok, F, 2 * rows, 48))]; d = e if max(x[0] for x in e) > max(x[0] for x in d) else d
    return d
def local(P, ok, F, got):
    """F6: the straight line down the picture on which most of the places lie (within 40), then runs of 24 pixels within 40 places of it."""
    y = bright(P); w = y.shape[1]; best = (0, 0, 0)
    for r1, p1, _ in got:
        for r2, p2, _ in got:
            if r2 > r1 and .3 * w <= (g := (p2 - p1) / (r2 - r1)) <= 3 * w:
                n = sum(abs(p1 + g * (r - r1) - p) <= 40 for r, p, _ in got)
                if n > best[0]: best = (n, g, p1 - g * r1)
    if best[0] < 3: return (0, 0, [])
    out = []
    for r, p, _ in got:
        a = max((a for a in range(0, w - 23, max(1, (w - 24) // 8)) if ok[r, a:a + 24].all()), key=lambda a: y[r, a:a + 24].std(), default=None)
        t = F.near(y[r, a:a + 24], int(best[2] + best[1] * r) + a, 40) if a is not None else None
        if t: out.append((r, t[0] - a, round(t[1], 3)))
    if len(out) < 5: return (0, 0, [])
    m = float(np.median([abs(q[2]) for q in out])); return (m, int(np.sign(np.median([q[2] for q in out]) + 1e-9)), out)
def runs(P, ok, F, rows, longest):
    out = []
    for k in range(8):
        y, o = bright(turn(P, k)), turn(ok, k); w = min(longest, y.shape[1]); a = (y.shape[1] - w) // 2
        good = [r for r in range(len(y)) if o[r, a:a + w].all() and y[r, a:a + w].std() > 2]
        if not good or w < 8: out.append((0, 0, [])); continue
        g = [good[i] for i in np.unique(np.linspace(0, len(good) - 1, rows).astype(int))]; got = []
        for r in g:
            q = F.scores(y[r, a:a + w])
            if q is None: continue
            i = int(np.argmax(np.abs(q))); got.append((abs(q[i]), np.sign(q[i]), r, i - a))
        if not got: out.append((0, 0, [])); continue
        up = np.diff([x[3] for x in got]); rise = float((up > 0).mean()) if len(up) else .5
        out.append((float(np.median([x[0] for x in got])) * rise, int(np.sign(np.median([x[1] for x in got]) + 1e-9)), [(r, int(i), round(float(x), 3)) for x, _, r, i in got]))
    return out
def follow(P, ok, F, V, got, sign=1, piece=32):
    """The place in the video of every pixel (-1: none). got: rows with their places, from direction(). A row is looked for within 40 places of where the rows before it, or the nearest
    sure row, lead; its pieces within 14 places of one another, and a piece leaves the run only if that raises its score by 0.04, and by 0.01 more for each place. After three rows that fail, the whole video is searched again."""
    y = bright(P); h, w = y.shape; n = max(1, round(w / piece)); cut = np.linspace(0, w, n + 1).astype(int); at = np.full((h, w), -1, np.int64); sc = []
    sure = [(r, p) for r, p, q in got if abs(q) >= .8]; g = [(q[1] - p[1]) / (q[0] - p[0]) for p in sure for q in sure if q[0] > p[0]]; g = [x for x in g if .3 * w <= x <= 3 * w]; g = float(np.median(g)) if g else float(w)
    votes = [sum(abs(p + g * (r2 - r) - p2) <= 40 + abs(r2 - r) * .05 * w for r2, p2 in sure) for r, p in sure]; sure = [x for x, v in zip(sure, votes) if v >= .3 * len(sure)]; prev = None; steps = []; bad = 0
    def near(x, e, r):                      # the score at e, and the best within r of it
        k = len(x); lo, hi = max(0, e - r), min(F.n - k, e + r)
        if hi < lo or x.std() < 2: return None
        W = np.lib.stride_tricks.sliding_window_view(F.z[lo:hi + k], k); z = x - x.mean(); v = W.var(1) * k; q = sign * np.where(v > k * .25, W @ z / np.sqrt(np.maximum(v, 1e-6) * (z ** 2).sum()), 0); i = int(np.argmax(q - .004 * np.abs(np.arange(lo, hi + 1) - e))); return lo + i, float(q[i]), float(q[e - lo]) if lo <= e <= hi else -1.
    for r in range(h):
        o = np.flatnonzero(ok[r])
        if not len(o): continue
        a0, b0 = int(o[0]), int(o[-1]) + 1; st = float(np.median(steps[-15:])) if len(steps) >= 5 else g; guess = [] if prev is None else [prev[1] + st * (r - prev[0])]
        if sure: q = min(sure, key=lambda q: abs(q[0] - r)); guess.append(q[1] + st * (r - q[0]))
        if not guess: guess = [0.]
        e = [(a, b) for a, b in zip(cut, cut[1:]) if a >= a0 - piece and b <= b0 + piece and min(b, b0) - max(a, a0) >= 6]; e = [(max(a, a0), min(b, b0)) for a, b in e] or [(a0, b0)]; first = next(((a, b) for a, b in e if y[r, a:b].std() >= 2), None); start = None
        if first:
            a, b = first; t = [z for q in guess if (z := near(y[r, a:min(b0, a + 100)], int(round(q)) + a, 40))]; t = max(t, key=lambda z: z[1]) if t else None
            if t and t[1] >= .6: start = t[0] - a
            elif bad >= 3 and b0 - a >= 24:
                q = F.scores(y[r, a:min(b0, a + 400)])
                if q is not None and (sign * q).max() >= .9: start = int(np.argmax(sign * q)) - a; bad = 0
        if start is None: start = int(round(guess[0]))
        off = start; row = []
        for a, b in e:
            t = near(y[r, a:b], off + a, 14)
            if t:
                if t[1] >= .7 and t[1] > t[2] + .04 + .01 * abs(t[0] - a - off): off = t[0] - a; row.append(t[1])
                else: row.append(t[2])
                sc.append((r, a, row[-1]))
            i = np.arange(a, b) + off; k = (i >= 0) & (i < F.n) & ok[r, a:b]; at[r, a:b][k] = i[k]
        if row and np.median(row) < .5: bad += 1; continue
        bad = 0 if row else bad
        if row and prev is not None and prev[0] == r - 1: steps.append(start - prev[1])
        if row or prev is None: prev = (r, start)
    # at a slip the change lies somewhere between the two middles: each pixel takes whichever of the two runs fits it best
    for r, i in zip(*np.nonzero((np.diff(at, axis=1) != 1) & (at[:, 1:] >= 0) & (at[:, :-1] >= 0))):
        l, u = max(0, i + 1 - piece), min(w, i + 1 + piece); A, B = at[r, i] - i, at[r, i + 1] - i - 1; x = np.arange(l, u); x = x[(x + min(A, B) >= 0) & (x + max(A, B) < F.n)]
        if abs(A - B) > 60 or len(x) < 4: continue
        ea, eb = (np.abs((255 - P[r, x] if sign < 0 else P[r, x]) - V[x + q]).sum(1) for q in (A, B)); c = np.r_[0, np.cumsum(ea)] + np.r_[np.cumsum(eb[::-1])[::-1], 0]; j = int(np.argmin(c)); v = np.where(np.arange(len(x)) < j, x + A, x + B); k = ok[r, x]; at[r, x[k]] = v[k]
    return at, sc
def neighbours(at, P, V, sign=1):
    """F8: a pixel more than 24 levels from its own frame, and within 10 of the frame before or after it, is given to that one. Returns the new places and how many went to the frame before and after."""
    at = at.copy(); X = 255 - P if sign < 0 else P; m = at >= 0; i = at[m]; x = X[m]; own = np.abs(x - V[i]).max(1) > 24; n = {}; new = i.copy()
    for k in (-1, 1):
        j = np.clip(i + k, 0, len(V) - 1); q = own & (new == i) & (np.abs(x - V[j]).max(1) <= 10); new[q] = j[q]; n[k] = int(q.sum())
    at[m] = new; return at, n[-1], n[1]
def corr(a, b):
    a = a - a.mean(); b = b - b.mean(); d = np.sqrt((a * a).sum(dtype=np.float64) * (b * b).sum(dtype=np.float64)); return float((a * b).sum(dtype=np.float64) / d) if d > 0 else 0.
def orders(x, v):
    """B3: x = the picture's colours, v = the video's at the same places. Channel a of the picture against channel p[a] of the video."""
    cx, cv = x - x.mean(1, keepdims=True), v - v.mean(1, keepdims=True); M = [[corr(x[:, a], v[:, b]) for b in range(3)] for a in range(3)]; out = {}
    for p in PERMS: out[NAME(p)] = (float(np.mean([M[a][p[a]] for a in range(3)])), corr(cx.ravel(), cv[:, p].ravel()), float(np.abs(x - v[:, p]).mean()))
    return out
def verdict(x, v, rows):
    """C2 and C3. rows = the row of each pixel, for the ten strips."""
    o = orders(x, v); c = float(np.abs(v - v.mean(1, keepdims=True)).mean()); s = sorted(o, key=lambda k: -o[k][1]); b = s[0]; strips = [0, 0]
    if b != "RGB":
        e = np.quantile(rows, np.linspace(0, 1, 11))
        for i in range(10):
            q = (rows >= e[i]) & (rows <= e[i + 1])
            if q.sum() > 30 and np.abs(v[q] - v[q].mean(1, keepdims=True)).mean() >= 2: t = orders(x[q], v[q]); strips[1] += 1; strips[0] += t[b][1] > t["RGB"][1]
    if c < 2: r = "CANNOT TELL (nearly grey)"
    elif b == "RGB": r = "right" if o[b][1] - o[s[1]][1] >= .1 else "CANNOT TELL"
    else: r = "EXCHANGED: " + MEANS[b] if o[b][1] - o["RGB"][1] >= .1 and o[b][2] < o["RGB"][2] and strips[0] >= .9 * max(1, strips[1]) else "CANNOT TELL"
    return dict(verdict=r, best=b, second=s[1], colour=round(c, 2), strips=strips, table={k: [round(z, 3) for z in o[k]] for k in s})
def undo(x, f, g=30):
    """Repeated frames taken out, for a video made at f and saved at g frames a second. Returns the frame kept for each colour (as in analysis/true-sizes-page/check.py)."""
    d = np.abs(np.diff(x, axis=0)).max(1) > 1; best = None
    for ph in np.arange(0, 1, 1 / 60):
        s = np.floor(np.arange(len(x)) * f / g + ph + 1e-9).astype(int); r = np.diff(s) == 0; q = d[r].sum()
        if best is None or q < best[0]: best = (q, r)
    return np.flatnonzero(np.r_[True, ~best[1]])
