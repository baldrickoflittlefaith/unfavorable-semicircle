"""Do the colours of a video return in a fixed pattern of six, as the corners of a four-sided face cut into two triangles do (1, 2, 3, 3, 4, 1)?
From the project folder: nice python3 -B analysis/3d-page/return_test.py > analysis/3d-page/return_test.txt

Fixed on 23 December 2026, before the first run. Groups of six colours in a row, begun at each of the six possible places. For each start:
    ratio = mean distance of the pairs 3-4 and 1-6, divided by the mean distance of the pairs 1-2, 2-3, 4-5 and 5-6.
The score of a video was at first the lowest of the six ratios. 0: the pairs are equal, as in a list of two triangles a face. 1: they are no nearer than other neighbours, as when one colour is held or at random.
Above 1: colours that drift. Expected: well under 1 for CULLET, POINT and STEM's first seven squares, higher for STEM's rest and LOCUS (squares about as small as the noise), about 1 or more for pictures.
CHANGED AFTER THE FIRST RUN (kept in return_test-first.txt). Eight ordinary videos scored 0.48 to 0.62 (AZO 0 to 4, CFO, RUN, NODE and others) because ONE of the two pairs was equal: a video of 25 frames a second saved at 30 repeats
one frame in six, which halves the average of the two pairs. A return needs BOTH pairs. The score is therefore now the larger of the two ratios, 3-4 and 1-6 each divided by the other neighbours, at the best start.
Both ratios are printed. The groups, the starts and the videos are unchanged.
Not expected to show: BREADTH (some corners left out), FEND, DIAGONAL, SLIM (three corners a face), DUAL (each point twice, triangles).
Every colour list of viewer/composites one-offs and series with 6,000 frames or more is measured. Frames whose three numbers are all under 25 are kept in place but their groups are left out."""
import glob, os, sys
import numpy as np
from PIL import Image

def score(P):
    P = P.reshape(-1, 3).astype(np.int16); out = []
    for s in range(6):
        g = P[s:s + (len(P) - s) // 6 * 6].reshape(-1, 6, 3); g = g[(g.max(2) >= 25).all(1)]
        if len(g) < 200: return None
        d = lambda a, b: np.linalg.norm((g[:, a] - g[:, b]).astype(np.float32), axis=1).mean()
        n = (d(0, 1) + d(1, 2) + d(3, 4) + d(4, 5)) / 4; out.append((d(2, 3) / n, d(0, 5) / n) if n > 0 else (np.nan, np.nan))
    return np.array(out)

rows = []
for f in sorted(glob.glob("viewer/composites/one-offs/*.rgb") + glob.glob("viewer/composites/series/*.rgb")):
    if os.path.getsize(f) < 18000: continue
    P = np.fromfile(f, np.uint8, count=3 * 1200000); r = score(P[:len(P) // 3 * 3])
    if r is not None and np.isfinite(r).all(): rows.append((r.max(1).min(), f[len("viewer/composites/"):-4], r))
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8)
d = lambda g, a, b: np.linalg.norm(g[:, a] - g[:, b], axis=1).mean(); g = P[:126].reshape(7, 6, 3).astype(float); print("STEM, first seven squares: %.3f" % (max(d(g, 2, 3), d(g, 0, 5)) / ((d(g, 0, 1) + d(g, 1, 2) + d(g, 3, 4) + d(g, 4, 5)) / 4)))
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44]; A = T[:, :3].copy(); A[T[:, 3] == 0] = 0
r = score(A); print("POINT, 44 colours a number, from the community's picture: %.3f   (six starts: %s)" % (r.max(1).min(), " ".join("%.2f/%.2f" % tuple(v) for v in r)))
rows.sort(key=lambda t: t[0]); print(len(rows), "colour lists, lowest first: score, name, the two ratios (3-4 / 1-6) at each of the six starts")
for m, n, r in rows: print("%.3f  %-28s %s" % (m, n, " ".join("%.2f/%.2f" % tuple(v) for v in r)))
