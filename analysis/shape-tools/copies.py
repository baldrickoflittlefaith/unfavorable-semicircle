"""The movements that lay a repeated shape on its first copy, for "Average the copies" in the 3D viewer.   nice python -B analysis/shape-tools/copies.py
Input: the average colour of every frame (viewer/composites). Which videos repeat, and by how many frames, comes from earlier work:
analysis/turned-shapes/slim_check.txt (SLIM 3 is SLIM 0, 5,850 frames later) and analysis/stem-size/stem.txt (STEM comes round after 49,032 groups of 6 frames).
Each movement (turn or mirror, then shift; no stretching) is fitted on alternate blocks of 1,000 frames and scored on the other blocks: root mean square difference per
colour, in levels of 0 to 255, and the correlation, both against the same after the second list is moved on by 10,000 frames. Written to copies.json, which viewer/clouds.py reads."""
import json
import numpy as np
raw = lambda k: np.fromfile(f"viewer/composites/{k}.rgb", np.uint8).reshape(-1, 3).astype(float)
def fit(a, b):
    p, q = a.mean(0), b.mean(0); u, _, vt = np.linalg.svd((b - q).T @ (a - p)); R = u @ vt; return R, p - q @ R
def score(a, b, R, t):
    c = b @ R + t; return np.sqrt(((c - a) ** 2).mean()), np.corrcoef(c.ravel() - np.tile(c.mean(0), len(c)), a.ravel() - np.tile(a.mean(0), len(a)))[0, 1]
JOBS = [("series/slim-0", "series/slim-3", 5850), ("series/slim-3", "series/slim-0", -5850)]
S = 49032 * 6
JOBS += [("one-offs/stem", "one-offs/stem", k * S) for k in (1, 2, 3)]
JOBS += [(f"series/locus-{p}", f"series/locus-{2 * c + p}", 0) for p in (0, 1) for c in range(1, 8)]
out = {}
for one, two, lag in JOBS:
    A, B = raw(one), raw(two); start = max(0, -lag); m = min(len(A), len(B) - lag, S if "stem" in one else 1 << 40) - start; a, b = A[start:start + m], B[start + lag:start + lag + m]
    use = (a.sum(1) > 6) & (b.sum(1) > 6); odd = np.arange(m) // 1000 % 2 == 1; i, j = use & odd, use & ~odd   # black stretches in LOCUS are gaps
    if "stem" in one: i &= np.arange(m) >= 42; j &= np.arange(m) >= 42      # the seven large squares at the start are not part of the shape
    R, t = fit(a[i], b[i]); e, r = score(a[j], b[j], R, t); d = np.roll(b, 10000, 0); Rn, tn = fit(a[i], d[i]); en, rn = score(a[j], d[j], Rn, tn)
    print(f"{one} with {two}, {lag:+} frames: {m:,} shared; difference {e:.2f} levels, correlation {r:.3f}; moved on by 10,000 frames {en:.2f} and {rn:.3f}; {'mirror' if np.linalg.det(R) < 0 else 'turn'}")
    if r < .5: print("  not used"); continue
    R, t = fit(a[use], b[use]); out.setdefault(one, []).append(dict(key=two, lag=lag, first=start, n=m, turn=[round(float(v), 6) for v in R.T.ravel()], shift=[round(float(v), 3) for v in t]))
json.dump(out, open("analysis/shape-tools/copies.json", "w"), separators=(",", ":"))
