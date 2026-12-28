"""Test 6b.   python -B follow.py BROTHER|BELT > follow-*.txt"""
from lib import *; import itertools
kind = sys.argv[1]; H = 3 * SR
if kind == "BELT":
    FB = {v: P / ("stabilitory-newing-BELT/⊕BELT %d.mp4" % v) for v in (0, 1, 2, 4, 5, 6, 9, 14, 15, 16, 19)}; Y = {}
    for v, f in FB.items(): A = dec(f); Y[v] = np.stack([RL.ready(a) for a in A])
else: Y = {v: ready(v) for v in VID}
def trim(y): e = np.abs(y).max(0) > .05; n = np.flatnonzero(e); return y[:, n[0]:n[-1] + 1], n[0] / SR, (y.shape[1] - n[-1] - 1) / SR
print("silence cut off (s) start, end:", {v: tuple(round(x, 3) for x in trim(y)[1:]) for v, y in Y.items()}); Y = {v: trim(y)[0] for v, y in Y.items()}; N = 1 << 22; F = {}; E = {}
for v, y in Y.items(): t = torch.tensor(y, device=G); F[v] = torch.fft.rfft(t, N); E[v] = torch.nn.functional.pad((t.double() ** 2).cumsum(1), (1, 0))
def corr(piece, v):                              # likeness of a stereo piece at every start in v
    p = torch.tensor(piece.copy(), device=G); n = Y[v].shape[1]; c = torch.fft.irfft((torch.fft.rfft(p, N).conj() * F[v]).sum(0), N)[:n - H]; e = (E[v][:, H:] - E[v][:, :-H]).sum(0)[:n - H].float(); return (c / (e.clamp(min=.2 * 2 * H).sqrt() * p.norm())).cpu().numpy()
C1 = {(x, r, b): corr(Y[x][:, -H:][:, ::-1] if b else Y[x][:, -H:], r) for x in Y for r in Y for b in (0, 1)}; C2 = {(y, r): corr(Y[y][:, :H], r) for y in Y for r in Y}; from scipy.ndimage import maximum_filter1d
def J(x, y, b=0):                                # overlap d: Y's start lies d before X's end
    best = (0,)
    for r in Y:
        a, c = C1[x, r, b], C2[y, r]; n = len(a); lo, hi = int(-.15 * SR), int(.5 * SR); cm = maximum_filter1d(c, hi - lo + 1, origin=0, mode="constant"); mid = (hi + lo) // 2     # window of places p + H - d, d in lo..hi, centred at p + H - mid
        i = np.arange(n - H + mid - 1 if mid > 0 else n - H - 1); i = i[(i + H - mid < n) & (i + H - mid >= 0)]; m = np.minimum(a[i], cm[i + H - mid])
        if x == r: m[i > n - H] = 0
        k = int(i[m.argmax()]); w = c[max(0, k + H - hi):k + H - lo + 1]; q = max(0, k + H - hi) + int(w.argmax()); best = max(best, (float(min(a[k], c[q])), r, (k + H - q) / SR, k / SR, float(a[k]), float(c[q])))
    return best
o = sorted(((J(x, y), x, y) for x in Y for y in Y if x != y), reverse=True); ctl = sorted((J(x, y, 1)[0] for x in Y for y in Y if x != y), reverse=True); print("controls, X's end reversed: highest %.3f %.3f %.3f, middle %.3f; bound %.3f" % (*ctl[:3], np.median(ctl), max(.35, 1.3 * ctl[0])))
for (v, r, d, p, a, c), x, y in o[:20]: print("%s then %s: J %.3f, overlap %.4f s, both in %s at %.2f s (end of X %.3f, start of Y %.3f)" % (x, y, v, d, r, p, a, c))
