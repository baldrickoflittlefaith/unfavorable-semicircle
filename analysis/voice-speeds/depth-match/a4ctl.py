"""Control for a4. PYTHON -B a4ctl.py > a4ctl.txt"""
import sys; sys.path.insert(0, "analysis/voice-speeds")
from voice import *
from scipy.signal import fftconvolve
F = ROOT / "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; M = Matcher("cuda"); X = decode(F, REAL, 2).reshape(-1, 2).astype(np.float64); L = X[:, 0]; Y = X.mean(1); ix = {c: i for i, c in enumerate(M.names)}; SP = .6549; V = reading(48000); o = int(.2 * REAL)
for c, piece, t0, p in (("7", 29, 4738.919, 4740.84), ("8", 12, 4745.753, 4747.53)):
    q = decode(ROOT / f"analysis/depth/sounds/{piece:03d}.flac", REAL, 1)[o:o + int(1.8 * REAL)].astype(float); r = fftconvolve(Y, q[::-1], "valid"); e = np.cumsum(np.r_[0, Y ** 2]); e = e[len(q):] - e[:-len(q)]; r = np.where(e > .1 * (q @ q), r / np.sqrt(e * (q @ q) + 1e-9), 0); S = []
    while r.max() > .9: j = int(r.argmax()); S.append(j - o); r[max(0, j - 4000):j + 4000] = 0
    n = len(V[c]); w = np.fft.irfft(np.fft.rfft(np.pad(V[c], 4800))[: round((n + 9600) / 12 / SP)], round((n + 9600) / 6 / SP)); w /= np.sqrt((w ** 2).mean()); off = 800 / SP; rel = p - t0 - .7
    def run(j, g):
        at = j + round(rel * REAL); lo = at - 20 * REAL
        if lo < 0 or lo + 70 * REAL > len(L): return None
        x = L[lo:lo + 70 * REAL].copy(); k = round(20 * REAL - off); x[k:k + len(w)] += g * w; ww, v = M.windows(torch.tensor(x.astype(np.float32), device="cuda"), [0], SP); z = M.curves(M.even(ww), False, torch.tensor([ix[c]], device="cuda"))[0, 0]; m = round(20 * v * RATE); return float(z[m - 180:m + 180].max())
    me = min(S, key=lambda j: abs(j / REAL - t0)); a, b = 1e-6, 1.
    for _ in range(25):
        g = math.sqrt(a * b)
        if run(me, g) < .41: a = g
        else: b = g
    for name, h in (("laid", g), ("nothing laid", 0)):
        z = [y for y in (run(j, h) for j in S if j != me) if y is not None]; print(c, name, f"itself {run(me, h):.3f}; {len(z)} copies: lowest, tenth, middle, highest", np.round(np.percentile(z, [0, 10, 50, 100]), 3), "0.35 or more:", sum(y >= .35 for y in z))
