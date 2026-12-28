"""Separate check: do six frames of LOCUS hold one colour or the corners of a small square?   python lead_check.py
Frames i and j of a group differ by d. If the difference is real, it is the same in every copy of the piece, so the
average of d(copy a) . d(copy b) over all groups is its squared length; errors made in each video average to nothing.
Held colour with a slow video: the difference grows with the distance in time, and 1-6 is the largest.
Square sent as 1 2 3 3 4 1: 3-4 and 1-6 vanish, and 1-3 and 2-5 (the diagonals) are the largest. Exclusive predictions."""
import numpy as np, itertools
raw = lambda n: np.fromfile(f"viewer/composites/series/locus-{n}.rgb", np.uint8).reshape(-1, 3).astype(np.float32)
def copy(k): return np.concatenate([(lambda x: x[1:1 + 6 * 131025] if len(x) > 786150 else np.pad(x[1:], ((0, 1 + 6 * 131025 - len(x)), (0, 0)), mode="edge"))(raw(2 * k + e)) for e in (0, 1)]).reshape(-1, 6, 3)
first = copy(0); ok0 = first.min(1).max(1) > 60; X = first.mean(1); hands = {"same hand": [], "mirrored": []}; diffs = {}
P = list(itertools.combinations(range(6), 2)); D0 = {p: first[:, p[0]] - first[:, p[1]] for p in P}; del first
for k in range(1, 8):
    c = copy(k); Y = c.mean(1); ok = ok0 & (c.min(1).max(1) > 60); use = ok.copy()
    for _ in range(4):
        a, b = X[use], Y[use]; u, s, vt = np.linalg.svd((b - b.mean(0)).T @ (a - a.mean(0))); R = u @ vt; e = np.linalg.norm((Y - b.mean(0)) @ R + a.mean(0) - X, axis=1); use = ok & (e < np.percentile(e[ok], 85))
    h = "mirrored" if np.linalg.det(R) < 0 else "same hand"; row = [float(np.mean(np.sum(D0[p][use] * ((c[:, p[0]] - c[:, p[1]])[use] @ R), 1))) for p in P]; hands[h].append(row)
    print("copy", k + 1, h, "miss %.2f" % np.median(e[use]), "groups", int(use.sum()))
print("average product with copy 1, square levels, by places"); print(" " * 10 + " ".join("%6d-%d" % (i + 1, j + 1) for i, j in P))
for h, r in hands.items(): print(h.ljust(10) + " ".join("%8.3f" % v for v in np.mean(r, 0)))
