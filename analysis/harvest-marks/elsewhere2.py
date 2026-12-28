"""python elsewhere2.py : the best place of elsewhere.py again, with 1,000 shuffles over every file (at 128 only when that file has it), and the agreement by quarter."""
import sys, glob, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
rng = np.random.default_rng(9); T = (np.stack([H] + [shufB(H, rng) for _ in range(1000)]) * 2 - 1).astype(np.float32); N = 1 << 17
C = [np.conj(np.fft.rfft(t[None] if t.ndim == 1 else t, N)).astype(np.complex64) for t in np.array_split(T, 40)] + [np.conj(np.fft.rfft(t[:, ::-1], N)).astype(np.complex64) for t in np.array_split(T, 40)]
top = np.zeros(1001); tops = []
for f in sorted(glob.glob("viewer/composites/**/*.rgb", recursive=True)):
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3)
    if "harvest" in f: c = np.delete(c.reshape(700, 750, 3), np.arange(8, 750, 15), 1)[1:699].reshape(-1, 3)
    if len(c) < 700: continue
    m = c.mean(1, dtype=np.float32); fb = np.zeros(1001)
    for t in (128, 12):
        x = np.where(m > t, 1, -1).astype(np.float32)
        for i in range(0, len(x) - 699, N - 700):
            s = x[i:i + N - 1]
            if len(s) < 700 or (s[1:] != s[:-1]).mean() < .001: continue
            F = np.fft.rfft(s, N).astype(np.complex64)
            for d in (0, 40):
                q = np.concatenate([np.abs(np.fft.irfft(F * C[d + j], N)[:, :len(s) - 699]).max(1) for j in range(40)]) / 1400 + .5; fb = np.maximum(fb, q)
    top = np.maximum(top, fb); tops.append((float(fb[0]), f.split("composites/")[1], int((fb[1:] >= fb[0]).sum())))
tops.sort(reverse=True); print("best files for H (agreement, file, shuffles of 1,000 as high in that file):", tops[:6]); print("all files together: H %.3f | 1,000 shuffles B: middle %.3f, 99%% %.3f, highest %.3f, as high as H %d" % (top[0], np.median(top[1:]), np.percentile(top[1:], 99), top[1:].max(), (top[1:] >= top[0]).sum()))
c = np.fromfile("viewer/composites/" + tops[0][1], np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3); m = c.mean(1)
b = (0,)
for t in (128, 12):
    x = np.where(m > t, 1., -1.)
    for wn, h in (("as it is", H), ("backwards", H[::-1])):
        q = np.correlate(x, h * 2. - 1) / 1400 + .5
        for k in (q.argmax(), q.argmin()): b = max(b, (max(q[k], 1 - q[k]), wn, int(k), t, "swapped" if q[k] < .5 else ""))
x = m[b[2]:b[2] + 700] > b[3]; h = H[::-1] if b[1] == "backwards" else H; g = (x == (h > 0)) ^ (b[4] == "swapped"); print("place:", b, "| agreement by quarter", [round(float(a.mean()), 2) for a in np.array_split(g, 4)], "| lit share there %.2f, changes %d" % (x.mean(), (x[1:] != x[:-1]).sum()))
