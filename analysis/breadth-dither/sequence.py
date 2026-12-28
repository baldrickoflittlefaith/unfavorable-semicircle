"""F2 and F3.   nice PYTHON -B analysis/breadth-dither/sequence.py > analysis/breadth-dither/sequence.txt   (then with "below" and "rows" for the controls)"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from collections import defaultdict
rng = np.random.default_rng(4)
if len(sys.argv) > 1:                                                   # controls by us in place of BREADTH
    from dither import *; from scipy.ndimage import gaussian_filter as gf; a = np.stack([gf(rng.normal(size=(128, 1024)), (12, 50)) for _ in range(3)], 2); a = np.array([.2, .47, .52]) + .12 * a / a.std()
    H0 = spoil(states(steps(a, "three below, equal") if sys.argv[1] == "below" else (np.diff(gf(rng.normal(size=a.shape), (0, .8, 0)), axis=0, prepend=0) > 0) * 1), rng); print("CONTROL by us:", sys.argv[1])
s, n = share(np.isin(H0, (0, 1, 5)), H0 >= 0); u, _ = share(H0 == 6, H0 >= 0); Z = np.where((s < .5) & (n > 24.5), 1, np.where((u < .5) & (n > 24.5), 2, 0)); Z[H0 < 0] = 0
def lines(H, how):
    """list of (states, patch types, places)"""
    out = []
    for i in range(1, 1023) if how == "down" else range(128):
        r, z = (H[:, i], Z[:, i]) if how == "down" else (H[i, 1:1023], Z[i, 1:1023]); a = []
        for j in range(len(r)):
            if r[j] < 0:
                if len(a) > 5: out.append(a)
                a = []
            elif how == "down" or not a or a[-1][0] != r[j]: a.append((int(r[j]), int(z[j]), (j, i) if how == "down" else (i, j)))
        if len(a) > 5: out.append(a)
    return out
def draw(L):
    T = np.full((3, 7, 7, 7), 1e-3); [np.add.at(T, (a[i][1], a[i - 2][0], a[i - 1][0], a[i][0]), 1) for a in L for i in range(2, len(a))]; Q = T.cumsum(3) / T.sum(3, keepdims=True); o = []
    for a in L:
        b = a[:2]
        for i in range(2, len(a)): b = b + [(int(min(6, np.searchsorted(Q[a[i][1], b[-2][0], b[-1][0]], rng.random()))), a[i][1], a[i][2])]
        o.append(b)
    return o
def pairs(L, k):
    D = defaultdict(list); n = 0
    for a in L:
        for i in range(0, len(a) - k + 1): t = tuple(c[0] for c in a[i:i + k]); D[t].append(a[i][2])
    for t, p in D.items():
        for q, same in ((p, True), (D.get(t[::-1], []), False)):
            A, B = np.array(p), np.array(q)
            if len(B) == 0: continue
            far = (np.abs(A[:, None, 1] - B[None, :, 1]) > 40) | (np.abs(A[:, None, 0] - B[None, :, 0]) > 8); n += int(far.sum())
    return n // 2
for how in ("down", "along, repeats removed"):
    L = lines(H0, how); R = [draw(L) for _ in range(5)]
    for k in (6, 8, 10): v = pairs(L, k); w = [pairs(r, k) for r in R]; print(f"F2 {how}, k = {k}: equal pairs {v}, drawn {np.mean(w):.0f} (from {min(w)} to {max(w)}), ratio {v / np.mean(w):.2f}", flush=True)
ok = (Z == 1); g, b = np.isin(H0, (2, 3)) * 1., np.isin(H0, (3, 4)) * 1.
def ac(p, q, dy, dx):
    a = np.roll(q, (-dy, -dx), (0, 1)); o = ok & np.roll(ok, (-dy, -dx), (0, 1)); o[128 - dy:] = False if dy else o[128:]; return np.corrcoef(p[o], a[o])[0, 1]
for nm, p, q in (("green", g, g), ("blue", b, b), ("green then blue", g, b)):
    print("F3", nm, "correlation at lags: rows 0 to 4 down, columns -4 to 4 across"); [print("   ", [round(float(ac(p, q, dy, dx)), 2) for dx in range(-4, 5)]) for dy in range(5)]
