"""lattice.png: how much more or less often BRILL's brightness changes at each place within 4 pixels of a picture 907 wide and 905 high.  python3 -B analysis/brill-small/figure.py"""
import sys; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import posted, luma, public
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
Y = luma(posted()); (B, kB), (L, kL), (N, kN) = public(); V = N.max(2); k = kN.copy(); V[:50][kL] = L.max(2)[kL]; k[:50] |= kL
def fold(p, w):
    p = p - np.convolve(np.pad(p, 15, "reflect"), np.ones(31) / 31, "valid"); u = (np.arange(len(p)) + 1) * w / 1000 % 4; b = np.floor(u * 4).astype(int); return 100 * np.array([p[b == i].mean() for i in range(16)])
fig, ax = plt.subplots(1, 3, figsize=(11, 3.2)); x = np.arange(16) / 4 + .125
ax[0].plot(x, fold(profile(Y[160:]), 907), "o-", color="#2a6fbb", label="copy of 2022, rows 160 to 999"); ax[0].plot(x, fold(profile(V, 12, k), 907), "s--", color="#d9822b", label="public videos, rows 0 to 159"); ax[0].set_title("Columns, source 907 wide", fontsize=10)
ax[1].plot(x, fold(profile(Y.T), 905), "o-", color="#2a6fbb"); ax[1].set_title("Rows, source 905 high", fontsize=10)
for a in ax[:2]: a.axhline(0, color="#888", lw=.7); a.set_xlabel("place within 4 source pixels"); a.set_ylabel("changes above average (percentage points)", fontsize=8)
s = np.arange(895, 920, .05); E = lambda b: np.exp(-2j * np.pi * np.outer(s / 4000, np.arange(999) + 1)); 
for p, c, n in ((profile(Y), "#2a6fbb", "columns"), (profile(Y.T), "#3a9a5b", "rows")): ax[2].plot(s, abs(E(4) @ clean(p)[0]), color=c, label=n)
for v in (905, 907): ax[2].axvline(v, color="#888", lw=.7, ls=":")
ax[2].set_title("Which size fits blocks of 4", fontsize=10); ax[2].set_xlabel("size of the source in pixels"); ax[2].set_ylabel("strength (random order: about 1)", fontsize=8); ax[0].legend(fontsize=7); ax[2].legend(fontsize=7); fig.tight_layout(); fig.savefig("analysis/brill-small/lattice.png", dpi=110)
