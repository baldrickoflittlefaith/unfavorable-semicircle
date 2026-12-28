"""Can the slanted lines be foretold from the other rows, and taken out?  CHECKS.txt, part 3.   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/remove.py > analysis/brother-layers/remove.txt"""
import sys, numpy as np
from PIL import Image
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture
from pairs import box
I = picture(); ROW = np.arange(512); BLOCK = ROW // 32 % 2
def along(V, w, s, m):
    """mean over the rows up to m above and below, on a path moving s pixels to the left in one row; rows with w = 0 are not used"""
    a = np.zeros_like(V); n = np.zeros_like(V); W = np.repeat(w[:, None], 512, 1)
    for k in range(-m, m + 1):
        if k: d = -int(np.rint(s * k)); a += np.roll(V * W, (-k, -d), (0, 1)); n += np.roll(W, (-k, -d), (0, 1))
    return a / np.maximum(n, 1e-9)
def square(V, w, m): W = np.repeat(w[:, None], 512, 1); return box(V * W, 2 * m + 1) / np.maximum(box(W, 2 * m + 1), 1e-9)
def solve(cols, y): X = np.stack([np.ones(len(y))] + cols, 1); return np.linalg.lstsq(X, y, rcond=None)[0]
def use(b, cols): return b[0] + sum(c * x for c, x in zip(b[1:], cols))
def gain(V, s, m, out=1):
    """share of the squared error on left-out rows saved by the path, learned on even blocks, judged on odd ones, and the other way round"""
    w = (ROW % 3 != out).astype(float); Q = square(V, w, m); L = along(V, w, s, m) - Q; o = ROW % 3 == out; r = []
    for t in (0, 1): tr, te = o & (BLOCK == t), o & (BLOCK != t); y = V[te].ravel(); a = solve([Q[tr].ravel()], V[tr].ravel()); b = solve([Q[tr].ravel(), L[tr].ravel()], V[tr].ravel()); r.append(1 - ((y - use(b, [Q[te].ravel(), L[te].ravel()])) ** 2).sum() / ((y - use(a, [Q[te].ravel()])) ** 2).sum())
    return r
if __name__ == "__main__":
    print("Share of the squared error on left-out rows that the path saves, beyond the mean of the square around the pixel. Learned on even blocks of 32 rows, judged on odd ones | the other way round"); G = {}
    for j, n in enumerate(("red", "green", "blue")):
        V = I[..., j].astype(float)
        for m in (2, 4, 8, 16):
            z = {s: gain(V, s, m) for s in (-2, -1.5, -1.25, -1, -.75, -.5, 0, .5, .75, 1, 1.25, 1.5, 2)}; G[j, m] = z; print(f"  {n:5} m {m:2}:", "  ".join(f"{s:+g}: {a:.3f}|{b:.3f}" for s, (a, b) in z.items()))
    out = {}
    for sg, nm in ((1, '"/"'), (-1, '"\\"')):
        P = np.zeros((512, 512, 3)); ok = []
        for j in range(3):
            V = I[..., j].astype(float); m = max((2, 4, 8, 16), key=lambda q: G[j, q][sg][1]); a = G[j, m][sg][0]; rival = max(G[j, m][s][0] for s in (-2, -1.5, -1.25, -.75, -.5, .5, .75, 1.25, 1.5, 2)); ok.append(a >= .05 and a > rival); print(f"{nm} channel {j}: m {m} chosen on even blocks; saved on odd blocks {a:.3f}, best other lean {rival:.3f}, useful: {ok[-1]}")
            for f in range(3):
                w = (ROW % 3 != f).astype(float); Q = square(V, w, m); L = along(V, w, sg, m) - Q; o = ROW % 3 == f; b = solve([Q[o].ravel(), L[o].ravel()], V[o].ravel()); P[o, :, j] = b[2] * np.maximum(L[o], 0)
        out[sg] = (P, all(ok))
    save = lambda a, n: Image.fromarray(np.clip(a * 1.6, 0, 255).astype(np.uint8)).save("analysis/brother-layers/" + n)
    for sg, n in ((1, "lines-down-left"), (-1, "lines-down-right")):
        P, ok = out[sg]
        if ok: save(np.minimum(P, I), n + ".png"); save(np.maximum(I - P, 0), "without-" + n + ".png"); print("saved", n, "share of the brightness taken out: %.3f" % (np.minimum(P, I).sum() / I.sum()))
