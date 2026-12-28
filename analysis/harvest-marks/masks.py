"""python masks.py : check 4h. Is H a mask in any other saved colour file?"""
import sys, glob, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
r = np.random.default_rng(13); T = np.stack([H] + [shufB(H, r) for _ in range(20)]).astype(np.float32); T = np.concatenate([T, T[:, ::-1]]); N = 1 << 17; C = np.conj(np.fft.rfft(T, N)); O = np.conj(np.fft.rfft(np.ones(700), N)); p = H.mean(); R = []
for f in sorted(glob.glob("viewer/composites/**/*.rgb", recursive=True)):
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3)
    if "harvest" in f: c = np.delete(c.reshape(700, 750, 3), np.arange(8, 750, 15), 1)[1:699].reshape(-1, 3)
    if len(c) < 700: continue
    m = c.mean(1, dtype=np.float32); b = np.zeros(42)
    for t in (12, 128):
        x = (m > t).astype(np.float32)
        for i in range(0, len(x) - 699, N - 700):
            s = x[i:i + N - 1]
            if len(s) < 700: continue
            F = np.fft.rfft(s, N); k = np.fft.irfft(F * O, N)[:len(s) - 699].round(); ok = (k >= 20) & (k <= 560)
            if not ok.any(): continue
            d = np.sqrt(np.maximum(k, 1) * p * (1 - p))
            for a in range(0, 42, 14): b[a:a + 14] = np.maximum(b[a:a + 14], np.abs((np.fft.irfft(F * C[a:a + 14], N)[:, :len(s) - 699] - k * p) / d * ok).max(1))
    R.append((max(b[0], b[21]), max(b[1:21].max(), b[22:].max()), f.split("composites/")[1]))
R.sort(reverse=True); print(len(R), "files. Highest units for H (H, highest of 20 shuffles in that file):", [(round(float(a), 1), round(float(b), 1), f) for a, b, f in R[:6]]); print("highest of any shuffle in any file: %.1f" % max(q[1] for q in R)); print("files where H beats all its 20 shuffles: %d of %d (chance: about %d)" % (sum(a > b for a, b, _ in R), len(R), round(len(R) / 21)))
