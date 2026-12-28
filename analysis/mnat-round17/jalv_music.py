"""Test 6 of CHECKS.txt: are JALVINSACH's two sounds music?   PY -B jalv_music.py J TUNES > jalv_music.txt    J: A.npy and B.npy of analysis/jalvinsach-layers; TUNES: saints, joy, greensleeves, fdr, alsavoice .npy at 44,100"""
import sys, glob; from common17 import *
from scipy.signal import butter, sosfiltfilt
R = 48000; J, Y = sys.argv[1:3]; rng = np.random.default_rng(6); so = butter(3, [60, 6000], "bandpass", fs=R, output="sos"); L = 60 * R; one = P + "one-offs/"; arch = P + "archive-org/unfavorablesemicircle_201912/youtube2/"
two = lambda x: np.sign(sosfiltfilt(so, x) + 1e-12)
def notes(x, N=16384, H=4096):
    w = np.hanning(N); fr = np.fft.rfftfreq(N, 1 / R); lo, hi = np.searchsorted(fr, [100, 2000]); G = []
    for a in range(0, len(x) - N, H):
        m = np.abs(np.fft.rfft(x[a:a + N] * w)); d = np.log(m + 1e-9); k = np.arange(lo, hi); k = k[(m[k] > m[k - 1]) & (m[k] >= m[k + 1]) & (m[k] > 6 * np.median(m[lo:hi]))]; k = k[np.argsort(-m[k])][:25]; p = k + (d[k - 1] - d[k + 1]) / (2 * (d[k - 1] - 2 * d[k] + d[k + 1])); g = []
        for f, v in zip(p * R / N, m[k]):
            if not any(abs(1200 * np.log2(f / (q * n))) < 20 for q, u in g for n in range(2, 9) if u > .5 * v): g.append((f, v))
        G.append(g)
    out = []                                                   # steady: the same pitch within 15 cents in this moment and the two after it
    for i in range(len(G) - 2):
        for f, v in G[i]:
            if all(any(abs(1200 * np.log2(f / q)) < 15 for q, _ in G[i + j]) for j in (1, 2)): out.append((f, v))
    return np.array(out).reshape(-1, 2)
def scale(x):
    n = notes(x)
    if len(n) < 20: return 0., 0, len(n)
    s = 12 * np.log2(n[:, 0] / 440); v = np.sqrt(n[:, 1]); z = (v * np.exp(2j * np.pi * s)).sum() / v.sum(); c = np.round(s - np.angle(z) / 2 / np.pi).astype(int) % 12; h = np.bincount(c, v, minlength=12) / v.sum(); return float(abs(z)), int((h > .05).sum()), len(n)
def beat(x, N=2048, H=480):
    w = np.hanning(N); M = np.array([np.abs(np.fft.rfft(x[a:a + N] * w))[4:260] for a in range(0, len(x) - N, H)]); d = np.maximum(0, np.diff(np.log(M + 1e-3), axis=0)).sum(1); d = d - np.convolve(d, np.ones(100) / 100, "same")
    ac = lambda v: max(float(v[:-k] @ v[k:]) / float(v @ v + 1e-9) for k in range(25, 201)); q = len(d) // 100; return ac(d) / np.quantile([ac(np.concatenate([d[100 * i:100 * i + 100] for i in rng.permutation(q)])) for _ in range(20)], .95)
def feats(x): r, n, k = scale(x); return [r, n / 12, np.log(beat(x) + 1e-6)], k
def get(f, side=None, ss=0, t=None): return dec(glob.glob(f)[0], R, side, ss, t)
tune = lambda n: resample_poly(np.load(Y + "/" + n + ".npy").astype(float).ravel(), 160, 147); m = []; o = []
def add(lst, name, x, k=9):
    n = 0
    for a in range(0, max(1, len(x) - L // 2), L):
        p = x[a:a + L]
        if len(p) >= L // 2 and p.std() > 1e-5 and n < k: lst.append((name, two(p))); n += 1
add(m, "DELOCK", get(one + "first-channel/*DELOCK*", ss=20, t=200), 3); add(m, "RETIO", get(one + "second-channel/RETIO*", t=240), 4)
y = dec(one + "ot-channel/LOYAL.webm", 8000, None, 0, 2160); y = np.interp(np.arange(0, len(y) - 1, 12.1 * 8000 / R), np.arange(len(y)), y); add(m, "LOYAL", y, 3)
for n in ("saints", "joy", "greensleeves"): add(m, n, tune(n), 1)
for s, t in list(seasons()["15"].values())[:4]: add(o, "s15-" + s[-15:-9], np.tile(dec(D + s, R), 1)[:L], 1)
for n, f, sd, ss in (("WINGSET", "second-channel/WINGSET*", None, 0), ("LIMIT", "second-channel/LIMIT*.webm", 0, 774), ("HULL", "second-channel/*HULL*", None, 0), ("LANYARD", "second-channel/*LANYARD*", None, 0), ("LOCK", "first-channel/*LOCK-P5*", 0, 600), ("LONE", "second-channel/LONE*", None, 0), ("REDLOC", "second-channel/REDLOC*", None, 0)): add(o, n, get(one + f, sd, ss, 60), 1)
add(o, "FEND", get(arch + "FEND 0-*", None, 60, 60), 1); add(o, "speech", tune("fdr"), 1); add(o, "voices", tune("alsavoice"), 1)
print("music", len(m), sorted({n for n, _ in m}), "\nother", len(o), sorted({n for n, _ in o}))
T = [(1, n, *feats(x)) for n, x in m] + [(0, n, *feats(x)) for n, x in o]
for c, n, f, k in T: print("  %s %-12s scale %.2f, steps in use %d, beat against chance %.2f, steady pitches %d" % ("music" if c else "other", n, f[0], round(f[1] * 12), np.exp(f[2]), k))
X = np.array([t[2] for t in T]); c = np.array([t[0] for t in T]); names = [t[1] for t in T]; ms = sorted({n for n, k in zip(names, c) if k}); os_ = sorted({n for n, k in zip(names, c) if not k}); half = set(ms[::2]) | set(os_[::2]); tr = np.array([n in half for n in names])
def fit(X, c): a, b = X[c == 1], X[c == 0]; S = np.cov((a - a.mean(0)).T) + np.cov((b - b.mean(0)).T) + 1e-3 * np.eye(3); w = np.linalg.solve(S, a.mean(0) - b.mean(0)); return w, w @ (a.mean(0) + b.mean(0)) / 2
w, t = fit(X[tr], c[tr]); r1 = ((X[~tr] @ w > t) == c[~tr]); w2, t2 = fit(X[~tr], c[~tr]); r2 = ((X[tr] @ w2 > t2) == c[tr]); print("right on the other half: %d of %d; with the halves exchanged %d of %d" % (r1.sum(), len(r1), r2.sum(), len(r2)))
for nm, x in (("A", np.load(J + "/A.npy")[84270:84270 + 67 * R]), ("B", np.load(J + "/B.npy")[23:])):
    for a in range(0, len(x) - L // 2, L): f, k = feats(two(x[a:a + L].astype(float))); print("  %s from %d s: scale %.2f, steps in use %d, beat %.2f, steady pitches %d -> %s / %s" % (nm, a // R, f[0], round(f[1] * 12), np.exp(f[2]), k, "music" if np.array(f) @ w > t else "no music", "music" if np.array(f) @ w2 > t2 else "no music"))
