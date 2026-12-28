"""Fourth mark of CHECKS.txt: along which axes do the boxes of DUAL's order lie?  nice PYTHON -B analysis/dual-page/v2/axes.py DUALFACES_WORK > analysis/dual-page/v2/axes.txt"""
import sys; sys.path[:0] = ["analysis/dual-solid", "analysis/point-order"]
import numpy as np; from work import tris; from cube import fit, key; from orders import pairs, W48, bad, nm
P = tris(sys.argv[1]).reshape(-1, 3)[:585900][::10]; I = pairs(len(P)); mid = P.mean(0)
def turn(a, g): c, s = np.cos(np.radians(g)), np.sin(np.radians(g)); M = np.eye(3); i, j = [k for k in range(3) if k != a]; M[i, i] = M[j, j] = c; M[i, j] = -s; M[j, i] = s; return M
L = np.array([[1, 1, 1], [-1, -1, 2], [1, -1, 0]], float); L /= np.linalg.norm(L, axis=1)[:, None]                    # grey axis and the two directions across it
K = np.array([[.299, .587, .114], [-.168736, -.331264, .5], [.5, -.418688, -.081312]]); K /= np.linalg.norm(K, axis=1)[:, None]; u, _, v = np.linalg.svd(K); K = u @ v     # nearest turn to BT.601's Y, Cb, Cr
for n, M in [("red, green, blue", np.eye(3)), ("Y, Cb, Cr", K), ("grey axis and two across", L)] + [(f"turned by {g} degrees about {c}", turn(a, g)) for a, c in enumerate(("red", "green", "blue")) for g in (10, 20, 45)]:
    X = (P - mid) @ M.T; lo, hi = np.percentile(X, [.02, 99.98], 0); s = (hi - lo).max() * 1.11; R = sorted((bad(key(X, (lo + hi) / 2, s, fl, o, 8), I), i) for i, (fl, o) in enumerate(W48))[:3]
    b = min(((f := fit(X, *W48[i], I, 0, n=250))[0], nm(*W48[i])) for _, i in R); print(f"{n}: {100 * b[0]:.1f}% of pairs in the wrong order ({b[1]})", flush=True)
