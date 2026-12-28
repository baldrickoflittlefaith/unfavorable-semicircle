"""Claim A: place in DELOCK, window, stretch, and the two main tones. Usage: python -B place.py WORK > place.txt"""
import sys, numpy as np
import search as s
from scipy.signal import welch
W = sys.argv[1]; SR = s.SR; D = s.rd(W + "/delock.wav"); X = [s.rd(c) for c in s.CL]; nm = s.nm; P = lambda *a: print(*a, flush=True)
cen = np.arange(9.8, 11.8, .02); LEN = (.1, .15, .2, .3, .4, .5, .7, 1.0); SEEDS = 3
q = s.q
def model(c, L, k):
    n = int(L * SR); a = int((c - L / 2) * SR); M = np.abs(np.fft.rfft(D[a:a + n] * np.hanning(n), s.N)); M[(q < 20) | (q > 9000)] = 0
    return welch(s.over(np.fft.irfft(M * np.exp(2j * np.pi * np.random.default_rng(k).random(s.N // 2 + 1)), s.N)), SR, "hann", s.B, s.B // 2)[1][s.keep]
dB = lambda p: 10 * np.log10(p / p.max() + 1e-6)
T = {L: np.array([dB(np.mean([model(c, L, k) for k in range(SEEDS)], 0)) for c in cen], "f4") for L in LEN}
def fit(sh, L=None):
    b = (-1,)
    for l in (LEN if L is None else (L,)):
        r = s.score(T[l], sh); k = int(r.argmax()); b = max(b, (round(float(r[k]), 3), round(float(cen[k]), 2), l))
    return b
P("Whole clips: likeness, middle, window"); 
for n, x in zip(nm, X): P("  ", n, fit(s.shape(x)), "| by window:", " ".join(f"{L}: {fit(s.shape(x), L)[0]:.3f} at {fit(s.shape(x), L)[1]:.2f}" for L in LEN))
tot = {L: sum(fit(s.shape(x), L)[0] for x in X) for L in LEN}; L0 = max(tot, key=tot.get); P(f"window that fits the three best: {L0} s")
def quarters(x): return [fit(s.shape(x[i * SR:(i + 1) * SR]), L0)[1] for i in range(4)]
def slope(v): return np.polyfit(np.arange(4), v, 1)[0]
P("Quarters of each clip, middle in DELOCK; slope, seconds of DELOCK for a second of drone")
Q = [quarters(x) for x in X]
for n, v in zip(nm, Q): P("  ", n, v, f"{slope(v):+.3f}")
sl = [slope(v) for v in Q]; P(f"   mean slope {np.mean(sl):+.4f}")
def paul(start, stretch, sec, rng, win=None):
    n = int((win or L0) * SR) // 2 * 2; h = n // 2; out = np.zeros(int(sec * SR) + 2 * n); w = np.hanning(n)
    for p in range(0, len(out) - n, h): a = int((start + p / SR / stretch - (win or L0) / 2) * SR); out[p:p + n] += np.fft.irfft(np.abs(np.fft.rfft(D[a:a + n] * w)) * np.exp(2j * np.pi * rng.random(h + 1)), n) * w
    return s.over(out[h:h + int(sec * SR)])
P("PLANTED at the place of the first clip: true stretch, slope wanted, slopes read (three clips averaged, as above)"); rng = np.random.default_rng(5); c0 = fit(s.shape(X[0]), L0)[1]
for st in (5, 10, 20, 40, 80, 1000):
    g = [np.mean([slope(quarters(paul(c0 - .05 + j * (4 / st if st < 1000 else 0) * 0, st, 4, rng))) for j in range(3)]) for _ in range(6)]; ok = sum(1 / 1.5 <= v * st <= 1.5 for v in g); P(f"   {st:5d}: {1 / st:.3f} | {' '.join(f'{v:+.3f}' for v in g)} | within 1.5: {ok} of 6")
P("PLANTED: how far whole 4 s drones made at one place scatter in the fitted middle:"); g = [fit(s.shape(paul(10.75, 1e6, 4, rng)), L0)[1] for _ in range(30)]; P(f"   true 10.75, mean {np.mean(g):.3f}, spread {np.std(g):.3f}, from {min(g)} to {max(g)}")
P("\nA4. The two main tones, centre of power within 25 Hz of the peak; the second less the first, dB")
def tones(p, f):
    o = []
    for a, b in ((250, 450), (550, 750)): k = (f > a) & (f < b); c = f[k][p[k].argmax()]; j = np.abs(f - c) < 25; o += [(p[j] * f[j]).sum() / p[j].sum(), 10 * np.log10(p[j].sum())]
    return o[0], o[2], o[3] - o[1]
cents = lambda a, b: 1200 * np.log2(a / b); fw = np.fft.rfftfreq(s.B, 1 / SR)[s.keep]
for n, x in zip(nm, X):
    f, p = welch(x, SR, "hann", s.B, s.B // 2); a = tones(p, f); _, c, _ = fit(s.shape(x), L0); m = tones(np.mean([model(c, L0, k) for k in range(8)], 0), fw); P(f"   {n}: {a[0]:.1f} and {a[1]:.1f} Hz, {a[2]:+.1f} dB | DELOCK at {c}: {m[0]:.1f} and {m[1]:.1f} Hz, {m[2]:+.1f} dB | apart {cents(a[0], m[0]):+.0f} and {cents(a[1], m[1]):+.0f} cents | interval {cents(a[1], a[0]):.0f} and {cents(m[1], m[0]):.0f} cents")
