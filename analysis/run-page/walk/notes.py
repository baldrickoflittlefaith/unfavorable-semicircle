"""RUN's held notes by name, the time between its chords, and NODE's beat (CHECKS.txt, 2nd change).
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-page/walk/notes.py > analysis/run-page/walk/notes.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys; sys.path.insert(0, "analysis/run-page/walk")
import numpy as np
from song import snd, T, N, R
nm = "C C# D D# E F F# G G# A A# B".split(); hz = lambda m: 440 * 2 ** ((m - 69) / 12); W = int(1.5 * R); F = np.fft.rfftfreq(4 * W, 1 / R); HOP = .25; MID = np.arange(36, 72); rg = np.random.default_rng(3)
x = snd(T + "♐RUN.mp4", 48, 48.5); P = np.array([np.abs(np.fft.rfft(x[k:k + W] * np.hanning(W), 4 * W)) ** 2 for k in range(0, len(x) - W, int(HOP * R))])
def band(m, w): a, b = np.searchsorted(F, [hz(m - w), hz(m + w)]); return P[:, a:max(b, a + 1)].max(1)
def held(off):                      # seconds held by each of the 12 names, on a scale moved by off semitones
    c = np.zeros(12); ev = []
    for m in MID:
        q = m + off; s = 10 * np.log10(band(q, .3) / (.5 * (band(q - .5, .15) + band(q + .5, .15)))); on = np.r_[0, (s >= 6).astype(int), 0]
        for i, j in zip(np.flatnonzero(np.diff(on) == 1), np.flatnonzero(np.diff(on) == -1)):
            if (j - i) * HOP >= 2: c[m % 12] += (j - i) * HOP; ev.append(48.75 + i * HOP)
    return c, ev
c, ev = held(0); print("Held 2 s or more, C2 to B4, 0:48 to 1:35, seconds:", {n: float(v) for n, v in zip(nm, c)})
major = np.array([0, 2, 4, 5, 7, 9, 11]); best = lambda c: max((c[(major + k) % 12].sum() / c.sum(), nm[k]) for k in range(12)); b = best(c); perm = np.array([best(rg.permutation(c))[0] for _ in range(10000)])
print(f"Best major scale: {b[1]}, {100 * b[0]:.1f}% of the seconds; the same seconds given to names at random reach this in {100 * (perm >= b[0] - 1e-9).mean():.2f}% (all 12 scales tried); on a scale moved by a quarter-tone the held seconds are {held(.5)[0].sum():.1f} instead of {c.sum():.1f}")
# time between changes: how much the strengths of the semitones differ from one moment to the next
S = np.array([10 * np.log10(band(m, .3) + 1e-9) for m in MID]); S = S - S.mean(0); D = np.array([np.abs(S[:, k + 6] - S[:, k]).mean() for k in range(S.shape[1] - 6)]); D = D - D.mean(); r = np.correlate(D, D, "full")[len(D) - 1:] / (D ** 2).sum() / (1 - np.arange(len(D)) / len(D)); k = 8 + int(r[8:48].argmax()); print("Changes: autocorrelation highest at", k * HOP, "s:", round(float(r[k]), 2), "| all, 2 to 12 s:", np.round(r[8:48:2], 2).tolist())
print("Starts of held notes (middle of the window, s):", sorted(float(e) for e in ev))
# NODE's beat: growth of strength in the melody, laid on a grid
m = snd(N, 8219.37, 11.26); w = 1024; h = 80; A = np.array([np.log(np.abs(np.fft.rfft(m[k:k + w] * np.hanning(w))) + 1e-3) for k in range(0, len(m) - w, h)]); f = np.maximum(A[4:] - A[:-4], 0)[:, 10:130].mean(1); f = f - f.mean(); t = (np.arange(len(f)) + 2) * h / R + w / 2 / R
per = np.arange(.30, .45, .0002); fit = lambda t, f: [abs((f * np.exp(2j * np.pi * t / p)).sum()) + .5 * abs((f * np.exp(4j * np.pi * t / p)).sum()) for p in per]; v = np.array(fit(t, f)); beat = per[v.argmax()]; bl = 200; bs = []
for _ in range(300): i = np.concatenate([np.arange(s, min(s + bl, len(f))) for s in rg.integers(0, len(f) - bl, len(f) // bl)]); bs.append(per[int(np.argmax(fit(t[i], f[i])))])
lo, hi = np.percentile(bs, [2.5, 97.5]); print(f"\nNODE's beat, 0.30 to 0.45 s: {beat:.4f} s, middle 95% of redrawn pieces {lo:.4f} to {hi:.4f}; next highest elsewhere: {per[np.argmax(np.where(abs(per - beat) > .015, v, 0))]:.4f} at {np.where(abs(per - beat) > .015, v, 0).max() / v.max():.2f} of its strength")
for s in (33287, 33215, 33157, 33201, 33171): q = s / 44100 / beat; print(f"   RUN repeats every {s / 44100:.4f} s = {q:.4f} beats {'COMMON' if abs(q / round(q) - 1) <= .003 else 'not common'}; with the beat of the score, 0.375 s: {s / 44100 / .375:.4f}")
print("   luck for one ratio 2.2%")
# B1, B2 with the held notes
run = np.array([100. * i - 5.3 for i in range(12) if c[i] >= 3]); node = np.array([100 * i - 38.4 for i in (0, 2, 4, 5, 7, 9, 11)]); sh = lambda a, b: float((np.abs((a[:, None] - b[None] + 600) % 1200 - 600).min(1) <= 25).mean()); lk = np.array([sh(run, node + z) for z in rg.uniform(0, 1200, 10000)])
print(f"\nB1. {len(run)} notes of RUN held 3 s or more in all; within 25 hundredths of NODE's seven at the same speed: {100 * sh(run, node):.0f}%; random tunings {100 * lk.mean():.0f}% on average, all of them in {100 * (lk == 1).mean():.1f}%, as good or better in {100 * (lk >= sh(run, node)).mean():.0f}%")
g = np.arange(0, 1200, 1.); q = [sh(run, node + z) for z in g]; print(f"B2. best shift: {100 * max(q):.0f}%, at", [round(float(z)) for z in g if sh(run, node + z) == max(q)][::10], "hundredths up. Two full major scales always agree at one shift in twelve, so this shows nothing")
