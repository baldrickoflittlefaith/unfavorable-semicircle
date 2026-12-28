"""The lead's own check on FORM 2's pictures. If they are slices of 128 x 128 dots with 8 samples to a dot, brightness (the size of the wave, averaged over each dot) must be alike one row (1,024 samples) and one slice (131,072) later,
and not at other distances. The same for 64 x 64 (512 and 32,768). Then draw slices side by side with nothing shifted or enhanced.  python3 -B lead_check.py FORM2.npy OUT.png"""
import sys, numpy as np
from PIL import Image
x = np.load(sys.argv[1], mmap_mode="r")[0]; print(x.shape, x.dtype); R = 44100
def seg(a, b): return np.asarray(x[int(a * R):int(b * R)], float)
def r(u, v): u = u - u.mean(); v = v - v.mean(); return float(u @ v / np.sqrt((u @ u) * (v @ v) + 1e-12))
for name, a, b, w, n in (("large", 494, 628, 1024, 128), ("small", 460, 493, 512, 64)):
    s = seg(a, b); m = len(s) // 8 * 8; hyp = s[:m].reshape(-1, 8); d = hyp.mean(1); W = w // 8
    row = {k: r(d[:-k], d[k:]) for k in range(W // 2, W * 2 + 1)}; best = sorted(row, key=row.get, reverse=True)[:3]
    print(name, "one row later (%d dots): %.2f; best distances" % (W, row[W]), [(k, round(row[k], 2)) for k in best], "typical %.2f" % np.median(np.abs(list(row.values()))))
    e = np.abs(np.diff(s[:m // w * w].reshape(-1, w), axis=1)).mean(1); L = {k: r(e[:-k], e[k:]) for k in range(n // 2, n * 3)}; best = sorted(L, key=L.get, reverse=True)[:4]   # one number per row: how busy it is
    print(name, "slice height, from how busy each row is: best", [(k, round(L[k], 2)) for k in best])
s = seg(494, 628)[: 1024 * 128 * 44].reshape(44, 128, 128, 8).mean(3); lo, hi = np.percentile(s, (2, 98)); g = np.clip((s - lo) / (hi - lo) * 255, 0, 255).astype(np.uint8)
im = np.full((4 * 130, 11 * 130), 128, np.uint8)
for i in range(44): q, c = divmod(i, 11); im[q * 130:q * 130 + 128, c * 130:c * 130 + 128] = g[i]
Image.fromarray(im).save(sys.argv[2])
