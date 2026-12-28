"""Test 1 of CHECKS.txt: is anything voice-like under the knocks of 12 June 2015 once the knocks are taken away?   PY -B knocks19.py SILERO.onnx FDR.npy > knocks19.txt
Uses common17.py of round 17 (reading, clips of the usual voice, speech detector, other voices)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../mnat-round17")
from common17 import *
from scipy.signal import stft, istft
from scipy.ndimage import median_filter, uniform_filter1d, maximum_filter1d
R = 16000; N = 1024; H = 128; F0 = 75 * 1.015 ** np.arange(104); L = 25; rms = lambda x: np.sqrt((x ** 2).mean())
def spec(x): return stft(x, R, "hann", N, N - H, boundary="zeros")[2]
def hold(Z): A = np.abs(Z); return np.minimum(A, median_filter(A, (1, 25)))                         # short cells fall to the middle value of 0.2 s
def clean(x): Z = spec(x); y = istft(Z * hold(Z) / (np.abs(Z) + 1e-12), R, "hann", N, N - H)[1]; return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
K = np.arange(1, 24)
def voicing(x):
    """highest mean over 0.2 s along the best path, its middle frame, and the path's pitches"""
    A = hold(spec(x)); e = A / (np.sqrt(uniform_filter1d(A ** 2, 27, axis=0)) + 1e-7); T = A.shape[1]; h = np.empty((T, len(F0)), "f4")
    for i, f in enumerate(F0):
        k = K[(K * f >= 250) & (K * f <= 1700)]; at = lambda q: (lambda b, w: e[b] * (1 - w)[:, None] + e[b + 1] * w[:, None])((q * N / R).astype(int), q * N / R % 1); h[:, i] = at(k * f).mean(0) - at((k + .5) * f).mean(0)
    s = h.copy(); back = []
    for _ in range(L - 1):
        p = np.zeros_like(s); p[1:] = s[:-1]; m = maximum_filter1d(p, 9, axis=1, mode="constant", cval=-9); back.append(p); s = h + m
    s[:L] = -9; t, i = np.unravel_index(s.argmax(), s.shape); v = float(s[t, i]) / L; path = [i]; a = t
    for p in back[::-1]:
        lo = max(0, path[-1] - 4); path.append(lo + int(p[a, lo:path[-1] + 5].argmax())); a -= 1
    return v, (t - L / 2) * H / R, F0[path[::-1]], s.max(1) / L
def noise_like(x, rng):
    f, t, Z = stft(x, R, "hann", 256, 192); q = np.sqrt(uniform_filter1d(np.abs(Z) ** 2, 7, axis=0)); w = stft(rng.normal(size=len(x)), R, "hann", 256, 192)[2]; y = istft(w / np.sqrt((np.abs(w) ** 2).mean()) * q, R, "hann", 256, 192)[1]; return y[:len(x)]
if __name__ == "__main__":
    rng = np.random.default_rng(19); S = seasons(); K12 = [(f, t) for f, t in S["12"].values()]; X = [dec(D + f) for f, _ in K12]; name = [f[-15:-4] for f, _ in K12]
    print(len(X), "sounds, %.1f s in all" % (sum(map(len, X)) / R)); null = [voicing(noise_like(x, rng))[0] for x in X for _ in range(10)]; line = max(null); print("noise with the same loudness: V middle %.3f, 95%% %.3f, highest = line %.3f" % (np.median(null), np.quantile(null, .95), line), flush=True)
    real = [voicing(x) for x in X]; o = np.argsort([-r[0] for r in real]); print("REAL SOUNDS over the line: %d of %d" % (sum(r[0] > line for r in real), len(X)))
    for j in o:
        v, t, p, s = real[j]; on = np.flatnonzero(s > line); print("   %s V %.3f at %.2f s, pitch %.0f to %.0f Hz (middle %.0f); moments over the line %.2f s in all; loudness %.1f dB" % (name[j], v, t, p.min(), p.max(), np.median(p), len(on) * H / R, 20 * np.log10(rms(X[j]))))
    bank2 = []; c2 = collections.defaultdict(list)
    for s in ("05", "07", "11", "13", "03", "14"):
        for f, t in S[s].values():
            if t in CH and len(t) == 1 and len(c2[t]) < 2: c2[t].append(f)
    for c in CH:
        for f in c2[c]: x = dec(D + f); e = np.convolve(x ** 2, np.ones(800) / 800, "same"); i = np.flatnonzero(e > e.max() * .003); bank2.append((c, x[i[0]:i[-1] + 1]))
    print("CLIPS OF THE USUAL VOICE:", len(bank2), "| by themselves over the line:", sum(voicing(np.pad(x / rms(x) * .05, R // 4))[0] > line for _, x in bank2)); V = [("other", v) for v in voices(sys.argv[2])]; vad = Vad(sys.argv[1]); long = [x for x in X if len(x) > 1.2 * R]
    print("detector after the removal, real sounds over 0.1:", sorted(((round(vad(clean(x))[0], 2), n) for x, n in zip(X, name)), reverse=True)[:6], flush=True)
    for what, B in (("usual voice", bank2), ("other voices", V)):
        for lev in (0, -10, -20, -30):
            n = d = 0; miss = []
            for c, t in B:
                x = long[rng.integers(len(long))]; t = t[:len(x) - R // 10]; p = rng.integers(0, len(x) - len(t)); y = x.copy(); y[p:p + len(t)] += t / rms(t) * rms(x) * 10 ** (lev / 20); s = voicing(y)[3]; a, b = p // H, (p + len(t)) // H + L; ok = s[a:b].max() > line; n += ok; d += vad(clean(y))[0] > .1
                if not ok: miss.append(c)
            print("   %s under the knocks at %d dB: found by voicing %d of %d, by the detector %d | missed %s" % (what, lev, n, len(B), d, "".join(m[0] for m in miss)), flush=True)
