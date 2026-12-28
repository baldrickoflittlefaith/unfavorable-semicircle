"""LANYARD: ten pictures a second in the archive's copy, their order, and the sound. Later addition 6 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/tens.py MP4 > analysis/lanyard-page/tens.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
def pictures(f): b = frames(f).astype(np.float32).mean(3); return b, [k for k in range(14, 450) if k % 3 != 1]
if __name__ == "__main__":
    b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3); x = sound(FILE); P = b[K]; n = len(P); d = np.abs(np.diff(b, axis=0)).mean((1, 2)); s = np.arange(1, 450)
    new, old = (s >= 15) & (s % 3 != 1), (s >= 15) & (s % 3 == 1); print(f"a) lit pictures {n}; steps to a new picture {new.sum()}: smallest {d[new].min():.2f}, middle {np.median(d[new]):.1f}; steps without one {old.sum()}: middle {np.median(d[old]):.2f}, largest {d[old].max():.2f}; those of 4 or more at frames {s[old & (d >= 4)].tolist()}; exactly alike {(d[old] == 0).sum()}")
    e = np.abs(np.diff(P, axis=0)).mean((1, 2)); y = [level(z, R // 10) for z in (x, band(x, 0, 150), band(x, 2000, 3800))]; T = [int(k / 1.5 + 1e-9) for k in K[1:]]; assert np.all(np.diff(T) == 1); print("   the second picture begins at", T[0] / 10, "s, the last at", T[-1] / 10, "s")
    F = [z[T] for z in y] + [np.r_[0, np.diff(z)][T] for z in y]
    for t, dl in (("no delay", (0,)), ("delays of -3 to 3", range(-3, 4))): v, c, q = insync(e, F, dl, range(10, 281)); print(f"b) {t}: {v:.3f}, reached by {100 * q:.1f}% of the shifts | {c.round(3).tolist()}")
    for w in (.05, .1, .2, .3):
        k = 0
        for _ in range(20): q = e.copy(); o = np.argsort(-F[4])[:int(w * len(q))]; hi = np.argsort(-q)[:len(o)]; val = q[hi].copy(); q[hi] = q[o]; q[o] = rng.permutation(val); k += insync(q, F, (0,), range(10, 281))[2] < .01
        print(f"   control: the largest {100 * w:.0f}% of the changes moved to the rises of the bass: found in {k} of 20")
    M = np.abs(P[:, None] - P[None]).mean((2, 3)); far = np.abs(np.subtract.outer(range(n), range(n))) >= 5; A = np.array([M[i][far[i]].mean() for i in range(n)]); E = M - (A[:, None] + A[None]) / 2; W = 10
    np.save(sys.argv[2], M) if len(sys.argv) > 2 else None
    fw = {(i, i + L): E[np.arange(i, i + W), np.arange(i, i + W) + L].mean() for L in range(5, 201) for i in range(n - L - W + 1)}
    rv = [E[np.arange(i, i + W), j - np.arange(W)].mean() for i in range(n - W) for j in range(i + W + 5 + W, n)]
    print(f"c) average difference {A.mean():.1f}; ten in a row, forwards: lowest {min(fw.values()):.2f}, reversed: lowest {min(rv):.2f} (0.1% point {np.percentile(rv, .1):.2f})"); hit = sorted((v, k) for k, v in fw.items() if v < min(rv)); print("   passages under every reversed one:", len(hit)); print("   by distance:", sorted(Counter(k[1] - k[0] for v, k in hit).items(), key=lambda q: -q[1])[:25])
    for v, (i, j) in hit[:12]: print(f"   {v:.2f}: pictures {i} and {j}, distance {j - i}, raw difference {M[np.arange(i, i + W), np.arange(j, j + W)].mean():.1f}")
    D = [np.diagonal(E, L).mean() for L in range(1, 201)]; o = np.argsort(D); print("   whole distances, lowest average:", [(int(L) + 1, round(float(D[L]), 2)) for L in o[:15]]); print("   distances 1 to 60:", [round(float(v), 1) for v in D[:60]])
