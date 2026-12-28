"""hull18.py: follow-up of test B3: HULL's comb of tones at 6 to 8 s, and the strictest lines of SLIM and DIAGONAL.   python -B hull18.py > hull18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s, tones18 as t
R = s.R; X = {}
for n in ("♐SLIM 0", "♐SLIM 1", "♐DIAGONAL", "♐HULL"):
    f = [i for i in s.items() if i[0].startswith(n)][0][1]; x = np.concatenate([v for _, v in s.stream(f)]); X[n] = [x[:, 0]] if np.abs(x[:, 0] - x[:, 1]).max() < 1e-4 else [x[:, 0], x[:, 1]]
for n in ("♐SLIM 0", "♐SLIM 1", "♐DIAGONAL"):
    for j, x in enumerate(X[n]): q = [v[4] for v in t.search(t.stft(x)) if v[4]]; print("%s side %d: %d changing lines, with error under 0.06, chance 0 and 20 changes: %d" % (n[1:], j, len(q), sum(v[3] < .06 and v[4] == 0 and v[1] >= 20 for v in q)), flush=True)
x = X["♐HULL"][0]; a = x[6 * R:8 * R].astype(float); P = np.abs(np.fft.rfft(a * np.hanning(len(a)))) ** 2; F = np.arange(len(P)) * R / len(a); m = (F > 13000) & (F < 18500); p = P[m] / P[m].sum()
def comb(d): z = np.exp(2j * np.pi * F[m] / d); return abs((p * z).sum())
G = np.arange(100, 1000, .05); c = np.array([comb(d) for d in G]); i = c.argmax(); print("HULL, 6 to 8 s: strongest spacing of the tones between 13,000 and 18,500 Hz: %.2f Hz (agreement %.2f; middle of all spacings %.2f); the file's 1,829.725 bytes a second make this %.3f bytes" % (G[i], c[i], np.median(c), 1829.725 / G[i]))
D = t.stft(x); b = round(14815 * t.NW / R); e = D[600:800, b - 1:b + 2].max(1); lo, hi = np.percentile(e, (15, 85)); on = e > (lo + hi) / 2; k = np.flatnonzero(np.diff(on.astype(int))) + 1; L = np.diff(np.r_[0, k, len(on)]) * 10; print("lengths at 14,815 Hz in ms, first %s: " % ("on" if on[0] else "off") + " ".join(map(str, L)))
