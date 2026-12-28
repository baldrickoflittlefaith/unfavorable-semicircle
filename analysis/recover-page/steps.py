"""Tests L2 and O of CHECKS.txt.   nice python3 -B steps.py tones.npz RECOVER.webm RECOVER.mp4 > steps.txt"""
import sys, subprocess, resource, numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import find_peaks
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); np.set_printoptions(legacy="1.25", linewidth=230)
k = np.load(sys.argv[1]); rng = np.random.default_rng(4)
def low(a, n=18): F = np.fft.rfft(a - a.mean())[1:n + 1]; return F
def fit(A, B):
    P = np.fft.irfft(np.r_[0, A * np.conj(B), np.zeros(1100 - len(A))], 2202); e = np.fft.irfft(np.r_[0, np.abs(A) ** 2, np.zeros(1100 - len(A))], 2202)[0] * np.fft.irfft(np.r_[0, np.abs(B) ** 2, np.zeros(1100 - len(B))], 2202)[0]; return P.max() / e ** .5
for c in ("copy", "arch"):
    A, B = low(k[c + "1"]), low(k[c + "2"]); f = fit(A, B); ch = [fit(A, np.abs(B) * np.exp(2j * np.pi * rng.random(18))) for _ in range(10000)]; print("L2.", c, "likeness %.4f | reversed %.3f | upside down %.3f | random phases, highest %.3f" % (f, fit(A, np.conj(B)), fit(A, -B), max(ch)))
for n, p, off in (("copy here", sys.argv[2], 0), ("archive's copy", sys.argv[3], 1601)):
    L = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)[:, 0]
    r = np.mean([L[531 + off + j * 76265:531 + off + (j + 1) * 76265] for j in (1, 2)], 0); print("=====", n)
    s = r[400:53400]; w = 88; f = uniform_filter1d(s, 60); d = np.r_[np.zeros(w), f[2 * w:] - f[:-2 * w], np.zeros(w)]; lim = np.median(np.abs(d)) * 3; pk, _ = find_peaks(d, height=max(lim, .0008), distance=200)
    h = np.array([np.median(s[q + 90:q + 200]) - np.median(s[max(0, q - 200):q - 90]) for q in pk[1:-1]]); t = pk[1:-1] / 44.1
    print("stairs", len(t), "| moments, ms", t.round(1).tolist()); print("   heights, thousandths", (h * 1000).round(1).tolist())
    print("   within 20%% of the middle height: %.0f%%" % (100 * np.mean(np.abs(h / np.median(h) - 1) < .2)), "| gaps, ms", np.diff(t).round(1).tolist())
    S = np.arange(2, 60, .01); st = lambda t: np.abs(np.exp(2j * np.pi * t[:, None] / S).mean(0))
    a = st(t); g = np.diff(t).min(); ch = []
    for _ in range(300):
        u = np.sort(rng.uniform(0, 1200 - g * len(t), len(t))) + g * np.arange(len(t)); ch.append(st(u).max())
    m = len(t) // 2; print("   best clock %.2f ms, strength %.3f | random moments, highest %.3f, as high %.1f%% | first half %.2f, second half %.2f ms" % (S[a.argmax()], a.max(), max(ch), 100 * np.mean(np.array(ch) >= a.max()), S[st(t[:m]).argmax()], S[st(t[m:]).argmax()]))
