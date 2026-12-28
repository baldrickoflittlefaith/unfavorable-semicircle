"""tones.py > tones.txt : steady tones at the end of STRAND 0 and the beginning of STRAND 1."""
import numpy as np; from feat import *
rng = np.random.default_rng(1); FS = 16000
def lines(x, thr, lo=40, hi=2000):
    N = len(x); n = 1 << 19; S = np.abs(np.fft.rfft((x-x.mean())*np.hanning(N), n)); f = np.fft.rfftfreq(n, 1/FS); w = int(40/f[1]); k = np.flatnonzero((f > lo) & (f < hi)); g = np.array([np.median(S[max(0, i-w):i+w:max(1, w//200)]) for i in range(k[0], k[-1]+1, w//4)]); m = np.interp(np.arange(len(k)), np.arange(0, len(k), w//4)[:len(g)], g[:len(np.arange(0, len(k), w//4))]); r = S[k]/m; o = []; b = int(2*FS/N/f[1])
    while r.max() > thr and len(o) < 40: j = int(r.argmax()); o.append((float(f[k[j]]), float(r[j]), float(S[k[j]]/N*4))); r[max(0, j-b):j+b] = 0
    return sorted(o)
a = seven("STRAND 0")[:, 0]; b = seven("STRAND 1")[:, 0]; A = lines(a[int(38.05*FS):int(39.15*FS)], 6); B = lines(b[:int(1.1*FS)], 6); C = lines(b[:30*FS], 20)
print("STRAND 0, 38.05 to 39.15 s:", [(round(p, 2), round(q, 1)) for p, q, _ in A]); print("STRAND 1, 0 to 1.1 s:", [(round(p, 2), round(q, 1)) for p, q, _ in B]); print("STRAND 1, 0 to 30 s:", [(round(p, 2), round(q)) for p, q, _ in C])
fa = np.array([p for p, _, _ in A]); fc = np.array([p for p, _, _ in C]); hit = lambda x, t: int((np.abs(x[:, None]-fc[None]).min(1) < t).sum())
for t in (.3, 1.): print("lines of STRAND 0's end within %.1f Hz of one of STRAND 1's first 30 s: %d of %d; moved at random: %.2f on average, as many in %.3f" % (t, hit(fa, t), len(fa), np.mean(L := [hit(fa+rng.uniform(3, 60)*rng.choice((-1, 1)), t) for _ in range(500)]), np.mean(np.array(L) >= hit(fa, t))))
for k in SEV:
    x = seven(k)[:, 0]; best = []
    for s in range(0, len(x)//FS-1): 
        F = np.array([p for p, _, _ in lines(x[s*FS:int((s+1.1)*FS)], 6)]); best.append((int((np.abs(fa[:, None]-F[None]).min(1) < 1).sum()) if len(F) else 0, s))
    print(k, "seconds with the most of these lines (within 1 Hz):", sorted(best, reverse=True)[:6])
