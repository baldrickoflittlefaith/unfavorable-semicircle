"""Second program for the joins of test 6.   python -B check_join.py > check_join.txt"""
import subprocess, numpy as np, scipy.signal as ss
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "stabilitory-newing-BROTHER"; S = 8000; V = [0, 1, 2, 4, 5, 13, 15, 16, 32, 45, 48]; b = ss.butter(6, [500, 2300], "band", fs=S, output="sos"); A = {}
for v in V: r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(P.glob("⊕ BROTHER %d-*" % v))), "-map", "0:a:0", "-ar", str(S), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout; A[v] = ss.sosfiltfilt(b, np.frombuffer(r, "<f4").reshape(-1, 2).T.astype(float))
H = 2 * S; C = 180 * S; nrm = lambda z: z / np.sqrt((z ** 2).mean() + 1e-12)
def lay(z, r):
    n = z.shape[1]; c = sum(ss.correlate(A[r][k], z[k], "valid", "fft") for k in (0, 1)); e = np.cumsum(np.pad((A[r] ** 2).sum(0), (1, 0))); return c / np.sqrt(np.maximum(e[n:] - e[:-n], 1e-4 * e[-1] / len(e) * n) * (z ** 2).sum())
def best(x, y, d=0):
    X, Y = nrm(A[x][:, C - H:C]), nrm(A[y][:, :H]); X, Y = (X[:, :H - d], Y) if d > 0 else (np.pad(X, ((0, 0), (0, -d))), Y); z = np.c_[X, Y]; o = (0,)
    for r in V:
        c = lay(z, r)
        if r == x: c[C - H - S:] = 0
        if r == y: c[:S] = 0
        i = int(c.argmax()); o = max(o, (float(c[i]), r, i, X.shape[1]))
    v, r, i, n = o; h = [sum((A[r][k, i + a:i + a + w.shape[1]] * w[k]).sum() for k in (0, 1)) / np.sqrt((A[r][:, i + a:i + a + w.shape[1]] ** 2).sum() * (w ** 2).sum()) for a, w in ((0, X), (n, Y))]; return v, r, i / S, h
for x, y in ((0, 48), (48, 2), (2, 5), (5, 4), (15, 45), (32, 16), (16, 13), (13, 1), (45, 0), (4, 15)):
    v, r, t, h = best(x, y); o = max((best(x, q)[0], q) for q in V if q not in (x, y)); s = max((best(x, y, k * S * d // 1000)[0], k * d) for d in (5, 10, 20, 40, 80) for k in (1, -1))
    print("%d then %d: clip %.3f in %d at %.2f s (halves %.3f, %.3f); best other follower %.3f (%d); best with a shifted cut %.3f (%+d ms)%s" % (x, y, v, r, t, *h, *o, *s, "  CONFIRMED" if min(h) >= .5 * v and v > o[0] and v > s[0] else "  not confirmed"), flush=True)
