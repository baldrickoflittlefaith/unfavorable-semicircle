"""LOYAL's quarters blurred, with controls; loyal-blurred.png.   nice PY -B analysis/sharpened/loyal_blur.py FOLDERS_WITH_PHOTOGRAPHS"""
from patterns import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
v = real()["LOYAL"][0].reshape(-1, 3); v = np.r_[v[2:], v[:2]].reshape(256, 256, 3); g = lambda c: np.repeat(c[..., None], 3, 2); bl = lambda a: each(a, lambda c: gf(c, 2)); TR, BR = v[:128, 128:], v[128:, 128:]
a, b = bl(TR).mean(2)[4:-4, 4:-4], bl(BR).mean(2)[4:-4, 4:-4]; r = lambda x, y: np.corrcoef(x.ravel(), y.ravel())[0, 1]; m = [r(a, np.roll(b, k, 0)) for k in range(16, 105)]
print("blurred top right and bottom right: same place %.3f, rows moved by 16 to 104: highest %.3f, spread %.3f" % (r(a, b), max(m), np.std(m)))
c = dict(sources(128)[::3])["astronaut"]; s = un(c, 2, 1, 10); st = lambda x: np.clip((x - np.percentile(x, 1)) / (np.percentile(x, 99) - np.percentile(x, 1)), 0, 1)
print("control: likeness with the source: sharpened %.3f, blurred %.3f" % (r(s, c), r(gf(s, 2), c)))
P = [("LOYAL, top right", TR / 255), ("blurred", st(bl(TR))), ("LOYAL, bottom right", BR / 255), ("blurred", st(bl(BR))), ("Top right, rows in random order", (q := np.random.default_rng(1).permutation(TR, axis=0)) / 255), ("blurred", st(bl(q))), ("Our photograph, sharpened 10 times", g(s) / 255), ("blurred", st(bl(g(s))))]
f, A = plt.subplots(2, 5, figsize=(16, 6.9), facecolor="#0c0c0c")
for x, (t, p) in zip([A[0, 0], A[0, 1], A[1, 0], A[1, 1], A[0, 2], A[0, 3], A[1, 2], A[1, 3]], P): x.imshow(p, interpolation="nearest"); x.set_title(t, color="#dddddd", fontsize=11)
A[1, 4].imshow(g(c) / 255); A[1, 4].set_title("its source", color="#dddddd", fontsize=11)
for x in A.ravel(): x.axis("off")
f.tight_layout(pad=1); f.savefig("analysis/sharpened/loyal-blurred.png", dpi=110, facecolor="#0c0c0c", metadata={"Software": None})
