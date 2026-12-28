"""The dim rectangle in GOLDEN's top right panel (even rows 0-102, odd columns 643-767): does it hold DUAL's colours, and from where?
   nice python3 -B analysis/golden-page/rectangle.py > analysis/golden-page/rectangle.txt      (numpy, Pillow; about a minute)
DUAL's picture = every second frame of its ten videos joined, 769 to a row, as in analysis/dual-lock/check/golden_dual_slides.py.
Fitted on rows 0-50 (every row shift, every column shift, flipped or not, steps of 1 and 2), scored on rows 52-102."""
import numpy as np
from PIL import Image
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(float)
V = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3).astype(float)
d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]); N = 769 * 769; D = d[np.minimum(np.arange(N) * 2 + 1, len(d) - 1)].reshape(769, 769, 3).astype(float)
for i in (0, 1): print("rows", ("even", "odd")[i], "| share lit at even, odd columns in rows 0-103, columns 643-768:", [round(float((P[i:104:2, 643 + (j == 0):769:2].max(2) > 20).mean()), 3) for j in (0, 1)])
rows = np.arange(0, 104, 2); cols = np.arange(643, 769, 2); A = P[rows][:, cols]; top, low = A[:26], A[26:]; k = np.arange(len(cols)); r = []
for sr in (1, 2):
    for sc in (1, 2):
        for flip in (0, 1):
            j = k * sc; j = j[::-1] if flip else j
            for t in range(0, 769 - 51 * sr):
                for c in range(0, 769 - j.max()): r.append((np.abs(D[t + np.arange(26) * sr][:, c + j] - top).mean(), sr, sc, flip, t, c))
r.sort(); print("places tried", len(r), "| mean difference in levels, middle of all places %.1f" % np.median([q[0] for q in r]))
print("best on the upper half, and the same place on the lower half (row step, column step, flipped, first row, first column):")
for q in r[:5]: _, sr, sc, f, t, c = q; j = k * sc; j = j[::-1] if f else j; e = np.abs(D[t + (26 + np.arange(26)) * sr][:, c + j] - low); print("  %.2f %s | lower half %.2f, within 6 levels %.3f" % (q[0], q[1:], e.mean(), (e.max(2) <= 6).mean()))
