"""Part 1c: the same with the carry-over of the video taken into account.   nice PYTHON -B analysis/stem-blender/carry.py WORK > analysis/stem-blender/carry.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from pooled import *
from scipy.optimize import least_squares
def smear(B, t): return B + sum(q * (np.roll(B, k + 1, 0) - B) for k, q in enumerate(t))
def fit(P, B):
    t = np.zeros(3)
    for _ in range(4):
        m, s2, *_ = pool(P, smear(B, t)); g = lambda t: ((lambda q: turn(np.c_[m, 0 * m[:, 0]], q)[0](q)[:, :2])(smear(B, t)) - m).ravel(); t = least_squares(g, t).x
    return t
def unsmear(x, t):                                       # solve back: x = (1 - sum t) b + sum t_k b[i-k]
    n = len(x); K = np.eye(n) * (1 - sum(t)) + sum(q * np.roll(np.eye(n), k + 1, 0) for k, q in enumerate(t)); return np.linalg.solve(K, x)
if __name__ == "__main__":
    M = rounds().mean(2); G = groups(); a, b = pieces(M, "ABD"), pieces(M, "EF")
    st = np.linalg.norm(G[1:].mean(1) - G[:-1].mean(1), axis=1); j = np.flatnonzero(st > 8) + 1; j = j[j % R > 7]; u = G[j - 1, 3:].mean(1) - G[j, 3:].mean(1); f = [float(((G[j, k] - G[j, 3:].mean(1)) * u).sum() / (u ** 2).sum()) for k in range(6)]
    print(f"NO MODEL: {len(j)} jumps over 8 levels between groups: share of the jump still missing in frames 1 to 6 of the new group (against the mean of 4 to 6):", np.round(f, 3))
    print("\nfitted on A, B, D (carry-over from 1, 2, 3 groups before), scored on E and F (12 pieces)"); T = {n: fit(a, B) for n, B in MODELS.items()}
    e0 = chi(b, smear(sub, T["subdivided square, 2.78 order"]))[0]
    for n, B in MODELS.items(): e = chi(b, smear(B, T[n]))[0]; d = (e - e0).reshape(16, 64).mean(1); print(f"   {n:48s} carry-over {np.round(T[n], 3)}  chi-square {e.mean():8.2f}   over the first {d.mean():8.2f} +- {d.std(ddof=1)/4:.2f}")
    P = a + b; q = "square pressed to a circle"; t = T[q]; av, se, mo = outline([unsmear(x, t) for x in P]); print(f"\nOUTLINE after taking the carry-over off (as fitted with '{q}'): fourfold {av[0]:.4f} +- {se[0]:.4f}, crosswise {av[1]:.4f} +- {se[1]:.4f}; models:", {k: round(float(mo[k]), 4) for k in list(mo)[:1] + list(mo)[5:9] + list(mo)[12:13]})
    m = pool([unsmear(x, t) for x in P], MODELS[q])[0]; m = m - m.mean(0); z = lambda q: np.linalg.norm(q.reshape(4, 16, 16, 2)[:, np.arange(16), np.arange(16)], axis=2).mean(0)
    print("\nDIAGONAL: distance from the middle of the 16 places on the diagonal of a block, share of the mean of the 16 places at the side's middle"); y = lambda q: (z(q) / np.hypot(*q.reshape(4, 16, 16, 2)[:, 0, 15].T).mean()).round(3).tolist()
    print("   STEM", y(m)); [print("   " + n, y(MODELS[n][:, :2])) for n in list(MODELS)[:1] + list(MODELS)[5:9]]
