"""loyal-sharpened.png.   nice PY -B analysis/sharpened/figure.py FOLDERS_WITH_PHOTOGRAPHS"""
from patterns import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
v = real()["LOYAL"][0].reshape(-1, 3); v = np.r_[v[2:], v[:2]].reshape(256, 256, 3); S = dict(sources(128)[::3]); g = lambda c: np.repeat(c[..., None], 3, 2); c = S["astronaut"]
P = [("LOYAL, top right quarter", v[:128, 128:]), ("LOYAL, bottom right quarter", v[128:, 128:]), ("LOYAL, top right, rows in random order", np.random.default_rng(1).permutation(v[:128, 128:], axis=0)),
     ("Our test photograph, untouched", g(c)), ("The same, unsharp mask, 10 passes", g(un(c, 2, 1, 10))), ("The same, 3 × 3 filter (9, −1), 10 passes", g(one(c, I3 + o8, 10)))]
f, A = plt.subplots(2, 3, figsize=(12, 8.6), facecolor="#0c0c0c")
for a, (t, p) in zip(A.ravel(), P): a.imshow(p.astype(np.uint8), interpolation="nearest"); a.set_title(t, color="#dddddd", fontsize=11); a.axis("off")
f.tight_layout(pad=1.2); f.savefig("analysis/sharpened/loyal-sharpened.png", dpi=128, facecolor="#0c0c0c", metadata={"Software": None})
