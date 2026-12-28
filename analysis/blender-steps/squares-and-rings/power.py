"""P1, P2 of CHECKS.txt.  from the project folder: PYTHON -B power.py > power.txt"""
from f7 import *
N32 = [n for n in B if n[:2] != "C4"]; h = "cube, 3 times, half z-"
def f8(M): A = np.array([seen(q) for q in M]); return max((float(agree(A, B[n][1][o]).mean()), n, k) for n in N32 for k, o in B[n][2].items())
print("P1, the eight real rims of the half cube")
for u in range(8):
    X = r3(25727 + 416 * u + 384, 32); M = X.mean((0, 2)); s = noise(X); r = f7([M], N32); w = [x for x in r if x[1] == h]; q = w[0]; g = f8([M]); sp = np.sqrt(((M - M.mean(0)) ** 2).sum(1).mean())
    print(f"   unit {u + 1}: spread {sp:.2f} noise {s:.3f} | best of all {np.sqrt(r[0][0] / 32) / s:.2f} x [{r[0][1]}, {r[0][2]}] | {h}: " + ", ".join(f"{x[2]} {np.sqrt(x[0] / 32) / s:.2f} x" for x in w) + f" | order alone, best {g[0]:.0%}")
X = r3(29055, 160); C = X.mean(0).reshape(5, 32, 4, 3); s0 = noise(X); sc = float(np.sqrt(X.var(0, ddof=1).sum(2).mean() / 3)); r = f7(C.mean(2), N32); e, n, k, idx, v = r[0]; ss, a, z = shared(C, n, k, idx); E, pos, O = B[n]; T = np.zeros((5, 32, 4, 24))
for j in range(5):
    o = O[k][idx[j]]
    for q in range(4): w = (a + z * q) % 4; l = j + (w > 1); T[j, :, q, 4 * l:4 * l + 3] = E[o, 0 if w in (0, 3) else 1]; T[j, :, q, 4 * l + 3] = 1
T = T.reshape(-1, 24); Y = C.reshape(-1, 3); true = T @ np.linalg.lstsq(T, Y, rcond=None)[0]; print(f"\nP2 planted from [{n}, {k}]; spread of the planted middles by ring", [round(float(np.sqrt(((q - q.mean(0)) ** 2).sum(1).mean())), 2) for q in true.reshape(5, 32, 4, 3).mean(2)])
G = []
for t in range(100):
    J = np.r_[[[0, 0, 0]], np.diff(true, axis=0)]; L = np.linalg.norm(J, axis=1); short = np.where(np.arange(640) % 4 == 0, .8, .5); d = true - J * (np.minimum(short, L) / np.maximum(L, 1e-9))[:, None]; V = []
    for _ in range(3): u = np.linalg.qr(rng.normal(size=(3, 3)))[0]; V.append((np.round(d @ u + 128 + rng.normal(size=d.shape) * sc)).reshape(160, 4, 3))
    V = align(V); D = V.mean(0).reshape(5, 32, 4, 3); s = noise(V); c2 = float(np.sqrt(V.var(0, ddof=1).sum(2).mean() / 3)); q = f7(D.mean(2), N32)[0]; x = shared(D, q[1], q[2], q[3]); G.append((np.sqrt(q[0] / 160) / s, np.sqrt(x[0] / 640) / c2, f8(D.mean(2))[0], s))
G = np.array(G); print(f"noise {G[:, 3].mean():.3f} (STEM {s0:.3f})"); [print(f"   {nm}: middle {np.median(G[:, i]):.2f}, range {G[:, i].min():.2f} to {G[:, i].max():.2f}, pass {p.sum()} of 100") for i, (nm, p) in enumerate((("F7 miss of middles, x noise", G[:, 0] <= 1.5), ("F7 miss of corners, x noise", G[:, 1] <= 1.5), ("F8 share in order", G[:, 2] >= .9)))]
