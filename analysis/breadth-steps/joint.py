"""C22, the last fit: all numbers of the chain together.   nice PYTHON -B analysis/breadth-steps/joint.py BP BS > analysis/breadth-steps/joint.txt   Replaces BS/sides.npz"""
import sys; sys.path[:0] = ["analysis/breadth-steps"]; from chain import *; MOD = sys.modules["chain"]; HALF = 7782; nF = len(F); res = []
x0 = np.load(BS + "/fine.npz")["x"]; C, cp, w = chain(x0[0], shr=x0[1], box=x0[2:].reshape(-1, 4)); m = common(F, C, len(C) - nF, 300); SPLIT = w[m[np.searchsorted(m[:, 0], HALF), 1]]; START = w[m[0, 1]]; FREE = [0, 1, 2, 3, 4, 8, 9, 10, 11]
ST = {False: [.1685, .566, -1.68, 8.57, -10.4, 2.65, 4.95, 38.38, 47.86], True: [.1695, .566, -1.65, 8.6, -10.4, 2.65, 4.99, 38.38, 47.86]}; SD = np.array([.001, .0015, .02, .04, .04, .02, .03, .08, .08])
def score(x, half, band=120): y = x0.copy(); y[FREE] = x; C, cp, w = chain(y[0], shr=y[1], box=y[2:].reshape(-1, 4)); a, b = (np.searchsorted(w, START), np.searchsorted(w, SPLIT)) if half == 0 else (np.searchsorted(w, SPLIT), len(C)); O = F[:HALF] if half == 0 else F[HALF:]; D = C[a:b]; m = common(O, D, (len(D) - len(O)) // 2, band); return len(m) - .5 * (len(D) - len(m)), len(m), len(D), len(C)
for piv in (False, True):
    MOD.PIVOT = piv; rng = np.random.default_rng(0); x = np.array(ST[piv]); b = score(x, 0)
    for t in range(450):
        y = x + SD * rng.normal(size=9) * (rng.random(9) < .5) * rng.choice([.3, 1, 2]); s = score(y, 0)
        if s[0] >= b[0]: x, b = y, s
    print("scaled about", "the middle of the selection" if piv else "zero", ": first half", b, np.round(x, 4).tolist(), flush=True); res.append((b[0], piv, x))
_, piv, x = max(res, key=lambda r: r[0]); MOD.PIVOT = piv; t = score(x, 1); y = x0.copy(); y[FREE] = x; np.savez(BS + "/sides.npz", c=y[0], f=y[1], box=y[2:].reshape(-1, 4), piv=piv)
print("taken: middle", piv); print(f"TEST second half: {t[1]} of {nF - HALF} sent edges in order = {t[1] / (nF - HALF):.4f}; surplus {t[2] - t[1]} of {t[2]}; EDGES OF THE WHOLE LIST {t[3]}")
C, cp, w = chain(y[0], shr=y[1], box=y[2:].reshape(-1, 4)); m = common(F, C, len(C) - nF, 300); print("clean part, both halves:", len(m), "of", nF, "; calculated edges before it", np.searchsorted(w, START), "; sent 3053")
