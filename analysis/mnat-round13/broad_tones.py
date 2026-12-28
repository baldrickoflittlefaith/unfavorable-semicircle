"""Test 12 of CHECKS.txt: BROAD's tones, music or rows of bytes? nice PY -B analysis/mnat-round13/broad_tones.py BROAD_0.mp4 > analysis/mnat-round13/broad_tones.txt   (from the project folder)"""
import sys, subprocess, numpy as np; from scipy.ndimage import median_filter
A0, LEN = (sys.argv[2:4] if len(sys.argv) > 3 else ("900", "720"))
C = 4419.19041; F0 = C / 360; SR = 11025; rng = np.random.default_rng(12)
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", A0, "-t", LEN, "-i", sys.argv[1], "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").astype(float)
n = 20 * SR; N = 1 << 20; w = np.hanning(n); f = np.arange(N // 2 + 1) * SR / N; T = []
for a in range(0, len(x) - n + 1, n // 2):
    p = 10 * np.log10(np.abs(np.fft.rfft(x[a:a + n] * w, N)) ** 2 + 1e-12); q = p[::8]; base = np.repeat(median_filter(q, 201), 8)[:len(p)]; e = p - np.pad(base, (0, len(p) - len(base)), "edge"); i = np.flatnonzero((e[1:-1] > 17) & (p[1:-1] >= p[:-2]) & (p[1:-1] > p[2:]) & (f[1:-1] > 100) & (f[1:-1] < 2200)) + 1
    for k in i: d = (p[k - 1] - p[k + 1]) / 2 / (p[k - 1] - 2 * p[k] + p[k + 1]); T.append(((k + d) * SR / N, e[k], a / SR))
T = np.array(T); print("tones in 20 s pieces, 17 dB over their surroundings:", len(T))
o = np.argsort(T[:, 0]); g = np.split(T[o], np.flatnonzero(np.diff(T[o, 0]) > .012) + 1); G = [(np.average(q[:, 0], weights=q[:, 1]), len(q), q[:, 1].max()) for q in g if len(np.unique(q[:, 2])) >= 2]; print("different tones seen in two or more pieces:", len(G)); fr = np.array([q[0] for q in G]); tol = .02
def near(v, step): return np.abs(v - np.round(v / step) * step) < tol
def seven(m):
    for p in (2, 3, 5, 7):
        while m % p == 0 and m: m //= p
    return m == 1
A = near(fr, F0); print(f"whole multiples of 12.2755 Hz: {A.sum()} of {len(fr)} ({100*A.mean():.0f}%); chance {2*tol/F0*100:.1f}%; of these with 2, 3, 5, 7 only: {sum(seven(int(round(v / F0))) for v in fr[A])}")
R = {}
for r in list(range(3, 65)):
    if 360 % r == 0: continue
    st = C / r; own = near(fr, st) & ~A; R[r] = int(own.sum())
ch = []
for _ in range(1000): v = fr[~A] + rng.uniform(1, 3) * rng.choice([-1, 1]); ch.append(max(int(near(v, C / r).sum()) for r in R))
print("tones that are NO multiple of 12.2755 but of rate / N:", {r: k for r, k in sorted(R.items(), key=lambda z: -z[1])[:12]}, "; best N when the tones are moved by 1 to 3 Hz: middle", np.median(ch), "highest", max(ch))
un = ~A.copy()
B = np.zeros(len(fr), bool)
for r in range(3, 65): B |= near(fr, C / r)
print(f"explained by some row of 3 to 64 bytes: {B.sum()} of {len(fr)}; the same tones moved: {np.mean([sum(np.any([near(fr + s, C / r) for r in range(3, 65)], 0)) for s in rng.uniform(1, 3, 200)]):.0f}")
for v, k, e in sorted(G, key=lambda q: -q[2])[:46]: b = [r for r in range(2, 129) if near(np.array([v]), C / r)[0]]; print(f"   {v:9.3f} Hz, {e:4.1f} dB, {k:3d} pieces; / 12.2755 = {v/F0:8.3f}; row of {b[0] if b else '-'} bytes, multiple {round(v*b[0]/C) if b else '-'}")
