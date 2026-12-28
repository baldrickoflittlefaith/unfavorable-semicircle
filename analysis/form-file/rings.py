"""Is the thing in the 46 pictures round, and where is its centre?  python3 -B rings.py FORM2.npy"""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r")[0]; END = 27759405; rng = np.random.default_rng(1); n = 46
def frames(w): e = END - (n * 131072 if w == 64 else 0); return np.asarray(x[e - n * w * w * 8:e], float).reshape(n, w, w, 8).mean(3)
def search(P, y0, step, pad):            # P: rows x columns of blocks
    h, w = P.shape; Y, X = np.mgrid[0:h, 0:w]; v = P - P.mean(); tot = (v * v).sum(); best = (-1, 0, 0)
    for cy in range(-pad, h + pad, step):
        for cx in range(-pad, w + pad, step):
            k = np.hypot(Y - cy, X - cx).astype(int).ravel(); c = np.bincount(k); s = np.bincount(k, v.ravel()); m = c > 0; q = m.sum(); R = (s[m] ** 2 / c[m]).sum() / tot; a = 1 - (1 - R) * (P.size - 1) / (P.size - q)
            if a > best[0]: best = (a, cx, cy + y0)
    return best
L, S = frames(128), frames(64); hit = same = 0; prev = []
for i in range(n):
    h = 105 if i > 7 else (50, 50, 50, 66, 82, 88, 94, 98)[i]; A = L[i, 27:h]; b = search(A, 27, 2, 60); q = max(search(A[rng.permutation(len(A))], 27, 4, 60)[0] for _ in range(5)); s = search(S[i, 14:h // 2], 14, 1, 30); hit += b[0] > q
    d = np.hypot(b[1] - 2 * s[1], b[2] - 2 * s[2]); same += d <= 6
    print("frame %2d: centre column %4d row %4d, explained %.3f; rows shuffled, best of 5: %.3f | half-size copy: centre %4d %4d (doubled), %.3f" % (i + 1, b[1], b[2], b[0], q, 2 * s[1], 2 * s[2], s[0]), flush=True)
print("frames that beat the shuffles: %d of %d; half-size copy gives the same centre within 6 blocks: %d" % (hit, n, same))
