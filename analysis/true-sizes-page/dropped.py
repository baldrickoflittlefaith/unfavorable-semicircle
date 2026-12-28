"""Finds the speed and the row width of videos that DROPPED pixels, without assuming that the picture is a square.
Suppose the maker showed F pixels a second and a row is W pixels. Then saved frame t shows pixel floor(t x F / 30 + start). Two frames whose pixels are
exactly W apart are one above the other. Only the right F puts every such pair exactly one above the other; at a wrong one many pairs are a pixel off to
the side, and look less alike. Every speed from 30.25 to 66 in steps of 0.25 is tried, with every whole W that keeps the row as long as it is in the
video, and 20 starts. An error of 0.001 in the speed would smear a long video, so speeds between the steps are not covered. As a check on luck, the same
number of speeds that are not on the steps is tried too.
Score: link between the two frames' colours (1 = same, 0 = no link), averaged over red, green and blue. In a series every video starts afresh.
Tries that leave under a quarter of the frames with a partner are skipped.
Run from the project folder: nice python3 -I analysis/true-sizes-page/dropped.py > analysis/true-sizes-page/dropped.txt"""
import glob, re, sys, numpy as np
C = "viewer/composites/"; key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
def score(vs, F, W, ph):
    A, B = [], []
    for x in vs:
        i = np.floor(np.arange(len(x)) * F / 30 + ph + 1e-9).astype(int); t = np.searchsorted(i, i + W); ok = t < len(i); ok[ok] = i[t[ok]] == i[ok] + W
        A.append(x[ok]); B.append(x[t[ok]])
    if sum(map(len, A)) < sum(map(len, vs)) / 4: return -1.
    a, b = np.concatenate(A), np.concatenate(B); a = a - a.mean(0); b = b - b.mean(0)
    return float(((a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0))).mean())
def sweep(vs, speeds, lo, hi):
    out = []
    for F in speeds:
        for W in range(int(np.ceil(lo * F / 30)), int(hi * F / 30) + 1):
            out.append(max((score(vs, F, W, ph), W, float(F), ph) for ph in np.arange(0, 1, .05)))
    return sorted(out, reverse=True)
J = [("LOCK", "one-offs/lock.rgb", 197.0, 197.8), ("RELOCK", "one-offs/relock.rgb", 197.0, 197.8), ("BRILL 49999", "one-offs/brill-49999-long.rgb", 789.1, 789.9), ("BRINE", "brine/*.rgb", 540.2, 541.1), ("CLEAN", "series/clean-*.rgb", 495.0, 496.1)]
for name, pat, lo, hi in J:
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    vs = [np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32) for p in sorted(glob.glob(C + pat), key=key)]
    if name == "CLEAN": vs = vs[:4]
    g = np.arange(30.25, 66.01, .25); r = sweep(vs, g, lo, hi); q = sweep(vs, g + np.random.default_rng(1).uniform(.02, .23, len(g)), lo, hi)
    print(f"{name}: {sum(map(len, vs))} frames, {len(r)} pairs of speed and width, rows of {lo} to {hi} frames")
    for s, W, F, ph in r[:6]: print(f"   speed {F:.2f}  width {W}  start {ph:.2f}  score {s:.4f}")
    print(f"   middle score {np.median([b[0] for b in r]):.4f}. Speeds off the steps: best {q[0][0]:.4f} ({q[0][2]:.3f}, width {q[0][1]}), of {len(q)}", flush=True)
