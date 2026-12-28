"""Second check of two results.  python3 -I analysis/signals/check.py DDR_DONE SQEN RESQEN"""
import subprocess, sys, numpy as np
load = lambda f, r, t=None: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *(["-t", str(t)] if t else []), "-i", f, "-vn", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
x = load(sys.argv[1], 4000, 3); a = x[int(.22 * 4000):int(1.22 * 4000)]
peaks = {}
for s in np.arange(0, .85, .05):
    w = a[int(s * 4000):int((s + .15) * 4000)]; S = abs(np.fft.rfft(w * np.hanning(len(w)), 1 << 16)); f = np.fft.rfftfreq(1 << 16, 1 / 4000)
    for lo, hi in ((60, 80), (100, 128), (170, 200), (285, 320), (470, 510)):
        m = (f > lo) & (f < hi); k = S[m].argmax()
        if 0 < k < m.sum() - 1: peaks.setdefault((lo, hi), []).append((S[m][k], f[m][k]))
t = [max(v)[1] for v in peaks.values()]; r = [b / a for a, b in zip(t, t[1:])]
print("tones", np.round(t, 1), "ratios", np.round(r, 3))
A, B = load(sys.argv[2], 2000), load(sys.argv[3], 2000); print("SQEN, RESQEN seconds", len(A) / 2000, len(B) / 2000)
n = 20000; out = []
for i in range(4000, min(len(A), len(B)) - n - 4000, n):
    p, q = A[i:i + n], B[i - 2000:i + n + 2000]
    if p.std() < 1e-4 or q.std() < 1e-4: continue
    c = np.fft.irfft(np.fft.rfft(q, 1 << 16) * np.conj(np.fft.rfft(p, 1 << 16)))[:4001]; k = abs(c).argmax(); out.append(((k - 2000) / 2000, c[k] / (p.std() * q[k:k + n].std() * n)))
print("best shift and match, every 10 s:", [(round(s, 3), round(v, 2)) for s, v in out][:14], "| pieces", len(out), "at the commonest shift", max(sum(abs(s - u) < .002 for s, _ in out) for u, _ in out))
