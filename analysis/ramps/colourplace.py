"""Use two colour channels as x and y and show the mean of the third there (and the density). One row per file set:
R,G>B  R,B>G  G,B>R  then the three densities. Usage: colourplace.py OUT.png STEP FILE... [+ FILE...]"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *


def place(P, a, b, c, n=256):
    i = P[:, b].clip(0, 255).round().astype(int) * n // 256 * n + P[:, a].clip(0, 255).round().astype(int) * n // 256
    k = np.bincount(i, minlength=n * n); s = np.bincount(i, P[:, c], n * n); return (s / np.maximum(k, 1)).reshape(n, n), k.reshape(n, n)


if __name__ == "__main__":
    out, step = sys.argv[1], int(sys.argv[2]); R = []
    for grp in " ".join(sys.argv[3:]).split(" + "):
        P = load(grp.split())[::step]; ims = []; den = []
        for a, b, c in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            m, k = place(P, a, b, c); v = m[k > 0]; lo, hi = np.percentile(v, [1, 99]); ims.append(np.where(k > 0, .15 + .85 * ((m - lo) / max(hi - lo, 1)).clip(0, 1), 0)); den.append(np.log1p(k) / np.log1p(k).max())
        R.append(np.concatenate(ims + den, 1)); print(grp[-60:], len(P))
    save(np.concatenate(R), out)
