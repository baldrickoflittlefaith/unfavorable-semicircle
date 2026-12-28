"""Test 4 of CHECKS.txt.   PY -B limit19.py > limit19.txt"""
import os, resource, subprocess, sys, tempfile, numpy as np
from scipy.signal import butter, sosfiltfilt, stft
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); P = os.path.dirname(os.path.abspath(__file__)) + "/../../"; R = 44100; O = P + "one-offs/second-channel/"; F = O + "LIMIT-lWOQ1qEzM0c.webm"; H = 882; BW = butter(4, [200, 4000], "bandpass", fs=R, output="sos")
def dec(f, a, t): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % a, "-t", "%.4f" % t, "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype(float)
T = {"1": (774.8, 15.35, 0), "5": (1073.5, 17.1, 0), "7": (1412.75, 6.3, 0), "9": (1439.05, 14.85, 0), "13": (2573.35, 30.45, 1), "16r1": (2657.75, 29.35, 1), "16r2": (2689.95, 32.9, 1), "16r3": (2725.6, 19.4, 1), "17": (2752.9, 65.8, 1), "18": (2828.15, 8.85, 1), "23": (3390.7, 17.1, 0)}
def feat(x):
    Z = np.abs(stft(x, R, "hann", 2048, 2048 - H)[2]) ** 2; f = np.arange(1025) * R / 2048; e = np.geomspace(60, 8000, 61); B = np.array([Z[max(1, int(a / f[1])):max(int(a / f[1]) + 2, int(b / f[1]) + 1)].mean(0) for a, b in zip(e, e[1:])]); on = 10 * np.log10(Z.sum(0) + 1e-14) > 10 * np.log10(Z.sum(0).max()) - 45; L = 10 * np.log10(B + 1e-12); L = np.maximum(L, L[:, on].max() - 80); w = np.ones(101); n = np.convolve(on, w, "same") + 1e-9; m = np.array([np.convolve(q * on, w, "same") for q in L]) / n; return (L - m) * on
def lay(A, B, least):
    """likeness at every shift with at least `least` steps in common"""
    a, b = A.shape[1], B.shape[1]; o = {}
    for s in range(-(a - least), b - least + 1):
        i0, i1 = max(0, -s), min(a, b - s)
        if i1 - i0 >= least: p, q = A[:, i0:i1], B[:, i0 + s:i1 + s]; o[s] = (p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum() + 1e-9)
    return o
def pair(n1, n2, least=500):
    A, B = FE[n1], FE[n2]; least = min(least, int(.8 * min(A.shape[1], B.shape[1]))); o = lay(A, B, least); s = max(o, key=o.get); two = max(v for k, v in o.items() if abs(k - s) > 10); back = max(lay(A[:, ::-1], B, least).values()); d = T[n2][0] - T[n1][0] + s * H / R
    a, b = X[n1], X[n2]; w = []; sh = int(s * H)
    for t in range(max(0, -sh) + R // 4, min(len(a), len(b) - sh) - R - R // 4, R):
        p, q = a[t:t + R], b[t + sh - H:t + sh + R + H]
        if len(q) == R + 2 * H and p.std() > 1e-4: c = np.fft.irfft(np.fft.rfft(q, 1 << 17) * np.conj(np.fft.rfft(p, 1 << 17)))[:2 * H + 1]; e = np.cumsum(np.r_[0, q * q]); w.append(np.abs(c / np.sqrt((e[R:] - e[:-R]) * (p @ p) + 1e-12)).max())
    com = (min(A.shape[1], B.shape[1] - s) - max(0, -s)) * H / R; v = "RETURNS" if o[s] >= .5 and o[s] - two >= .2 and back < o[s] / 2 and com >= 9.9 else "-"
    print("  %-5s %-5s likeness %.3f, next best elsewhere %.3f, one backwards %.3f, common %.1f s, %.3f s later | waves, middle %.2f, highest %.2f | %s" % (n1, n2, o[s], two, back, com, d, np.median(w) if w else np.nan, max(w) if w else np.nan, v), flush=True)
print("A. DOES A PASSAGE RETURN?"); X, FE = {}, {}
for n, (a, t, c) in T.items(): x = dec(F, a, t)[:, c]; FE[n] = feat(x); X[n] = sosfiltfilt(BW, x)
print(" known pair"); pair("5", "23"); print(" mnat's pair, and the others with the tone of 388 Hz")
for p in (("16r2", "16r3"), ("16r1", "16r2"), ("16r1", "16r3"), ("13", "16r1"), ("13", "16r2"), ("13", "17"), ("16r1", "17"), ("16r2", "17"), ("16r3", "17"), ("17", "18")): pair(*p)
print(" ten pairs of different sounds")
for p in (("1", "5"), ("1", "9"), ("5", "9"), ("7", "9"), ("1", "23"), ("9", "23"), ("1", "13"), ("5", "16r2"), ("9", "16r3"), ("7", "17")): pair(*p)
print("\nB. THE COURSE OF THE AGREEMENT WITHIN A STEP OF 2,048"); rng = np.random.default_rng(4); N = 4096; ST = 2048; u = (np.arange(N) + .5) / N
WIN = {"Paulstretch": None, "(1-x2)^1.25": (1 - (2 * u - 1) ** 2) ** 1.25, "Hann": np.sin(np.pi * u) ** 2, "sine": np.sin(np.pi * u), "straight": np.ones(N)}
def made(x, kind):
    if kind == "Paulstretch": sys.path.insert(0, P + "analysis/stretching"); from make import paul; return paul(x, 1.0001, ST, rng).astype(float)
    w = WIN[kind]; y = np.zeros(len(x) + N); g = np.zeros(len(x) + N)
    for a in range(0, len(x) - N, ST): Q = np.fft.rfft(x[a:a + N] * w); y[a:a + N] += np.fft.irfft(np.abs(Q) * np.exp(2j * np.pi * rng.random(len(Q))), N) * w; g[a:a + N] += w * w
    return (y / np.maximum(g, .05 * g.max()))[:len(x)]
def vorbis(x):
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as d: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "104k", d + "/c.webm"], input=x.astype("<f4").tobytes(), check=True); return dec(d + "/c.webm", 0, 60)[:, 0]
def course(a, b):
    """agreement of short spectra by 16 places in the step; turned so that its first beat is at place 0; mean 0"""
    n, h = 1024, 128; m = min(len(a), len(b)); w = np.hanning(n); i = np.arange(0, m - n, h)[:, None] + np.arange(n); f = lambda x: np.log10(np.abs(np.fft.rfft(x[i] * w))[:, 5:90] ** 2 + 1e-9); A, B = f(a), f(b); k = np.ones(9) / 9; sm = lambda M: M - np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 1, M); A, B = sm(A), sm(B); r = (A * B).sum(1) / np.sqrt((A ** 2).sum(1) * (B ** 2).sum(1) + 1e-9); c = np.array([r[j::16].mean() for j in range(16)]); z = np.fft.rfft(c - c.mean()); ph = np.angle(z[1]); z *= np.exp(-1j * ph * np.arange(9)); return np.fft.irfft(z, 16)
SRC = [("♐CRIMP-Oh5MZWl2S8o", "", 60), ("♐GOLDEN-c2kTtzjAtf8", "", 60), ("♐HARVEST-Zi0Xvn2AeFc", "", 60), ("JALVINSACH-H1YIGZS9Ozs", "", 60), ("LONE-k_HC_6gdnxk", "", 20), ("LOVE-y7FTAXLzWzg", "", 60), ("♐RAPID-kvNPLt9dp_8", "", 30), ("♐RECOVER-On5s_K6u104", "", 20), ("REDLOC-xYmtkMeqjxk", "", 60), ("RELOCK-9pV9mwnaeVA", "", 60), ("♐HULL-td2T8X1V8P4", "", 3), ("ZUFCHO-VVUJIxHRHUU", "", 3)]
C = {k: [] for k in WIN}
for n, pre, at in SRC:
    x = dec(O + pre + n + ".webm", at, 15); x = x[:, int((x ** 2).mean(0).argmax())] if len(x) else x
    if len(x) < 5 * R or x.std() < 1e-4: print("  left out, too short or silent:", n); continue
    x = x / np.abs(x).max() * .3
    for k in WIN: C[k].append(course(vorbis(made(x, k)), vorbis(made(x, k))))
C = {k: np.array(v) for k, v in C.items()}; ok = tot = 0; K = list(C)
for k in K:
    hit = []
    for i in range(len(C[k])): D = {j: ((C[k][i] - (np.delete(C[j], i, 0) if j == k else C[j]).mean(0)) ** 2).sum() for j in K}; hit.append(min(D, key=D.get))
    ok += sum(h == k for h in hit); tot += len(hit); print("  made with %-12s named rightly %d of %d (%s); height of the beat %.3f (%.3f to %.3f)" % (k, sum(h == k for h in hit), len(hit), ", ".join("%s %d" % (j, hit.count(j)) for j in K), np.ptp(C[k].mean(0)), min(np.ptp(q) for q in C[k]), max(np.ptp(q) for q in C[k])))
print("  named rightly in all: %d of %d (80%% asked)" % (ok, tot)); LAG = [550, 440, 660, 770, 660, 440]; S6 = ((774.8, 15.35), (884.25, 15.1), (904.25, 18.15), (1051.1, 15.35), (1073.5, 17.1), (1251.4, 15.65))
for i, (t, d) in enumerate(S6):
    a, b = dec(F, t + .3, d - .8)[:, 0], dec(F, t + 2317.2 + .3 + LAG[i] / R, d - .8)[:, 0]; c = course(a, b); D = {j: ((c - C[j].mean(0)) ** 2).sum() for j in K}; print("  real pair %d: height of the beat %.3f, nearest %s, then %s" % (i + 1, np.ptp(c), *sorted(D, key=D.get)[:2]))
