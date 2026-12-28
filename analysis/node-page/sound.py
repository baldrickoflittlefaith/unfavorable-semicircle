"""NODE's five sounds: times, levels, whether the squeals are copies, and the tuning of the melody. Marks: CHECKS.txt.
   nice PYTHON -B analysis/node-page/sound.py > analysis/node-page/sound.txt      (project folder; numpy, scipy, ffmpeg; about 1.5 GB)"""
import subprocess, numpy as np
from scipy.signal import resample_poly, fftconvolve, find_peaks
from fractions import Fraction
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"; R = 44100
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", F, "-map", "0:a:0", "-f", "s16le", "-"], stdout=subprocess.PIPE); L, K = [], {}; t = 0
while b := p.stdout.read(R * 2 * 60):
    x = np.frombuffer(b, np.int16).astype(np.float32) / 32768; h = R // 100; y = x[:len(x) // h * h].reshape(-1, h); L.append(20 * np.log10(np.sqrt((y ** 2).mean(1)) + 1e-9))
    if L[-1].max() > -60: K[t] = x
    t += 1
v = np.concatenate(L); on = np.flatnonzero(v > -60); cut = np.flatnonzero(np.diff(on) > 500); a = np.r_[on[0], on[cut + 1]]; z = np.r_[on[cut], on[-1]] + 1
print("D. SOUNDS over -60 dB in steps of 0.01 s; whole soundtrack %.2f s" % (len(v) / 100)); quiet = np.ones(len(v), bool); S = []
for s, e in zip(a, z):
    quiet[max(0, s - 100):e + 100] = False; m = s // 6000; w = np.concatenate([K[k] for k in (m, m + 1) if k in K]); w = w[int((s / 100 - m * 60) * R):int((e / 100 - m * 60) * R)]; S.append(w); f = np.abs(np.fft.rfft(w)) ** 2; q = np.fft.rfftfreq(len(w), 1 / R); c = np.cumsum(f) / f.sum()
    print(f"   {s // 360000}:{s // 6000 % 60:02d}:{s % 6000 / 100:05.2f} to {e // 360000}:{e // 6000 % 60:02d}:{e % 6000 / 100:05.2f}, {(e - s) / 100:.2f} s, level {20 * np.log10(np.sqrt((w ** 2).mean())):.1f} dB, highest {np.abs(w).max():.3f} of 1, strongest {q[f.argmax()]:.0f} Hz, half the power below {q[np.searchsorted(c, .5)]:.0f} Hz, 90% below {q[np.searchsorted(c, .9)]:.0f} Hz")
print("   together %.1f s | loudest 0.01 s elsewhere %.0f dB" % (sum(z - a) / 100, v[quiet].max()))
def ncc(s, l):
    s = s - s.mean(); s = s / np.sqrt((s ** 2).sum()); r = fftconvolve(l, s[::-1], "full"); n = np.r_[0, np.cumsum(l.astype(float) ** 2)]; i = np.arange(len(r)); e = n[np.minimum(i + 1, len(l))] - n[np.maximum(i + 1 - len(s), 0)]; ok = e > .2 * e.max(); r = np.where(ok, np.abs(r) / np.sqrt(np.maximum(e, 1e-9)), 0); return r.max(), (r.argmax() - len(s) + 1) / R
N = ["8:04", "20:40", "23:28", "58:49"]; print("\nE. COPIES? highest likeness of the waveforms at any shift (1 = the same), and the same with the first played backwards")
for i, j in ((0, 1), (2, 0), (2, 1), (0, 3), (1, 3), (2, 3)):
    x, y = S[i], S[j]; g = ncc(x, y); print(f"   {N[i]} in {N[j]}: {g[0]:.3f} at {g[1]:.3f} s | backwards {ncc(x[::-1], y)[0]:.3f}")
for j in (0, 1):
    best = []
    for u in np.arange(1, 4.0001, .005):
        fr = Fraction(1 / float(u)).limit_denominator(200); y = resample_poly(S[j], fr.numerator, fr.denominator); q = S[2]; A, B = (q, y) if len(q) < len(y) else (y, q); best.append((ncc(A, B)[0], round(float(u), 3), ncc(A[::-1], B)[0]))
    print(f"   23:28 against {N[j]} played 1.00 to 4.00 times as fast: best", tuple(round(float(k), 3) for k in max(best)[:2]), "| backwards, best %.3f" % max(k[2] for k in best))
print("\nF. TUNING OF THE MELODY"); w = S[4]; W = 16384; H = R * 30 // 1000; cents, who, amp = [], [], []
for k in range(0, len(w) - W, H):
    f = np.abs(np.fft.rfft(w[k:k + W] * np.hanning(W), 4 * W)); d = 20 * np.log10(f + 1e-9); q = np.fft.rfftfreq(4 * W, 1 / R); lo, hi = np.searchsorted(q, [200, 1000]); pk, _ = find_peaks(d[lo:hi], height=np.median(d[lo:hi]) + 20, distance=20)
    for o in pk + lo:
        l, m, n = d[o - 1:o + 2]; fr = (o + .5 * (l - n) / (l - 2 * m + n)) * R / (4 * W); s = 12 * np.log2(fr / 440); cents.append(100 * (s - round(s))); who.append(k / R); amp.append((fr, m))
cents, who = np.array(cents), np.array(who); u = np.exp(2j * np.pi * cents / 100); m = u.mean(); print(f"   {len(cents)} peaks in {len(set(who))} windows | common distance from the nearest semitone of A = 440: {np.angle(m) * 100 / 2 / np.pi:.1f} cents, R = {abs(m):.3f} | A would be {440 * 2 ** (np.angle(m) * 100 / 2 / np.pi / 1200):.1f} Hz")
blk = [np.flatnonzero((who >= t0) & (who < t0 + .5)) for t0 in np.arange(0, who.max(), .5)]; blk = [b for b in blk if len(b)]; rg = np.random.default_rng(1); r = [np.angle(u[np.concatenate([blk[i] for i in rg.integers(0, len(blk), len(blk))])].mean()) * 100 / 2 / np.pi for _ in range(2000)]; print("   middle 95%% over redrawn blocks of 0.5 s: %.1f to %.1f cents" % tuple(np.percentile(r, [2.5, 97.5])))
print("   strongest tone in each 0.375 s (a quarter note at 160 a minute), 150 to 1,000 Hz: ", end="")
names = "A A# B C C# D D# E F F# G G#".split(); off = np.angle(m) / 2 / np.pi
for k in range(0, len(w) - W, R * 375 // 1000): f = np.abs(np.fft.rfft(w[k:k + W] * np.hanning(W), 4 * W)); q = np.fft.rfftfreq(4 * W, 1 / R); f[(q < 150) | (q > 1000)] = 0; o = q[f.argmax()]; s = 12 * np.log2(o / 440) - off; n = round(s); print(f"{o:.1f}={names[n % 12]}{4 + (n + 9) // 12}", end=" ")
print()
