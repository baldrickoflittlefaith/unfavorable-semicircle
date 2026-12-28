"""FEND: the rhythm of three after the charts, and the likeness of chart 3 and the second list. The first two frames of each video are left out.
python3 -B analysis/fend-page/cites/groups.py     from the project folder. Needs numpy. Input: viewer/composites/series/fend-0.rgb to fend-19.rgb, one average colour for each saved frame."""
import numpy as np
x = np.concatenate([np.fromfile(f"viewer/composites/series/fend-{i}.rgb", np.uint8).reshape(-1, 3)[2:] for i in range(20)]).astype(float)
print("entries of the joined list:", len(x))
END = 3 * 99 * 99 * 3   # frames of the three charts
d = np.abs(np.diff(x, axis=0)).max(1); i = np.flatnonzero(d[END:] > 6) + END + 1
print("changes over 6 levels after the charts:", len(i), "| by their place in a rhythm of three:", np.bincount(i % 3, minlength=3).tolist())
chart3 = x[END - 29403:END].reshape(99, 99, 3, 3).mean(2); Q = x[END:END + (len(x) - END) // 3 * 3].reshape(-1, 3, 3).mean(1)
print("squares of the second list:", len(Q))
across, down = np.linspace(2, 253, 99).round(), np.linspace(1, 253, 99).round(); M = np.full((99, 99), np.nan)
R = Q.round()   # places are compared as whole levels
for r in range(99):
    n = np.abs(R[:, 1] - down[r]) <= 1; row, blue = R[n, 0], Q[n, 2]
    for c in range(99):
        near = blue[np.abs(row - across[c]) <= 1]
        if len(near): M[r, c] = near.mean()
o = ~np.isnan(M); a, b = chart3[:, :, 2][o], M[o]; g = np.random.default_rng(0)
print("squares of chart 3 reached: %d of 9801 | likeness of the two blues %.3f | shuffled, best of 200: %.3f" % (o.sum(), np.corrcoef(a, b)[0, 1], max(np.corrcoef(a, g.permutation(b))[0, 1] for _ in range(200))))
