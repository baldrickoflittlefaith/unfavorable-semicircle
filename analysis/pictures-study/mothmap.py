"""MOTH: find which gradient size is being drawn at each moment and where anything departs from a plain gradient.
Prints runs of the best period (99 x 3^k samples of 2 frames). Usage: mothmap.py FILE.s2.rgb ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
W = [99 * 3 ** k for k in range(7)]
if __name__ == "__main__":
    B = 891; carry = None
    x = load(sys.argv[1:]); n = len(x) // B
    E = np.full((len(W), n), 99., np.float32)
    for j, w in enumerate(W):
        if 2 * w >= len(x): continue
        d = np.abs(x[2 * w:] - 2 * x[w:-w] + x[:-2 * w]).mean(1)  # second difference down the rows
        m = min(n, len(d) // B); E[j, :m] = np.median(d[:m * B].reshape(m, B), 1)
        s = np.abs(x[w:] - x[:-w]).mean(1); 
    k = E.argmin(0); lo = E.min(0); r = np.r_[0, np.flatnonzero(np.diff(k)) + 1, n]
    for a, b in zip(r[:-1], r[1:]):
        if b - a >= 2: print(f"{a*B:>9d} {(b-a)*B:>8d} w={W[k[a]]:<6d} resid={lo[a:b].mean():.2f} max={lo[a:b].max():.1f} start rgb={x[a*B].astype(int)}")
