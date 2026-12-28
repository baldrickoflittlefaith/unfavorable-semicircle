"""Control for (b): the real voice laid into DEPTH. PYTHON -B bctl.py > bctl.txt"""
import sys; sys.path.insert(0, "analysis/voice-speeds")
from voice import *
from scipy.signal import resample_poly
F = ROOT / "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; M = Matcher("cuda"); L = decode(F, REAL, 2).reshape(-1, 2)[:, 0].astype(np.float64); ix = {c: i for i, c in enumerate(M.names)}; r = np.random.default_rng(3); SP = .6549
V = reading(48000); W = {}
for c in "78":                                      # slowed: the same values at 8,000 / (48,000 x speed)
    n = len(V[c]); m = round(n / 6 / SP); W[c] = np.fft.irfft(np.fft.rfft(np.pad(V[c], 4800), )[: round((m + 1600 / SP) / 2)], round((n + 9600) / 6 / SP)) * 1.; W[c] /= np.sqrt((W[c] ** 2).mean())
off = 800 / SP
f = np.arange(-30, 31) * .002; far = (abs(f) >= .0099) & (abs(f) <= .0501)
def like(x, st, i, p, sp):
    w, v = M.windows(x, [st], sp); c = M.curves(M.even(w), False, torch.tensor([i], device="cuda"))[0, 0]; h = M.len[i] / RATE / SP / 2; m = round((p + h - h * SP / v) * v * RATE); q = round(.1 * v * RATE); return float(c[m - q:m + q].max())
res = []; tried = 0; levels = []
while len(res) < 100 and tried < 3000:
    tried += 1; at = r.uniform(40, len(L) / REAL - 80); lo = round((at - 20) * REAL); base = L[lo:lo + 90 * REAL]; S = np.zeros((2, len(f))); ok = True
    for i, (c, gap) in enumerate((("7", 0), ("8", 6.69))):
        a, b = 1e-3, 30.; p = 20 + gap; j = round(p * REAL - off); loud = np.sqrt((base[j:j + len(W[c])] ** 2).mean())
        if loud < 1e-4: ok = False; break
        for _ in range(9):                         # loudness that gives a likeness near a target
            g = math.sqrt(a * b); x = base.copy(); x[j:j + len(W[c])] += W[c] * g * loud; t = torch.tensor(x.astype(np.float32), device="cuda"); q = like(t, 0, ix[c], p, SP)
            if .36 <= q <= .48 and (.36 <= q <= .48): break
            if q < .42: a = g
            else: b = g
        else: ok = False; break
        levels.append(20 * math.log10(g)); S[i] = [like(t, 0, ix[c], p, SP * math.exp(z)) for z in f]
    if not ok: continue
    T = S.sum(0); b7, b8 = f[S.argmax(1)]; res.append((T.max() / T[far].max(), f[T.argmax()], abs(b7 - b8)))
z = np.array(res); a = z[:, 0] >= 1.15; b = abs(z[:, 1]) <= .0051; c = z[:, 2] <= .0051
print(len(z), "pairs laid,", tried, "places tried; loudness against the soundtrack there, middle %.0f dB" % np.median(levels)); print("ratio, tenths:", np.round(np.percentile(z[:, 0], range(0, 101, 10)), 2))
print("ratio 1.15 or more:", a.sum(), "| best speed within 0.5%:", b.sum(), "| two best speeds within 0.5%:", c.sum(), "| all three:", (a & b & c).sum(), "| ratio of the match (1.09) or less:", (z[:, 0] <= 1.095).sum())
