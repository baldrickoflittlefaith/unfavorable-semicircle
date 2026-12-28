"""python elsewhere.py : check 4c. Is H a stretch of another saved colour file?"""
import sys, glob, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
rng = np.random.default_rng(8); T = np.stack([H] + [shufB(H, rng) for _ in range(20)]) * 2. - 1; T = np.concatenate([T, T[:, ::-1]]); R = []; n = 0
for f in sorted(glob.glob("viewer/composites/**/*.rgb", recursive=True)):
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3)
    if "harvest" in f:                                   # row 1 and row 700 themselves left out, repeats taken out
        c = np.delete(c.reshape(700, 750, 3), np.arange(8, 750, 15), 1)[1:699].reshape(-1, 3)
    if len(c) < 700: continue
    n += 1; m = c.mean(1)
    for t in (128, 12):
        x = np.where(m > t, 1., -1.)
        for i in range(0, len(x) - 699, 60000):
            s = x[i:i + 60699]; N = 1 << 16; q = np.abs(np.fft.irfft(np.fft.rfft(s, N) * np.conj(np.fft.rfft(T, N)), N)[:, :len(s) - 699]).max(1) / 1400 + .5; R.append((q[[0, 21]].max(), np.maximum(q[1:21], q[22:]), f.split("composites/")[1], t))
b = max(R, key=lambda r: r[0]); print(n, "files with 700 frames or more; H: best agreement %.3f in %s | 20 shuffles B, best each: middle %.3f, highest %.3f" % (b[0], b[2], np.median(np.max([r[1] for r in R], 0)), np.max([r[1] for r in R])))
