"""K of CHECKS.txt. nice PYTHON -B analysis/frame-rule/seam.py > analysis/frame-rule/seam.txt"""
from core import *
def seam(name, xs, N, F, W, cut):
    for t, E in (("the rule, E = 2.1", OLD), ("YouTube's rule on a late film, E = 0.197", Fr(197, 1000)), ("YouTube's rule, E = 0.5", Fr(1, 2)), ("today's placement", None)):
        for h, sel in (("even videos", xs[::2]), ("odd videos", xs[1::2]), ("all", xs)):
            s = np.zeros(W); n = np.zeros(W)
            for x in sel:
                y = x[cut:] if E is not None else x; k = fast(N + 9, F, E)[:len(y)] if E is not None else np.floor((np.arange(len(y)) + .5) * float(Fr(F)) / 30).astype(int); ok = np.diff(k) == 1; d = np.log(3 + np.linalg.norm(np.diff(y, axis=0), axis=1)); np.add.at(s, k[:-1][ok] % W, d[ok]); np.add.at(n, k[:-1][ok] % W, 1)
            m = s / np.maximum(n, 1); o = np.argsort(-m)[:5]; w = lambda c: f"{c + 1}|{(c + 1) % W + 1}"; print(f"{name}, {t}, {h}: largest steps between columns " + ", ".join(f"{w(int(c))} ({m[c]:.2f})" for c in o) + f"; middle {np.median(m):.2f}, the 1% highest from {np.percentile(m, 99):.2f}; at {W}|1 {m[W - 1]:.2f}", flush=True)
seam("CLEAN", [rd(f"series/clean-{i}") for i in range(8)], 32768, "31", 512, 1)
seam("BRINE", [rd(f"brine/{i}") for i in range(16)], 10000, "111/2", 1000, 0)
