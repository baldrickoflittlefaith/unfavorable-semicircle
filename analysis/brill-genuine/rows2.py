"""Tests 1e to 1h.  python3 -B analysis/brill-genuine/rows2.py > analysis/brill-genuine/rows2.txt"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *
T = 12; P = posted(); Y = luma(P); (B, kB), (L, kL), (N, kN) = public(); X = N.copy(); k = kN.copy()
for x, q in ((L, kL), (B, kB)): n = len(x); X[:n][q] = x[q]; k[:n] |= q
m = X.max(2)
def vid(ax):
    a, b = (m[:, :-1], m[:, 1:]) if ax else (m[:-1], m[1:]); q = (k[:, :-1] & k[:, 1:]) if ax else (k[:-1] & k[1:]); o = 0 if ax else 1
    return ((np.abs(a - b) > 6) & q).sum(o) / np.maximum(q.sum(o), 1)
cv, rv = vid(1), vid(0); fs = np.arange(.2240, .2290, 1e-5)
def rows(Y, first=160):
    r = steps(Y[first:], 0, T); z = [wave(r, f, first)[0] for f in fs]; f = fs[int(np.argmax(z))]; z, p = wave(r, f, first); g = np.arange(.03, .48, 2e-4)
    g = g[[abs(x * 8 - round(x * 8)) / 8 > .004 and abs(x * 17.647 - round(x * 17.647)) / 17.647 > .004 for x in g]]; hi = max(wave(r, x, first)[0] for x in g)
    return r, f, z, p, hi
print("1e, 1f ROWS"); r, f, z, p, hi = rows(Y); zp, pp = wave(rv, f); print("  rows 160-999 alone: frequency %.5f (period %.4f), strength %.1f, highest elsewhere %.1f" % (f, 1 / f, z, hi)); print("  phase continued to the public rows %.0f, measured there in the videos %.0f (strength %.1f): %+.0f degrees" % (p, pp, zp, turn(pp, p)))
h = [wave(steps(Y[a:b], 0, T), f, a) for a, b in ((160, 580), (580, 1000))]; print("  halves: %.1f at %+.0f, %.1f at %+.0f" % (h[0][0], turn(h[0][1], p), h[1][0], turn(h[1][1], p)))
print("  bands of 140:", " ".join("%.1f/%+.0f" % (a, turn(b, p)) for a, b in (wave(steps(Y[q:q + 140], 0, T), f, q) for q in range(160, 1000, 140))))
rng = np.random.default_rng(2); e = []     # error of the prediction: public phase from random halves of the columns, below likewise
for _ in range(200):
    c = rng.integers(0, 50, 50); idx = (c[:, None] * 20 + np.arange(20)).ravel(); q = np.abs(np.diff(Y[160:][:, idx], axis=0)) > T; v = q.mean(1); zz = [wave(v, x, 160)[0] for x in fs[::4]]; e.append(wave(v, fs[::4][int(np.argmax(zz))], 160)[1])
e = np.array([turn(x, p) for x in e]); print("  error of the continued phase (200 draws of blocks of 20 columns): %.0f degrees" % np.sqrt((e ** 2).mean()))
def clean(v, per=17.644):
    v = even(v); t = np.arange(len(v)); A = np.stack([g(2 * np.pi * h * t / per) for h in range(1, 9) for g in (np.sin, np.cos)], 1); return v - A @ np.linalg.lstsq(A, v, rcond=None)[0]
def moves(a, b, R=400):
    n = len(a); return np.array([cor(a[max(0, -d):n - max(0, d)], b[max(0, d):n + min(0, d)]) for d in range(-R, R + 1)])
def say(name, a, b):
    s = moves(a, b); o = np.argsort(-s)[:4]; print("  %-34s at move 0 %.3f, rank %d of 801; highest %s" % (name, s[400], (s > s[400]).sum() + 1, ", ".join("%.3f at %d" % (s[i], i - 400) for i in o))); return s
def columns(name, Y):
    low = steps(Y[160:], 1, T); print(name); say("1g whole", even(cv), even(low)); n = 0
    for a in range(160, 1000, 140): s = say(f"   rows {a}-{a + 139}", even(cv), even(steps(Y[a:a + 140], 1, T))); n += s.argmax() == 400
    print("   bands with move 0 highest: %d of 6" % n); say("1h whole, without the rhythm", clean(cv), clean(low))
print("\n1g, 1h COLUMNS"); columns("THE COPY OF 2022", Y); columns("K2, this project's forgery", luma(jpeg(np.asarray(Image.open("analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png").convert("RGB")).astype(float)[-1000:])))
columns("K3, patchwork, the first", luma(np.asarray(Image.open("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg")).astype(float)))
