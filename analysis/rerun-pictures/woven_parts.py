"The separated pictures of JALVINSACH, FOND, GOLDEN and HARVEST. Run from the project folder. Each: whole lattice, places that belong to the part, how to close it up."
import numpy as np
z = np.load("analysis/shared-sources/set.npz")
def lattice():
    "name: (array h x w x 3, mask h x w). Raw frame colours for the video parts, the 2022 picture for GOLDEN, as in analysis/dithering/load.py"
    import sys; sys.path.insert(0, "analysis/dithering"); from load import P, J, H7
    Q = {}; y = np.arange(496)[:, None]; j = J[4:]; b = np.broadcast_to
    Q["JALVINSACH even rows"] = (j, b(y % 2 == 0, (496, 500))); Q["JALVINSACH odd rows"] = (j, b(y % 2 == 1, (496, 500)))
    s, F = fond(); Q["FOND bands"] = (F, b(s, (228, 200))); Q["FOND lines"] = (F, b(~s, (228, 200)))
    for k in ("GOLDEN TL", "GOLDEN TR", "GOLDEN strip"):
        a = P[k]; y0 = 676 if "strip" in k else 0; x0 = 386 if "TR" in k else 0; yy, xx = np.mgrid[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]; Q[k + ", first"] = (a, ~((yy % 2 == 1) & (xx % 2 == 1)))
    a = H7[2:320, 0:372]; yy, xx = np.mgrid[2:320, 0:372]; Q["HARVEST TL, first"] = (a, ~((yy % 2 == 1) & (xx % 2 == 1)))
    return Q
def fond():
    "split of the columns exactly as in analysis/shared-sources/build.py; colours from there too"
    A, B = z["FOND bands"], z["FOND lines"]; import re, sys
    S = "viewer/composites/series/"; r = lambda n: np.fromfile(n, np.uint8).reshape(-1, 3).astype(np.float32)
    def first(a, f, n):
        d = np.abs(np.diff(a, axis=0)).max(1) > 6; best = None
        for ph in np.arange(0, 1, 1 / 60):
            s = np.floor(np.arange(len(a)) * f / 30 + ph + 1e-9).astype(int); w = d[np.diff(s) == 0].mean()
            if best is None or w < best[0]: best = (w, s - s[0])
        s = best[1]; m = s[-1] + 1; c = np.bincount(s, minlength=m); return np.stack([np.bincount(s, a[:, k], m) / c for k in range(3)], 1)[:n].astype(np.float32)
    F = np.concatenate([first(r(S + f"fond-{i}.rgb"), 4, 5700) for i in range(8)]).reshape(228, 200, 3); f = F[30:220] - F[30:220].mean(0); band = np.median(f, 1)
    s = np.array([np.corrcoef(f[:, x].ravel(), band.ravel())[0, 1] for x in range(200)]) > .5
    F = np.round(F).astype(np.int16); assert (F[:, s] == A).all() and (F[:, ~s] == B).all(); return s, F.astype(np.uint8)
def close(a, m):
    ys = np.flatnonzero(m.any(1)); xs = np.flatnonzero(m.any(0)); return a[np.ix_(ys, xs)], m[np.ix_(ys, xs)]
