"""Separate code: do two rows of the dark bands that pass through the same red and green have the same blue there?"""
import os, itertools, collections, numpy as np
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")
v = np.fromfile(root + "/viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 50, 15, 3); v = np.delete(v, 8, axis=2).reshape(700, 700, 3)
at = collections.defaultdict(lambda: collections.defaultdict(list))
for y in range(629, 699):
    for r, g, b in v[y].tolist(): at[r, g][y].append(b)
x, y, d = [], [], []
for place, rows in at.items():
    for a, b in itertools.combinations(rows, 2):
        p, q = np.median(rows[a]), np.median(rows[b]); x += [p, q]; y += [q, p]; d.append(abs(p - q))
print(f"{len(at)} different places in red and green, {sum(len(r) > 1 for r in at.values())} of them in two or more rows, {len(d)} pairs; correlation {np.corrcoef(x, y)[0, 1]:.3f}; middle difference {np.median(d):.1f} levels; blue 5% to 95%: {np.percentile(v[629:699, :, 2], [5, 95])}")
