"""Do RUN's tones and NODE's melody share pitches or timing? Marks and method: CHECKS.txt, B and C.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-page/walk/pitch_first.py > analysis/run-page/walk/pitch_first.txt      (project folder; numpy, scipy, ffmpeg)"""
import numpy as np
from scipy.ndimage import median_filter
from scipy.signal import find_peaks
import sys; sys.path.insert(0, "analysis/run-page/walk"); from song import snd, T, N, R, FORM
x = snd(T + "♐RUN.mp4", 48, 97.4); W = int(1.5 * R); F = np.fft.rfftfreq(4 * W, 1 / R); lo, hi = np.searchsorted(F, [60, 2000]); logs = 60 * 2 ** (np.arange(0, 12 * np.log2(2000 / 60), .05) / 12)
def tones(x, hold=3.0, step=.25):
    fr = []
    for k in range(0, len(x) - W, int(step * R)):
        d = 20 * np.log10(np.abs(np.fft.rfft(x[k:k + W] * np.hanning(W), 4 * W)) + 1e-6); g = np.interp(logs, F, d); d2 = d - np.interp(F, logs, median_filter(g, 121)); p, _ = find_peaks(d2[lo:hi], height=12, distance=4); p += lo; a, b, c = d[p - 1], d[p], d[p + 1]; fr.append((p + .5 * (a - c) / (a - 2 * b + c)) * R / (4 * W))
    live, out = [], []
    for i, fs in enumerate(fr):
        used = set()
        for t in live:
            j = min(range(len(fs)), key=lambda j: abs(np.log2(fs[j] / np.median(t[1][-8:]))), default=None)
            if j is not None and j not in used and abs(1200 * np.log2(fs[j] / np.median(t[1][-8:]))) <= 15: t[1].append(fs[j]); t[2] = i; used.add(j)
        out += [t for t in live if i - t[2] > 1]; live = [t for t in live if i - t[2] <= 1] + [[i, [f], i] for j, f in enumerate(fs) if j not in used]
    out += live; return sorted((round(float(np.median(t[1])), 2), round(48 + t[0] * step, 2), round((t[2] - t[0]) * step + 1.5, 2)) for t in out if (t[2] - t[0]) * step + 1.5 >= hold)
def merge(ts):                      # one entry for each pitch, heard once or again
    g = []
    for f, s, l in ts:
        if g and 1200 * np.log2(f / g[-1][0]) <= 25: g[-1][1] += l; g[-1][2] += 1
        else: g.append([f, l, 1])
    return g
t = tones(x); G = merge(t); print(f"B. RUN's tones from 0:48 to 2:25, held 3 s or more: {len(t)} stretches, {len(G)} pitches"); print("   (Hz, seconds in all, stretches):", *[(f, round(l, 1), k) for f, l, k in G]); print("   stretches (Hz, begins at second, lasts):", *t)
node = np.array([255.7, 341.8, 215.3, 572.6, 240.9, 432.0, 189.8, 322.3, 685.7, 644.7, 514.1, 289.4, 160.8]); f = np.array([g[0] for g in G]); rg = np.random.default_rng(1)
cl = lambda f: (1200 * np.log2(f / 440)) % 1200; nd = lambda a, b: np.abs((a[:, None] - b[None] + 600) % 1200 - 600).min(1); share = lambda a, b: float((nd(a, b) <= 25).mean()); a, b = cl(f), cl(node); names = "A A# B C C# D D# E F F# G G#".split()
print("   NODE's notes, pitch classes in hundredths over A = 440:", sorted(b.round().tolist())); print("   nearest note of RUN's tones, A = 440:", *[f"{q:.1f}={names[int(round(c / 100)) % 12]}{c - 100 * round(c / 100):+.0f}" for q, c in zip(f, a)])
s = share(a, b); luck = np.array([share(a, b + z) for z in rg.uniform(0, 1200, 10000)]); print(f"B1. same speed: {100 * s:.0f}% of RUN's pitches within 25 hundredths of a note of NODE; random tunings {100 * luck.mean():.0f}% on average, as good or better in {100 * (luck >= s - 1e-9).mean():.1f}%")
grid = np.arange(0, 1200, 5.); bs = lambda a: max(share(a, b + z) for z in grid); s2 = bs(a); l2 = np.array([bs(100 * rg.integers(0, 12, len(a)) + rg.uniform(0, 100)) for _ in range(1000)]); print(f"B2. any speed: best shift {100 * s2:.0f}%; as many random notes of an even scale {100 * l2.mean():.0f}% on average, as good or better in {100 * (l2 >= s2 - 1e-9).mean():.1f}%  (1,000 draws)")
sc = np.exp(2j * np.pi * a / 100).mean(); l3 = np.abs(np.exp(2j * np.pi * rg.uniform(0, 1, (10000, len(a)))).mean(1)); print(f"B3. RUN's tuning: R = {abs(sc):.2f}, {np.angle(sc) * 50 / np.pi:+.1f} hundredths from A = 440 (random pitches reach this R in {100 * (l3 >= abs(sc)).mean():.1f}%); NODE -38.4")
two = np.array([share(100 * rg.choice(12, 4, False) + rg.uniform(0, 100), 100 * rg.choice(12, 7, False) + 0.) for _ in range(20000)]); al = np.array([share(100 * rg.choice(12, 4, False) + 0., 100 * rg.choice(12, 7, False) + 0.) for _ in range(20000)])
print(f"    two sounds in Western tuning, 4 different notes against 7, chosen at random: same standard pitch {100 * al.mean():.0f}% shared on average, all four in {100 * (al == 1).mean():.0f}%; each at a tuning of its own {100 * two.mean():.0f}%, all four in {100 * (two == 1).mean():.0f}%")
print("\nC. PERIOD of the level, 0.1 to 20 s: (period, height of the peak)")
def period(x, top=20.):
    h = R // 100; e = np.log(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-4); e = e - np.convolve(np.pad(e, 200, "edge"), np.ones(401) / 401, "valid"); n = len(e); r = np.fft.irfft(np.abs(np.fft.rfft(e, 4 * n)) ** 2)[:n]; r = r / np.maximum(1 - np.arange(n) / n, .1) / r[0]; m = min(int(top * 100), n // 2); p, _ = find_peaks(r[:m]); p = p[p >= 10]
    if not len(p): return None
    k = p[r[p].argmax()]; near = [q for q in p if r[q] > .9 * r[k]]; k = near[0]; j = k                      # the shortest of equally high peaks, then refined on its multiples
    for mul in range(2, 9):
        c = int(round(j * mul)); z = max(2, int(.004 * c) + 1)
        if c + z >= n // 2: break
        w = c - z + int(r[c - z:c + z + 1].argmax())
        if r[w] < .5 * r[k]: break
        j = w / mul
    return round(float(j) / 100, 4), round(float(r[k]), 2)
S = {"RUN": period(snd(T + "♐RUN.mp4", 10, 135.4)), "RUN to 0:48": period(snd(T + "♐RUN.mp4", 10, 38)), "RUN from 0:48": period(x)}
for n, v in {"NODE crunching": (N, 3528.9, 33.3), "PORT": (T + "♐PORT.mp4", 0, 600), "COEF": (T + "♐COEF.mp4", 0, 252), "DIFF": (T + "♐DIFF.webm", 0, 41), "GEN": (T + "♐GEN.mp4", 0, 600), "NEO": (T + "♐NEO.mp4", 0, 450), "FORM 0": (FORM[0], 0, 600)}.items(): S[n] = period(snd(*v))
S["NODE melody, beat from the score"] = (.375, None); p0 = S["RUN"][0] if S["RUN"] else None
for n, v in S.items():
    if v and p0: q = v[0] / p0; k = round(max(q, 1 / q)); off = abs(max(q, 1 / q) / k - 1); print(f"   {n}: {v} ratio to RUN {q:.4f}  {'COMMON' if k <= 8 and off <= .003 and not n.startswith('RUN') else ''}")
print("   luck for one ratio: %.1f%%" % (100 * 15 * 2 * .003 / (2 * np.log(8))))
