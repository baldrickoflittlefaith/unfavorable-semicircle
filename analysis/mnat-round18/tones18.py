"""tones18.py: test B3. Steady lines in SLIM, DIAGONAL, HULL and LOYAL: do they switch like signs? Marks in CHECKS.txt.   python -B tones18.py > tones18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s
from scipy.ndimage import median_filter
R = 44100; NW = 2048; HOP = 441; rng = np.random.default_rng(18); w = np.hanning(NW).astype("f4")
def stft(x):
    n = (len(x) - NW) // HOP + 1; o = np.empty((n, 1000), "f4")
    for a in range(0, n, 2000):
        i = np.arange(a, min(n, a + 2000)); o[a:a + len(i)] = 20 * np.log10(np.abs(np.fft.rfft(x[i[:, None] * HOP + np.arange(NW)] * w, axis=1))[:, :1000] + 1e-7)
    return o
def lines(D):
    """bins whose middle strength over 2 s is 10 dB over that of the 60 bins around them: (bin, first block, last block)"""
    n = len(D) // 200; M = np.stack([np.quantile(D[i * 200:(i + 1) * 200], .7, axis=0) for i in range(n)]); E = M - median_filter(M, (1, 61), mode="nearest"); o = []
    for b in range(3, 990):
        k = np.flatnonzero((E[:, b] >= 10) & (E[:, b] >= E[:, b - 1]) & (E[:, b] >= E[:, b + 1]))
        for g in (np.split(k, np.flatnonzero(np.diff(k) > 1) + 1) if len(k) else []): o.append((b, int(g[0]), int(g[-1]) + 1, float(E[g, b].max())))
    return o
def signs(t):
    """strength of one line every 10 ms -> (levels apart, changes, unit in ms, error, chance) or None"""
    lo, hi = np.quantile(t, (.1, .9))
    for _ in range(20):
        c = (lo + hi) / 2; a, b = t[t < c], t[t >= c]
        if not len(a) or not len(b): return None
        lo, hi = a.mean(), b.mean()
    if hi - lo < 6 or min(len(a), len(b)) < .1 * len(t): return None
    on = median_filter((t >= c).astype(int), 5); e = np.flatnonzero(np.diff(on)); L = np.diff(e) * 1.
    if len(L) < 10: return None
    U = np.arange(4, max(5, np.quantile(L, .4) * 1.2), .25)
    def score(L):
        q = np.maximum(1, np.round(L[:, None] / U)); z = (np.abs(L[:, None] - q * U) / U).mean(0); z = np.where(U >= np.quantile(L, .1) * .6, z, 9); i = int(z.argmin()); return float(z[i]), float(U[i])
    v, u = score(L); r = [score(L * rng.uniform(.75, 1.25, len(L)))[0] for _ in range(200)]; return hi - lo, len(L), u * 10, v, float(np.mean(np.array(r) <= v))
def search(D, keep=None):
    o = []
    for b, a, z, h in lines(D):
        if keep and abs(b - keep) > 1: continue
        t = D[a * 200:z * 200, max(0, b - 1):b + 2].max(1); q = signs(t); o.append((b, a, z, h, q))
    return o
good = lambda q: q is not None and q[1] >= 10 and q[3] < .15 and q[4] < .05
M = {"A": ".-", "R": ".-.", "S": "...", "O": "---", "N": "-.", "E": ".", "T": "-", "I": "..", "L": ".-..", "D": "-.."}
def key(morse, n, unit):
    k = []
    while len(k) < n:
        if morse:
            for c in M[rng.choice(list(M))]: k += [1] * (1 if c == "." else 3) + [0]
            k += [0, 0]
        else: k += [int(rng.integers(2))]
    return np.repeat(np.array(k[:n], float), unit)
if __name__ == "__main__":
    X = {}
    for n in ("♐SLIM 0", "♐SLIM 1", "♐DIAGONAL", "♐HULL", "LOYAL"):
        f = [i for i in s.items() if i[0].startswith(n)][0][1]; x = np.concatenate([v for _, v in s.stream(f)]); X[n] = [x[:, 0]] if np.abs(x[:, 0] - x[:, 1]).max() < 1e-4 else [x[:, 0], x[:, 1]]
    for n, sides in ([("LOYAL", X["LOYAL"])] if sys.argv[1:] == ["rest"] else X.items()):   # "rest": LOYAL and the control only (the first run stopped there for want of memory)
        for j, x in enumerate(sides):
            D = stft(x); r = search(D); g = [q for q in r if good(q[4])]; k = [q for q in r if q[4]]
            print("%s %s: %d lines of 2 s or more, %d change between two levels, %d like signs" % (n[1:] if n[0] == "♐" else n, "one side" if len(sides) == 1 else ("left", "right")[j], len(r), len(k), len(g)), flush=True)
            for b, a, z, h, q in sorted(g, key=lambda v: v[4][3])[:6]: print("     %.0f Hz, %d to %d s, %.0f dB: levels %.0f dB apart, %d changes, unit %.0f ms, error %.3f, chance %.3f" % (b * R / NW, a * 2, z * 2, h, *q))
            for b, a, z, h, q in sorted(r, key=lambda v: v[1] - v[2])[:4]: print("     longest: %.0f Hz, %d to %d s, %.0f dB" % (b * R / NW, a * 2, z * 2, h))
            if n == "LOYAL": b = round(1066 * NW / R); E = np.median(D[:, b - 30:b + 31], 0); print("     at 1,066 Hz: %.1f dB over the 60 bins around it; lines of 2 s within 20 Hz: %d, longest %d s" % (E[29:32].max() - np.median(E), sum(abs(v[0] - b) <= 1 for v in r), max([0] + [2 * (v[2] - v[1]) for v in r if abs(v[0] - b) <= 1])))
    ok = 0; F = 0
    for i in range(40):
        n = list(X)[i % 5]; x = X[n][i % len(X[n])]; L = 40 * R; a = int(rng.integers(0, max(1, len(x) - L))); y = x[a:a + L].astype("f8").copy(); u = int(rng.integers(int(.06 * R), int(.25 * R))); k = key(i % 2 == 0, len(y) // u + 1, u)[:len(y)]; f = rng.uniform(300, 4000); b = round(f * NW / R); D = stft(y); base = np.median(D[:, max(0, b - 30):b + 31]); t = np.sin(2 * np.pi * f * np.arange(len(y)) / R); c = np.median(stft(t[:R])[:, b]); y += t * k * 10 ** ((base + 16 - c) / 20); y = np.clip(y, -1, 1) if np.abs(x).max() <= 1.001 else y
        r = search(stft(y), b); h = any(good(q[4]) for q in r); ok += h; F += not r
    print("control: planted signals (Morse and random on-off, units 60 to 250 ms, about 10 to 16 dB over the surroundings) found: %d of 40; in %d no line was seen at all" % (ok, F))
