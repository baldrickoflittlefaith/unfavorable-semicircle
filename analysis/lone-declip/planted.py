"""Parts 2 and 3 of CHECKS.txt: ten stretches of recorded speech and ten bursts of plain noise in noise of LONE's kind.
python -B analysis/lone-declip/planted.py FOLDER > analysis/lone-declip/planted.txt   (from the project folder, after gate.py; settings frozen)"""
from declip import *
rng = np.random.default_rng(1); HALF = R // 2; N = int(2.1 * R); K = (1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24)
def ff(p): return dec(p)[:, 0]
S = []
for p in ("analysis/rapid-voice/known-speech-1-damaged-2-undone-3-original.mp3", "analysis/rapid-words/known-reading-1-under-strokes-2-strokes-off-3-original.mp3"):
    x = ff(p)[33 * R:49 * R]; gap = np.sort(rng.uniform(0, 16 * R - 5 * N - 400, 5)).astype(int); S += [x[g + i * N:g + i * N + N] for i, g in enumerate(gap)]      # places by chance, no overlap
S = [bp(s, 60, 5000) for s in S]; S = [s / s.std() for s in S]
def burst(c): h = sosfiltfilt(butter(2, 12, fs=R, output="sos"), np.abs(hilbert(c))).clip(0); y = bp(rng.normal(size=len(c) + R), 300, 3500)[:len(c)] * h; return y / y.std()
B = [burst(s) for s in S]; EDGE = np.minimum(1, np.minimum(np.arange(N), np.arange(N)[::-1]) / 441)
def rise(y): h = level(bp(y, 1800, 3500), .02); a = HALF // 882; return db(h[a:a + N // 882].max() / np.median(np.r_[h[3:a - 3], h[a + N // 882 + 3:-3]]))
def lay(c):                                                    # returns the cut mixture and the planted sound, at the loudness that gives a rise nearest 6.4 dB
    b = noise(N + 2 * HALF, rng); ph = rng.random(); t = tone(len(b), ph); w = np.zeros(len(b)); w[HALF:HALF + N] = 3.3 * c * EDGE; k = min(K, key=lambda k: abs(rise(np.clip(b + t + k * w, -1, 1)) - 6.4)); return .45 * np.clip(b + t + k * w, -1, 1), k * w, ph, k
def quality(y, s):                                             # as ../zufcho-phrase/clear.py: dB, planted sound against everything else, thirds of an octave from 170 to 3,400 Hz
    Y, T = np.fft.rfft(y[HALF:HALF + N]), np.fft.rfft(s[HALF:HALF + N]); f = np.fft.rfftfreq(N, 1 / R); o = []
    for c in np.geomspace(170, 3400, 14): m = (f > c / 1.122) & (f < c * 1.122); o.append(abs((Y[m] * T[m].conj()).sum()) ** 2 / (abs(Y[m]) ** 2).sum() / (abs(T[m]) ** 2).sum())
    m = np.mean(np.clip(o, 1e-3, .9999)); return 10 * np.log10(m / (1 - m))
def treat(y, ph): return undo(y, tone(len(y), ph), **FROZEN), less_tone(y, ph)
T = []; U = []                                                 # noise alone, 62 s in 20 pieces, same treatment
for i in range(20): b = noise(int(3.1 * R), rng); ph = rng.random(); u, v = treat(coders(.45 * np.clip(b + tone(len(b), ph), -1, 1), sys.argv[1]), ph); T.append(env(u)); U.append(env(v))
pick = [(int(rng.integers(20)), float(rng.uniform(.1, 2.7))) for _ in range(200)]; lim = max(comb(T[i], t) for i, t in pick); lim0 = max(comb(U[i], t) for i, t in pick); print(f"noise alone: highest of 200 stretches, undone {lim:.2f}, untreated {lim0:.2f}", flush=True)
for name, q in (("speech", S), ("noise", B)):
    good = ok = ok0 = 0; print(f"{name}: loudness in units of the noise; quality in dB, untreated and undone; stretches of 0.2 s above the limit, untreated and undone")
    for j, c in enumerate(q):
        y, s, ph, k = lay(c); u, v = treat(coders(y, sys.argv[1]), ph); a, b = quality(v, s), quality(u, s); ts = HALF / R + np.arange(0, 1.91, .05); n0, n1 = sum(comb(env(v), t) > lim0 for t in ts), sum(comb(env(u), t) > lim for t in ts)
        good += b - a >= 4; ok += n1 >= 2; ok0 += n0 >= 2; print(f"   {j + 1:2d}  x{k:<4g} {a:6.1f} {b:6.1f}  gain {b - a:+5.1f}   {n0:2d} {n1:2d}", flush=True)
    print(f"   gain of 4 dB or more: {good} of 10; pass the buzz rule: untreated {ok0}, undone {ok} of 10", flush=True)
