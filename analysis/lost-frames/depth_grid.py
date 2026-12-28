"""L2, a check: how does the joined copy of DEPTH hold the clips? Shrunk from 128 x 128 or cut out, on what share of the strong dots does a neighbour stand as strong?  PYTHON -B analysis/lost-frames/depth_grid.py"""
from lib import *
f = glob.glob("one-offs/twitter/depth-joined/*full*")[0]
for vf in ("scale=50:50:flags=area", "crop=50:50:38:38"):
    v = np.concatenate(list(pieces(f, 100, 3000, vf=vf + ",select='not(mod(n\\,15))'"))); g = grey(v); d = np.abs(g - np.median(g, (1, 2), keepdims=True)); r = []
    for x in d:
        for i in np.argsort(-x.ravel())[:3]:
            y0, x0 = divmod(int(i), 50)
            if 0 < y0 < 49 and 0 < x0 < 49 and x[y0, x0] > 40: r.append(max(x[y0 - 1, x0], x[y0 + 1, x0], x[y0, x0 - 1], x[y0, x0 + 1]) / x[y0, x0])
    print(f"{vf}: {len(v)} frames, {len(r)} strong dots; strongest neighbour as a share of the dot, middle {np.median(r):.2f}")
