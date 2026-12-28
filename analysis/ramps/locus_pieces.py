"""LOCUS is one piece drawn eight times. Compare each eighth (two videos) with the first, colour by colour in time order, and
find the turn or mirror that carries one onto the other."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from solid import *
L = [np.concatenate([load([f"{DATA}/locus-{i}.s2.rgb"]) for i in (2 * k, 2 * k + 1)]) for k in range(8)]
n = min(map(len, L)); A = L[0][:n]; ok0 = A.min(1) > 20; print("held samples per piece (every 2nd frame)", [len(a) for a in L])
for k in range(8):
    B = L[k][:n]; best = None
    for s in range(-3, 4):
        a, b = A[max(0, -s):n - max(0, s)], B[max(0, s):n - max(0, -s)]; ok = (a.min(1) > 20) & (b.min(1) > 20)
        X = np.c_[a[ok], np.ones(ok.sum())]; M, *_ = np.linalg.lstsq(X, b[ok], rcond=None); e = (b[ok] - X @ M); v = (e.std(0).mean(), s, M)
        if best is None or v[0] < best[0]: best = v
    print(k, "misfit sd %.2f" % best[0], "shift", best[1], "matrix (rows: from R,G,B; plus offset)", best[2].round(2).tolist())
# carry all eight back onto the first and average: video noise falls by about sqrt(8)
S = np.zeros((n, 3)); W = np.zeros((n, 1))
for k in range(8):
    B = L[k][:n]; ok = (A.min(1) > 20) & (B.min(1) > 20); X = np.c_[B[ok], np.ones(ok.sum())]; M, *_ = np.linalg.lstsq(X, A[ok], rcond=None)
    S[ok] += X @ M; W[ok] += 1
P = (S / np.maximum(W, 1))[W[:, 0] >= 4]; np.save(TMP + "/locus1.npy", P); print("averaged piece", len(P))
V = [(0, 90), (0, -90), (0, 0), (90, 0), (30, 35), (210, -35)]; ims = [view(P, *v, size=700, r=1) for v in V]
save(np.concatenate([np.concatenate(ims[:3], 1), np.concatenate(ims[3:], 1)]), OUT + "/locus-one-piece.png")
