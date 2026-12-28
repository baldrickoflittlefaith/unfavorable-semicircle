"""LOCUS and STEM: do the group averages come in rows of 16, or of any other length? CHECKS.txt, end of part 1.   nice PYTHON -B analysis/slim-order/rows.py WORK > analysis/slim-order/rows.txt"""
import sys, numpy as np
def F(x, m): n = len(x) // m * m; y = x[:n].reshape(-1, m); return n / m * y.mean(0).var() * m / (m - 1) / (y.var(0, ddof=1).mean())
def run(name, c, size=4096):
    s = np.linalg.norm(np.diff(c, axis=0), axis=1); s = np.log(np.where(np.isnan(s), np.nanmedian(s), s) + .1); M = np.arange(2, 301); rng = np.random.default_rng(6); win = {m: 0 for m in M}; Q = []; W = len(s) // size
    for w in range(W):
        x = s[w * size:(w + 1) * size]; f = np.array([F(x, m) for m in M]); b = x[:size // 7 * 7].reshape(-1, 7); null = np.array([[F(b[rng.permutation(len(b))].ravel(), m) for m in M] for _ in range(4)]); z = f - 1; z = z * np.sqrt((M - 1) / 2); nz = (null - 1) * np.sqrt((M - 1) / 2); Q.append(z); lim = np.percentile(nz, 99.9)
        for i, m in enumerate(M):
            other = z[(M % m != 0) & (m % M != 0)].max(); win[m] += z[i] > lim and z[i] > other
    Q = np.array(Q); o = np.argsort(-Q.mean(0))[:6]; print(f"{name}: {W} windows; strongest lengths (average z):", [(int(M[i]), round(float(Q.mean(0)[i]), 1)) for i in o], "| 16:", round(float(Q.mean(0)[14]), 1), "| windows won:", {int(m): int(k) for m, k in sorted(win.items(), key=lambda t: -t[1])[:5]}, "-> 16 counts" if win[16] >= W / 2 else "-> 16 does not count", flush=True)
np.seterr(all="ignore"); P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float)[:166666 * 6].reshape(-1, 6, 3).mean(1); run("STEM, as posted", P[7:]); run("STEM, second round", P[49032 + 7:2 * 49032]); L = np.load(sys.argv[1] + "/locus-mean.npy"); run("LOCUS, eight copies averaged", L)
