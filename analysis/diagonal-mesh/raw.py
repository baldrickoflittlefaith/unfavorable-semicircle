"""LOOK at the frames themselves: colours in Y, U, V, spread inside a frame, packet sizes, share of unchanged frames by place in the group.   WORK=... PYTHON -B analysis/diagonal-mesh/raw.py"""
import os, numpy as np; W = os.environ["WORK"]; np.set_printoptions(precision=2, suppress=True, linewidth=200)
def med(n):
    v = np.memmap(f"{W}/{n}.yuv", np.uint8, "r").reshape(-1, 3750); return np.stack([np.concatenate([np.median(v[i:i + 4000, s:e], 1) for i in range(0, len(v), 4000)]) for s, e in ((0, 2500), (2500, 3125), (3125, 3750))], 1), v
pk = [l.split(",") for l in open(f"{W}/packets.csv") if l.strip()]; print("packets", len(pk), pk[:4]); size = np.array([int(next(x for x in p if x.isdigit())) for p in pk])
M, v = med("v"); print("packets against frames", len(size), len(M))
for a in (3000, 20000):
    print("frames from", a)
    for i in range(a, a + 36): q = v[i, :2500].astype(int); print(i, i % 3, M[i].astype(int), "pixels off the middle by 1, 2, 3, more:", [int((np.abs(q - M[i, 0]) == k).sum()) for k in (1, 2, 3)], int((np.abs(q - M[i, 0]) > 3).sum()))
for n in ("v", "v-QA", "v-T", "v-I"):
    X, _ = med(n); d = np.abs(np.diff(X, axis=0)).max(1); d = d[:len(d) // 3 * 3].reshape(-1, 3); print(n, "largest change of Y, U, V, steps A-B, B-C, C-next A: unchanged", (d == 0).mean(0), "1:", (d == 1).mean(0), "2:", (d == 2).mean(0), "3-4:", ((d > 2) & (d < 5)).mean(0), "5 or more:", (d > 4).mean(0)); e = np.diff(X, axis=0); print("    by channel, share unchanged", (e == 0).mean(0), "values used", [len(np.unique(X[:, k])) for k in range(3)])
if len(size) == len(M): print("packet size by place", [np.percentile(size[k::3], [10, 50, 90]).tolist() for k in range(3)])
