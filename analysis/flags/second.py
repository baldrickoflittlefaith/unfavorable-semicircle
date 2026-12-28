"""Second route for T5's find: the fixed saturation of HARVEST's rectangle, from the community's picture of DEPTH's clips (another encoding), against windows of every list.
   nice python3 -B analysis/flags/second.py > analysis/flags/second.txt     (numpy, Pillow; about a minute)"""
import glob, numpy as np
from PIL import Image
a = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(float)
def tight(p):
    "spread of the lowest channel about its best straight line in the highest, robust (middle distance x 1.48), and the same for the MIDDLE channel; pixels with highest > 40"
    p = p.reshape(-1, 3); p = p[p.max(1) > 40]
    if len(p) < 500: return None
    s = np.sort(p, 1); A = np.c_[s[:, 2], np.ones(len(s))]; o = []
    for k in (0, 1): e = s[:, k] - A @ np.linalg.lstsq(A, s[:, k], rcond=None)[0]; o.append(1.48 * np.median(np.abs(e)))
    return o[0], o[1], np.linalg.lstsq(A, s[:, 0], rcond=None)[0]
R = a[39:138, 36:110]; R = R[R[..., 3] > 0][:, :3]; t = tight(R); print("DEPTH's rectangle: lowest channel %.2f levels from the line, middle channel %.1f; line %.3f x highest %+.1f" % (t[0], t[1], *t[2]))
rows = [tight(a[y:y + 1, 36:110][a[y:y + 1, 36:110][..., 3] > 0][:, :3].repeat(10, 0)) for y in range(39, 138)]
half = [tight(a[u][a[u][..., 3] > 0][:, :3]) for u in ((slice(39, 88), slice(36, 110)), (slice(88, 138), slice(36, 110)))]; print("upper and lower half, line:", ["%.3f x highest %+.1f, left over %.2f" % (*q[2], q[0]) for q in half])
rng = np.random.default_rng(11); n = 0
for name in ("dual", "locus", "breadth", "fend", "slim", "stem", "cullet", "point", "diagonal", "moth-0"):
    f = sorted(glob.glob(f"viewer/composites/series/{name}-*.rgb")) or glob.glob(f"viewer/composites/*/{name}.rgb"); d = np.concatenate([np.fromfile(q, np.uint8).reshape(-1, 3) for q in f]).astype(np.uint8); o = []
    for _ in range(1000):
        s = int(rng.integers(1, 5)); W = int(rng.integers(50, max(51, min(12000, (len(d) - 74 * s) // 99)))); i = int(rng.integers(0, len(d) - 98 * W - 73 * s)); q = tight(d[i + np.arange(99)[:, None] * W + np.arange(74) * s].astype(float))
        if q and q[1] >= 10: o.append(q[0])                                                   # windows whose middle channel does move, as HARVEST's does
    print("%-9s windows with a moving middle channel %4d | lowest channel off the line: least %s" % (name, len(o), "%.2f, middle %.1f" % (min(o), np.median(o)) if o else "-"))
