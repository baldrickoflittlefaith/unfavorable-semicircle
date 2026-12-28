"""Lead's check of two claims. Imports nothing of this folder.   python lead_check.py CRIMP HULL BROAD0
A. CRIMP's right channel holds the bytes L I S T (76 73 83 84). No volume scale is assumed: the middle of every pulse is measured, pulses are grouped by the time order of their runs, and only the RATIO of differences is used, (I-L) : (S-L) : (T-L) = -3 : 7 : 8, which no change of volume or offset can make.
   Mark, fixed before running: both ratios (I-L)/(T-L) = -0.375 and (S-L)/(T-L) = 0.875 within 0.03. Of all 26^4 four-letter strings, and of 2,000 common words if a list is given, how many fit as well.
B. HULL is a file at 1,829.76 values a second, BROAD 0 at 4,419.2. A held value changes only at the grid, so the squared change of the wave has a steady tone at the rate. Its spectrum is searched from 300 to 7,000 Hz without the claimed rate being given. Mark: the claimed rate (or twice or half of it) is the strongest line, over 8 times the middle of its surroundings, in two separate stretches."""
import sys, subprocess, numpy as np
from scipy.signal import find_peaks, medfilt
def load(p, ch, a, b, sr=48000): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", p, "-map", "0:a:0", "-af", f"pan=mono|c0=c{ch}", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
x = load(sys.argv[1], 1, 0, 10 ** 5); h = 128 + 128 * x; up = h > 50; e = np.flatnonzero(np.diff(up.astype(int))); s = [(i, j) for i, j in zip(e[:-1], e[1:]) if up[i + 5] and 700 < j - i < 1300]
t = np.array([i for i, j in s]) / 48000; v = np.array([np.median(h[i + (j - i) // 4: j - (j - i) // 4]) for i, j in s]); print("A. pulses", len(s), "| distance between pulses, middle", round(float(np.median(np.diff(t))), 5), "s | levels: ", end="")
g = [[0]]
for k in range(1, len(v)):
    if abs(v[k] - np.median(v[g[-1]])) > .6 or t[k] - t[k - 1] > .5: g.append([])
    g[-1].append(k)
R = [(round(float(t[a[0]]), 2), len(a), round(float(np.median(v[a])), 2)) for a in g if len(a) >= 5]; print(len(R), "runs (start, pulses, level):", R)
full = [r for r in R]; L = [np.median([r[2] for r in full if abs(r[2] - c) < 1]) for c in ([sorted(set(r[2] for r in full))[0]] if 0 else [])]
lv = np.array([r[2] for r in full]); names = []; c = []
for r in lv:
    for i, m in enumerate(c):
        if abs(np.mean(m) - r) < .6: m.append(r); names.append(i); break
    else: c.append([r]); names.append(len(c) - 1)
m = [float(np.mean(q)) for q in c]; print("   levels in order of first appearance", np.round(m, 2), "order of the runs", names)
if len(m) == 4:
    a, b = (m[1] - m[0]) / (m[3] - m[0]), (m[2] - m[0]) / (m[3] - m[0]); print("   ratios", round(a, 3), round(b, 3), "predicted -0.375, 0.875"); d = np.hypot(a + .375, b - .875)
    C = np.arange(65, 91.); n = tot = 0; fit = []
    for w0 in C:
        for w3 in C:
            if w3 == w0: continue
            A, B = np.meshgrid((C - w0) / (w3 - w0), (C - w0) / (w3 - w0), indexing="ij"); z = np.hypot(A - a, B - b) <= d + 1e-9; n += z.sum(); tot += z.size; fit += ["".join(map(chr, map(int, (w0, C[i], C[j], w3)))) for i, j in zip(*np.nonzero(z))]
    print("   strings of capitals that fit as well:", int(n), "of", tot, fit)
def line(p, a, b, want):
    y = load(p, 0, a, b); q = np.diff(y) ** 2; q = np.minimum(q, np.percentile(q, 99)); q -= q.mean(); S = np.abs(np.fft.rfft(q * np.hanning(len(q)))); f = np.fft.rfftfreq(len(q), 1 / 48000); w = (f > 300) & (f < 7000); f, S = f[w], S[w]; k = int(300 / (f[1] - f[0])); base = np.interp(f, f[::k // 4], [np.median(S[max(0, i - k // 2): i + k // 2]) for i in range(0, len(S), k // 4)]); r = S / base; o = np.argsort(-r); out = []
    for i in o:
        if all(abs(f[i] - u) > 3 for u, _ in out): out.append((round(float(f[i]), 2), round(float(r[i]), 1)))
        if len(out) == 5: break
    z = np.abs(f - want) < .5; print(f"   {a} to {b} s: strongest {out} | at {want}: {r[z].max():.1f} at {f[z][r[z].argmax()]:.2f}")
print("B. HULL"); [line(sys.argv[2], a, b, 1829.76) for a, b in ((2, 8), (12, 15.8), (16.2, 20))]; print("   BROAD 0"); [line(sys.argv[3], a, b, 4419.2) for a, b in ((95, 125), (1584, 1614), (1900, 1930), (697, 727))]
