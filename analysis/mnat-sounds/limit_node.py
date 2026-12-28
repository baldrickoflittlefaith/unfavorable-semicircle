"""Claim B. LIMIT 13:04.5 against 51:41.715, every pair of LIMIT's sounds, and NODE's squeal against LIMIT. Usage: python -B limit_node.py > limit_node.txt   (project folder; 30 minutes; under 1 GB)"""
import subprocess, numpy as np
from scipy.signal import fftconvolve, stft
L = "one-offs/second-channel/LIMIT-lWOQ1qEzM0c.webm"; N = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"; R = 16000
def snd(f, s, t, ch=None): af = ["-ac", "1"] if ch is None else ["-af", f"pan=mono|c0=c{ch}"]; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-t", str(t), "-i", f, "-map", "0:a:0", *af, "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)
spec = lambda x: np.abs(np.fft.rfft(x * np.hanning(len(x)))); cor = lambda a, b: float(np.corrcoef(a, b)[0, 1])
print("B1. 13:04.500 against 51:41.715, left channel: window, wave likeness, spectrum likeness (0 to 8,000 Hz)")
for w in (.05, .1, .2, .25, .5, 1, 2): a, b = snd(L, 784.5, w, 0), snd(L, 3101.715, w, 0); print(f"   {w} s: {cor(a, b):+.3f}  {cor(spec(a), spec(b)):.3f}")
S = [(774.8, 15.3, 0), (884.25, 15.1, 0), (904.25, 18.1, 0), (1051.1, 15.3, 0), (1073.5, 17.1, 0), (1251.4, 15.6, 0), (1412.75, 6.3, 0), (1421.6, 6.8, 0), (1439.05, 14.8, 0), (1465.75, 5.5, 0), (1476.55, 4.8, 0), (2181.15, 60, 0), (2573.45, 30.2, 1), (2627.05, 4, 1), (2634.35, 3.9, 1), (2657.75, 87.2, 1), (2752.9, 65.6, 1), (2828.15, 8.8, 1), (3092.05, 15.3, 0), (3201.45, 15.1, 0), (3221.45, 18.1, 0), (3368.3, 15.3, 0), (3390.7, 17.1, 0), (3568.65, 15.5, 0)]
X = [snd(L, s, t, c) for s, t, c in S]
print("B2. The same measure, windows of 0.5 s every second: a sound against its return at the same moment; against every other of LIMIT's 24 sounds at any two moments")
pairs = [cor(spec(X[i][k:k + 8000]), spec(X[i + 18][k:k + 8000])) for i in range(6) for k in range(0, min(len(X[i]), len(X[i + 18])) - 8000, R)]
W = [(i, spec(x[k:k + 8000])) for i, x in enumerate(X) for k in range(0, len(x) - 8000, R) if x[k:k + 8000].std() > .1 * x.std()]; M = np.array([w[1] for w in W]); M = (M - M.mean(1, keepdims=True)) / M.std(1, keepdims=True) / M.shape[1] ** .5; G = M @ M.T; I = np.array([w[0] for w in W]); oth = (np.subtract.outer(I, I) % 18 != 0) & (np.subtract.outer(I, I) > 0); v = G[oth]
print(f"   return: middle {np.median(pairs):.3f}, 10% {np.quantile(pairs, .1):.3f}, highest {max(pairs):.3f} ({len(pairs)}) | other sounds: middle {np.median(v):.3f}, 99% {np.quantile(v, .99):.3f}, highest {v.max():.3f}, share of 0.928 or more {100 * (v >= .928).mean():.3f}% ({len(v)})")
BPO = 24; ed = 80 * 2 ** (np.arange(0, 6.5 * BPO + 1) / BPO); HOP = 256
def lg(x):
    q, t, Z = stft(x, R, nperseg=2048, noverlap=2048 - HOP); A = np.abs(Z) ** 2; cs = np.vstack([np.zeros(A.shape[1]), np.cumsum(A, 0)]); hz = q[1]
    f = lambda e: np.array([np.interp(e / hz + .5, np.arange(len(cs)), cs[:, k]) for k in range(cs.shape[1])]).T
    return np.log(np.maximum(np.diff(f(np.minimum(ed, 7900)), axis=0), 0) / np.diff(ed)[:, None] + 1e-9)
def ncc(p, Y):                  # pattern p (bands x frames) on Y, same bands
    p = p - p.mean(); n = p.size; T = p.shape[1]
    if Y.shape[1] < T + 2: Y, p, T = p, Y - Y.mean(), Y.shape[1]
    if Y.shape[1] < T: return -1, 0
    num = fftconvolve(Y, p[::-1, ::-1], "valid")[0]; c1 = np.r_[0, np.cumsum(Y.sum(0))]; c2 = np.r_[0, np.cumsum((Y ** 2).sum(0))]; m = c1[T:] - c1[:-T]; e = c2[T:] - c2[:-T] - m * m / n; r = np.where(e > .1 * np.median(e) + 1e-6, num / np.sqrt(np.maximum(e, 1e-9) * (p ** 2).sum()), 0); return float(r.max()), int(r.argmax())
def warp(P, u):                 # u times as fast
    T = max(8, int(P.shape[1] / u)); i = np.linspace(0, P.shape[1] - 1.001, T); a = i.astype(int); w = i - a; return P[:, a] * (1 - w) + P[:, a + 1] * w
def search(P, Ys, pitch):
    best = (-1,)
    for u in np.exp(np.arange(np.log(.25), np.log(4) + 1e-9, .02 if pitch else .05)):
        Q = warp(P, u); s = int(round(BPO * np.log2(u))) if pitch else 0
        for j, Y in enumerate(Ys):
            q, y = (Q[:len(Q) - s], Y[s:]) if s >= 0 else (Q[-s:], Y[:s]); r = ncc(q, y); best = max(best, (round(r[0], 3), round(float(u), 3), j + 1, round(r[1] * HOP / R, 1)))
    return best
sq = lg(snd(N, 483.8, 3.0)); LY = [lg(x) for x in X]; sec = sum(len(x) for x in X) / R
print("B3. NODE's squeal (8:04) by spectrogram, 24 bands an octave, speeds 1/4 to 4 (steps of 2%, pitch with speed) and stretched in time only (steps of 5%): likeness, speed, sound or piece, second")
import glob
O = {"LIMIT": LY}
for n in ("BRING", "UPRIGHT", "WINGSET", "LANYARD", "RECOVER", "JALVINSACH", "LONE", "MOTH"):
    g = sorted(glob.glob(f"one-offs/second-channel/*{n}*.webm") + glob.glob(f"one-offs/second-channel/*{n}*.mp4"))
    if g:
        y = [snd(g[0], s, 60) for s in range(0, 540, 60)]; y = [v for v in y if len(v) > 5 * R and np.abs(v).max() > .001]
        if y: O[n] = [lg(v) for v in y]
for n, Y in O.items(): print(f"   {n:11s} pitch with speed {search(sq, Y, 1)}, backwards {search(sq[:, ::-1], Y, 1)} | time only {search(sq, Y, 0)}, backwards {search(sq[:, ::-1], Y, 0)}", flush=True)
rg = np.random.default_rng(1); x = X[0].copy(); y = snd(N, 483.8, 3.0); z = np.interp(np.arange(0, len(y) - 1, 1 / 1.6), np.arange(len(y)), y); z = z * x[60000:60000 + len(z)].std() / z.std(); x[60000:60000 + len(z)] += z
print("   planted by us in LIMIT's sound 1 at 0.625 of its speed, equal level, at 3.75 s:", search(sq, [lg(x)], 1), "| LIMIT's sound 1 looked for in its return, first 3 s:", search(lg(X[0][5 * R:8 * R]), [LY[18]], 1))
