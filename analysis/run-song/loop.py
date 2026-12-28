"""Is RUN's noise a loop, and what does subtracting it bring? (CHECKS.txt, 1)
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/loop.py RUN.mp4 > analysis/run-song/loop.txt      (project folder; numpy, scipy, ffmpeg)"""
import subprocess, sys, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
R = 44100; r = 4410; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
SEC = ((10.8, 24.0, 33287), (25.5, 31.5, 33287), (32.5, 36.0, 33266), (48.5, 94.8, 33215), (95.6, 108.0, 33157), (108.8, 115.4, 33201), (116.4, 127.6, 33158), (129.5, 143.0, 33171))
def load(f):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "150", "-i", f, "-map", "0:a:0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, "<f4").reshape(-1, 2).astype(float)
def ncc(a, b): return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
def predict(z, a, b, T, taps=20, both=True, piece=6.0):
    """z (n,2) at r Hz, seconds a..b: each side predicted from both sides one period earlier (and later); weights by least squares in pieces of 6 s"""
    out = z.copy(); d = T * r / R; k = int(round(d)); dirs = (-1, 1) if both else (-1,)
    for s in np.arange(a, b - .5, piece):
        i = np.arange(int(s * r), int(min(s + piece, b) * r)); X = np.stack([z[i + g * k + q, c] for g in dirs for c in (0, 1) for q in range(-taps, taps + 1)], 1)
        G = X.T @ X; G[np.diag_indices(len(G))] += 1e-3 * np.trace(G) / len(G); out[i] = z[i] - X @ np.linalg.solve(G, X.T @ z[i])
    return out
def fixed(z, a, b, T):
    """middle value over all copies in a..b, moved between samples (Fourier) and fitted in strength; subtracted"""
    out = z.copy(); d = T * r / R; n = int((b - a) * r / d); m = int(d) + 1; S = [];
    def cut(k, sg=1, w=None):
        p = a * r + k * d; i = int(p); fr = p - i; f = np.fft.rfftfreq(m + 64); return np.fft.irfft(np.fft.rfft(z[i:i + m + 64], axis=0) * np.exp(2j * np.pi * f * fr)[:, None], m + 64, axis=0)[:m]
    S = np.array([cut(k) for k in range(n)])
    for k in range(n):
        j = [q for q in range(n) if q != k]; M = np.median(S[j], 0); g = (M * S[k]).sum() / (M * M).sum(); i = int(a * r + k * d); f = np.fft.rfftfreq(m); fr = a * r + k * d - i
        out[i:i + m] = z[i:i + m] - g * np.fft.irfft(np.fft.rfft(M, axis=0) * np.exp(-2j * np.pi * f * fr)[:, None], m, axis=0)
    return out
def over(y, f0, a, b):               # a tone's strength over its surroundings (a semitone each side, without the tone), dB
    s = y[int(a * r):int(b * r)]; n = len(s); P = np.abs(np.fft.rfft(s * np.hanning(n), 8 * n)) ** 2; f = np.fft.rfftfreq(8 * n, 1 / r); w = 3 / (b - a)
    t = P[abs(f - f0) < w].max(); sur = P[(abs(f - f0) > 2 * w) & (abs(f - f0) < 2 * w + .06 * f0)].mean(); return 10 * np.log10(t / sur)
if __name__ == "__main__":
    x = load(sys.argv[1]); print("a. PERIOD in pieces of 6 s, left | right (samples of 1/44100 s, between samples; likeness)")
    for a in range(12, 140, 6):
        o = []
        for c in (0, 1):
            s = x[a * R:(a + 6) * R, c]; v = np.array([ncc(s, x[a * R - L:(a + 6) * R - L, c]) for L in range(33120, 33330)]); k = int(v[1:-1].argmax()) + 1; q = (v[k - 1] - v[k + 1]) / (2 * (v[k - 1] - 2 * v[k] + v[k + 1])); o.append(f"{33120 + k + q:9.2f} {v[k]:.2f}")
        print(f"   {a:3d} s", " | ".join(o))
    print("b. LIKENESS (left) with the copy 1, 2, 3, 4, 8, 16 periods earlier; in brackets the first one to the power n")
    for a, b, T in SEC:
        s = x[int(a * R):int(b * R), 0]; L = min(len(s), 3 * R); o = []
        for n in (1, 2, 3, 4, 8, 16):
            v = []
            for p in range(int(a * R), int(b * R) - L + 1, L):
                if p - n * T >= int((a - (.5 if a < 12 else 0)) * R) or n == 1: v.append(max(ncc(x[p:p + L, 0], x[p - n * T + q:p - n * T + q + L, 0]) for q in range(-3, 4)))
            o.append(np.mean(v) if v else np.nan)
        print(f"   {a:5.1f} to {b:5.1f} s:", " ".join(f"{v:.2f}({o[0] ** n:.2f})" for v, n in zip(o, (1, 2, 3, 4, 8, 16))))
    y = np.abs(x[48 * R:140 * R]); h = np.histogram(y, np.arange(0, 1.85, .1))[0] / y.size; print("c. OVERLOAD, 0:48 to 2:20: share of samples by strength, steps of 0.1:", np.round(100 * h, 1).tolist(), "| within 2% of the highest:", round(100 * float((y > .98 * y.max()).mean()), 3), "%", "| crest factor %.1f dB (hard-limited wave 0, hiss about 12)" % (20 * np.log10(y.max() / np.sqrt((y ** 2).mean()))))
    lv = lambda s: 10 * np.log10((s ** 2).mean()); w = x[48 * R:140 * R]; print("d. (L+R)/2: %.1f dB, (L-R)/2: %.1f dB" % (lv(w.mean(1)), lv((w[:, 0] - w[:, 1]) / 2)))
    z0 = resample_poly(x, 1, 10, axis=0); bp = butter(4, [60, 500], "band", fs=r, output="sos"); rg = np.random.default_rng(5)
    methods = {"nothing": lambda z, a, b, T: z, "fixed loop": fixed, "period before": lambda z, a, b, T: predict(z, a, b, T, both=False), "before+after": predict}
    print("e. LEVEL REMOVED, 60 to 500 Hz, dB:"); base = sosfiltfilt(bp, z0, axis=0)
    for a, b, T in SEC:
        i = slice(int((a + 1) * r), int((b - 1) * r)); print(f"   {a:5.1f} to {b:5.1f} s:", " | ".join(f"{n} {lv(base[i]) - lv(sosfiltfilt(bp, m(base, a, b, T), axis=0)[i]):.1f}" for n, m in methods.items() if n != "nothing"))
    # level of the music's own partials against the band, from the strongest notes of the key
    t = np.arange(len(z0)) / r; print("f. PLANTED TONES of 3.6 s, one at a time, added to both sides; tone over its surroundings, dB, middle of 24 tones (107 to 480 Hz; half on lines n/period, half between)")
    f1 = r / (33215 * r / R); own = []
    for lev in (-20, -26, -32):
        for a, b, T in ((10.8, 24.0, 33287), (25.5, 31.5, 33287), (48.5, 94.8, 33215), (95.6, 108.0, 33157)):
            res = {(n, q): [] for n in methods for q in (0, 1)}
            for u in range(24):
                q = u % 2; f0 = (round(rg.uniform(107, 480) * T / R) + .5 * q) * R / T; s = rg.uniform(a + 1, b - 4.4) if b - a > 5.5 else a + 1
                e = np.clip(np.minimum(t - s, s + 3.6 - t) / .05, 0, 1); p = base + (10 ** (lev / 20) * np.sqrt((base[int(s * r):int((s + 3.6) * r)] ** 2).mean()) * np.sqrt(2) * e * np.sin(2 * np.pi * f0 * t))[:, None]
                for n, m in methods.items(): res[n, q].append(over(m(p, a, b, T).mean(1), f0, s, s + 3.6))
            print(f"   {lev} dB, {a:5.1f} to {b:5.1f} s:", " | ".join(f"{n}: on lines {np.median(res[n, 0]):.1f}, between {np.median(res[n, 1]):.1f}" for n in methods))
