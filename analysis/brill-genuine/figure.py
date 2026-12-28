"""Draws two-rhythms.png.  python3 -B analysis/brill-genuine/figure.py"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
(B, kB), (L, kL), (N, kN) = public(); X = N.copy(); k = kN.copy()
for x, q in ((L, kL), (B, kB)): n = len(x); X[:n][q] = x[q]; k[:n] |= q
m = X.max(2); P = posted(); K2 = jpeg(np.asarray(Image.open("analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png").convert("RGB")).astype(float)[-1000:]); K3 = np.asarray(Image.open("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg")).astype(float)
def vid(ax):
    a, b = (m[:, :-1], m[:, 1:]) if ax else (m[:-1], m[1:]); q = (k[:, :-1] & k[:, 1:]) if ax else (k[:-1] & k[1:]); o = 0 if ax else 1
    return ((np.abs(a - b) > 6) & q).sum(o) / np.maximum(q.sum(o), 1)
def fold(v, per, first, nb=9): t = (np.arange(len(v)) + first) / per % 1; e = even(v) / v.mean() * 100; return np.array([e[(t * nb).astype(int) == i].mean() for i in range(nb)])
W = (("Public videos,\nrows 0 to 159", None), ("Copy of 2022,\nrows 160 to 999", P), ("This project's forgery,\nrows 160 to 999", K2), ("Patchwork of public pixels,\nrows 160 to 999", K3))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10}); fig, A = plt.subplots(2, 4, figsize=(11, 5.4), sharey=True, sharex=True, facecolor="#fcfcfb")
for r, (ax_, per, name) in enumerate(((1, 1 / .22671, "From column to column\n(period 4.411)"), (0, 1 / .22628, "From row to row\n(period 4.419)"))):
    for c, (t, Q) in enumerate(W):
        a = A[r, c]; a.set_facecolor("#fcfcfb"); v = fold(vid(ax_), per, 0) if Q is None else fold(steps(luma(Q)[160:], ax_, 12), per, 0 if ax_ else 160); print(name.split("\n")[0], t.replace("\n", " "), np.round(v, 1))
        a.bar(np.arange(9) + .5, v, .82, color="#2a78d6"); a.axhline(0, color="#898781", lw=.8); a.grid(axis="y", color="#e1e0d9", lw=.6); a.set_axisbelow(True); a.set_xticks([0, 4.5, 9], ["0", "½", "1"]); a.tick_params(length=0, colors="#52514e")
        for s in a.spines.values(): s.set_visible(False)
        if r == 0: a.set_title(t, fontsize=10, color="#0b0b0b", loc="left")
        else: a.set_xlabel("place within one period", color="#52514e", fontsize=9)
        if c == 0: a.set_ylabel(name, color="#0b0b0b"); a.yaxis.set_major_formatter(lambda y, _: f"{y:+.0f}%" if y else "0")
fig.tight_layout(w_pad=1.5, h_pad=1.5); fig.savefig("analysis/brill-genuine/two-rhythms.png", dpi=110)
