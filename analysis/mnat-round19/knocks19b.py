"""Test 1b of CHECKS.txt.   PY -B knocks19b.py clips|all FDR.npy > knocks19b.txt      clips: only the clips by themselves and the made noise"""
from knocks19 import *
N2 = 640; F0 = 70 * 1.015 ** np.arange(109); L = 25; NF = 4096
def rows(x):
    Z = stft(x, R, "hann", N2, N2 - H, NF, boundary="zeros")[2]; A = np.abs(Z); P = A ** 2; e = A / (np.sqrt(uniform_filter1d(P, 103, axis=0)) + 1e-7); T = A.shape[1]; h = np.empty((T, len(F0)), "f4")
    for i, f in enumerate(F0):
        k = K[(K * f >= 150) & (K * f <= 1700)][:12]; at = lambda q: e[np.rint(q * NF / R).astype(int)]; h[:, i] = at(k * f).mean(0) - at((k + .5) * f).mean(0)
    l = 10 * np.log10(P[38:436].sum(0) + 1e-14); bad = l > median_filter(l, 51) + 10; bad = maximum_filter1d(bad.astype(int), 5) > 0; bad |= l < -110; return h, bad
def score(x, M, SD):
    h, bad = rows(x); h = (h - M) / SD; h[bad] = 0; s = h.copy(); back = []
    for _ in range(L - 1): p = np.zeros_like(s); p[1:] = s[:-1]; back.append(p); s = h + maximum_filter1d(p, 5, axis=1, mode="constant", cval=-99)
    s[:L] = -99; t, i = np.unravel_index(s.argmax(), s.shape); path = [i]; a = t
    for p in back[::-1]: lo = max(0, path[-1] - 2); path.append(lo + int(p[a, lo:path[-1] + 3].argmax())); a -= 1
    return float(s[t, i]) / L, (t - L / 2) * H / R, F0[path[::-1]], s.max(1) / L, bad.mean()
def disorder(x, rng, n=R // 4):
    o = np.zeros(len(x) + n); w = np.hanning(n); x = np.pad(x, (0, n))
    for a in range(0, len(x) - n, n // 2): F = np.fft.rfft(x[a:a + n] * w); o[a:a + n] += np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * rng.random(len(F))), n)
    return o[:len(x) - n]
if __name__ == "__main__":
    rng = np.random.default_rng(20); S = seasons(); K12 = list(S["12"].values()); X = [dec(D + f) for f, _ in K12]; name = [f[-15:-4] for f, _ in K12]
    q = [rows(noise_like(x, rng)) for x in X for _ in range(2)]; h = np.concatenate([a[~b] for a, b in q]); M, SD = h.mean(0), h.std(0); null = [score(noise_like(x, rng), M, SD)[0] for x in X for _ in range(10)]; line = max(null); print("made noise: middle %.2f, 95%% %.2f, highest = line %.2f spreads" % (np.median(null), np.quantile(null, .95), line))
    c2 = collections.defaultdict(list); clips = []
    for s in ("05", "07", "11", "13", "03", "14"):
        for f, t in S[s].values():
            if t in CH and len(t) == 1 and len(c2[t]) < 2: c2[t].append(f)
    for c in CH:
        for f in c2[c]: x = dec(D + f); e = np.convolve(x ** 2, np.ones(800) / 800, "same"); i = np.flatnonzero(e > e.max() * .003); clips.append((c, x[i[0]:i[-1] + 1]))
    alone = [(c, score(np.pad(x / rms(x) * .05, R // 4) + rng.normal(size=len(x) + R // 2) * 1e-4, M, SD)) for c, x in clips]; print("clips by themselves over the line: %d of %d | under it: %s | middle pitch %.0f Hz" % (sum(s[0] > line for _, s in alone), len(alone), " ".join("%s %.2f" % (c, s[0]) for c, s in alone if s[0] <= line), np.median([np.median(s[2]) for _, s in alone])), flush=True)
    if sys.argv[1] == "clips": sys.exit()
    print("REAL SOUNDS"); real = [score(x, M, SD) for x in X]; own = [max(score(disorder(x, rng), M, SD)[0] for _ in range(10)) for x in X]
    for j in np.argsort([-r[0] for r in real]): v, t, p, s, b = real[j]; print("   %s V %.2f at %.2f s, pitch %.0f to %.0f Hz | disordered, highest of 10: %.2f | knocks cut out %.0f%% of the time%s" % (name[j], v, t, p.min(), p.max(), own[j], 100 * b, " | OVER BOTH" if v > max(line, own[j]) else ""))
    print("over the noise line: %d; over both: %d; disordered copies over the noise line: %d" % (sum(r[0] > line for r in real), sum(r[0] > max(line, o) for r, o in zip(real, own)), sum(o > line for o in own)), flush=True)
    long = [j for j, x in enumerate(X) if len(x) > 1.2 * R]
    for what, B in (("usual voice", clips), ("other voices", [("other", v) for v in voices(sys.argv[2])])):
        for lev in (0, -10, -20, -30):
            n = 0; miss = []
            for c, t in B:
                j = long[rng.integers(len(long))]; x = X[j]; t = t[:len(x) - R // 10]; p = rng.integers(0, len(x) - len(t)); y = x.copy(); y[p:p + len(t)] += t / rms(t) * rms(x) * 10 ** (lev / 20); s = score(y, M, SD)[3]; w = score(x, M, SD)[3]; a, b = p // H, (p + len(t)) // H + L; ok = s[a:b].max() > max(line, own[j], w[a:b].max() + .1); n += ok
                if not ok: miss.append(c[0])
            print("   %s at %d dB: found %d of %d | missed %s" % (what, lev, n, len(B), "".join(miss)), flush=True)
