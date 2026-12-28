"""The graphics-card version of scan() against the first one, on two series, forwards and backwards.   TURNED_GPU unset; run with a Python that has torch and CUDA, -B, > gpu_check.txt"""
import sys, time; sys.path.insert(0, "analysis/turned-shapes"); from common import *
import common
for s, step, back in (("series/slim-%d", 1, 0), ("series/slim-%d", 1, 1), ("series/locus-%d", 6, 0), ("series/locus-%d", 6, 1)):
    T = np.concatenate([raw(s % k)[::step] for k in range(4)]); X = [np.ascontiguousarray(T[:, k], np.float32) for k in range(3)]; X = [np.ascontiguousarray(x[::-1]) for x in X] if back else X; w = len(T) // 32; r = np.random.default_rng(0); i, j = r.integers(0, w, (2, 250)); a = np.linalg.norm(T[w + i] - T[w + j], axis=1); os.environ.pop("TURNED_GPU", None); t = time.time(); u = scan(X, i, j, a, len(T) - w); t1 = time.time(); os.environ["TURNED_GPU"] = "1"; v = scan(X, i, j, a, len(T) - w); t2 = time.time()
    print(s[7:-3], "backwards" if back else "forwards", len(u), "lags; best lag", int(u.argmax()), int(v.argmax()), "score %.4f %.4f; largest difference anywhere %.6f; seconds %.1f and %.1f" % (u.max(), v.max(), np.abs(u - v).max(), t1 - t, t2 - t1), flush=True)
