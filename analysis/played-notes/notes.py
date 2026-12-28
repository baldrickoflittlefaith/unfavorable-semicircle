"""notes.py: does a sound return to pitches that lie on 12 even steps of the octave? The speed of the sound need not be known.
1. tones():  steady tones that begin and end. Every octave is measured with windows of 45, 60 and 80 cycles of its lowest pitch, so a slowed sound is measured as the same sound at its own speed.
2. pitches(): the pitches to which the tones return: peaks in the count of tones over pitch, 3.5 spreads above the count around them. The 40 clearest are kept.
3. strip():  rows of multiples of one tone, as data played as sound and buzzes have, are taken off if they fit better than 12 steps do.
4. judge():  L = how much better 12 even steps with free tuning explain the pitches than no steps (log likelihood); the same for 8 to 17 steps; Q = pairs of pitches an octave, a fifth or a fourth apart.
             Chance: every pitch is moved at random by up to 300 hundredths of a semitone, 20,000 times. together(): overtones of one note are moved together."""
import numpy as np
from fractions import Fraction
from scipy.signal import resample_poly, get_window
CYC, DB, TOP, SPREAD = (45, 60, 80), 12., 4, 20.
MINF, ZMIN, MOST = 3, 3.5, 40
SIG, EPS, KMAX, FAM = 12., .35, 40, 9.
DIV = np.array([12, 8, 9, 10, 11, 13, 14, 15, 16, 17]); SH = np.arange(0, 1, .02); WQ = .15
def span(x, fs, lo=.02, hi=.95):
    """from 2% to 95% of the energy above 15 Hz"""
    n = len(x) // 2 * 2; X = np.abs(np.fft.rfft(x[:n])) ** 2; fr = np.arange(len(X)) * fs / n; X[fr < 15] = 0; c = np.cumsum(X)
    return fr[np.searchsorted(c, lo * c[-1])], fr[min(np.searchsorted(c, hi * c[-1]), len(fr) - 1)]
def octave(y, r, f0, cyc, shift):
    """steady tones from f0 to 2 f0 in a sound of r = about 8 f0 samples a second: start s, length s, pitch in cents above 1 Hz, height dB, number of windows (a quarter window apart)"""
    n = int(cyc / f0 * r); h = n // 4; y = y[int(shift * h):]; t0 = int(shift * h) / r
    if len(y) < n + 3 * h: return np.zeros((0, 5))
    w = get_window('hann', n).astype(np.float32); N = 1 << int(np.ceil(np.log2(n * 2))); f = np.arange(N // 2 + 1) * r / N; lo, hi = np.searchsorted(f, [f0 * .8, f0 * 2.5]); hi = min(hi, len(f) - 1); f = f[lo:hi + 1]; M = hi + 1 - lo
    nf = (len(y) - n) // h + 1; ev, live = [], []; tot = np.sqrt(np.mean(y ** 2)) + 1e-12; ax = np.arange(M); mid = (np.arange(9) + .5) * (M / 9); i = 0; inside = (f >= f0) & (f < 2 * f0); inside[[0, -1]] = False
    for c in range(0, nf, 256):
        Y = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, n)[c * h:(min(c + 256, nf) - 1) * h + 1:h] * w, N, axis=1))[:, lo:hi + 1] / n
        for s in Y:
            pk = []
            if s.max() > 1e-4 * tot:
                L = 20 * np.log10(s + 1e-9 * tot + 1e-12); m = np.flatnonzero((L[1:-1] > L[:-2]) & (L[1:-1] >= L[2:]) & inside[1:-1]) + 1
                if len(m): bg = np.interp(m, mid, np.median(L[:M // 9 * 9].reshape(9, -1), axis=1)); m = m[L[m] > bg + DB]
                m = m[np.argsort(-L[m])][:TOP]; m = m[L[m] > (L[m].max() if len(m) else 0) - 25]
                for k in m: a, b, d = L[k - 1], L[k], L[k + 1]; pk.append((1200 * np.log2((lo + k + .5 * (a - d) / (a - 2 * b + d)) * r / N), b))
            new = []
            for p, a in pk:
                best = min(live, key=lambda t: abs(t[1][-1] - p), default=None)
                if best is not None and abs(best[1][-1] - p) < 30: live.remove(best); best[1].append(p); best[2].append(a); new.append(best)
                else: new.append([i, [p], [a]])
            ev += live; live = new; i += 1
    out = []
    for i, p, a in ev + live:
        p = np.array(p)
        if len(p) >= MINF and np.std(p[1:-1] if len(p) > 5 else p) <= SPREAD: out.append((t0 + i * h / r, len(p) * h / r, np.median(p), np.mean(a), len(p)))
    return np.array(out).reshape(-1, 5)
def tones(x, fs):
    """all steady tones, found nine times over: windows of 45, 60 and 80 cycles, each at three positions, so that the result does not hang on where a window happens to begin"""
    x = (x - x.mean()).astype(np.float32); a, b = span(x, fs); f0 = 440 * 2. ** np.floor(np.log2(max(a, 18) / 440)); F = [f0]; o = [np.zeros((0, 5))]
    while F[-1] * 2 < b and F[-1] * 4.4 < fs / 2: F.append(F[-1] * 2)
    if F[0] * 2.2 >= fs / 2: return o[0]
    y, r = x, fs
    for f0 in F[::-1]:
        if r > 12 * f0:
            if r < 20 * f0: y, r = resample_poly(y, 1, 2), r / 2
            else: q = Fraction(int(round(8 * f0)), int(round(r))).limit_denominator(2000); y, r = resample_poly(y, q.numerator, q.denominator), r * q.numerator / q.denominator
            y = y.astype(np.float32)
        o += [octave(y, r, f0, c, k / 3) for c in CYC for k in range(3)]
    return np.vstack(o)
def pitches(e, s=7., g=2.):
    """pitches to which the tones return, clearest first"""
    e = e[e[:, 4] >= MINF]
    if len(e) < 10: return np.zeros(0)
    p = e[:, 2]; w = np.sqrt(np.minimum(e[:, 4], 40)); lo = p.min() - 200; n = int((p.max() + 400 - lo) / g); b = ((p - lo) / g).astype(int); f = np.fft.rfftfreq(n)
    G = lambda h, s: np.fft.irfft(np.fft.rfft(h) * np.exp(-2 * (np.pi * f * s / g) ** 2), n); h = np.bincount(b, w, n); a = G(h, s); c = G(np.bincount(b, w * w, n), 45.)
    z = (a - G(h, 45.)) / np.sqrt(np.maximum(c, 1e-3) * g / (2 * np.sqrt(np.pi) * s) + 1e-9); m = np.flatnonzero((a[1:-1] > a[:-2]) & (a[1:-1] >= a[2:])) + 1; m = m[z[m] > ZMIN]
    return lo + (m[np.argsort(-z[m])][:MOST] + .5) * g
def ratio(d, s, sig): return np.log((1 - EPS) * s * np.exp(-.5 * (d / sig) ** 2) / (sig * np.sqrt(2 * np.pi)) + EPS)
def grid(q, div=DIV):
    """likelihood of every number of steps at its best tuning, and that tuning in cents"""
    o = []; t = []
    for N in div: s = 1200 / N; d = (q[..., None] / s - SH + .5) % 1 - .5; L = ratio(d * s, s, SIG).sum(-2); o.append(L.max(-1)); t.append(SH[L.argmax(-1)] * s)
    return np.stack(o, -1), np.stack(t, -1)
def family(q):
    """the one tone whose multiples hold these pitches best"""
    lo = 1200 * np.log2(15.); b = np.arange(lo, max(q.max() - 600, lo + 10), 2.); k = np.maximum(np.round(2 ** ((q[None] - b[:, None]) / 1200)), 0); ok = (k >= 1) & (k <= KMAX); k = np.maximum(k, 1)
    d = q[None] - b[:, None] - 1200 * np.log2(k); L = np.where(ok, ratio(d, 1200 * np.log2((k + .5) / (k - .5)), 5.), 0).sum(1); i = L.argmax(); return L[i], 2 ** (b[i] / 1200), ok[i] & (np.abs(d[i]) < 12.5)
def strip(q):
    F = []
    while len(q) >= 5 and len(F) < 3:
        v, f, m = family(q)
        if v < FAM or m.sum() < 5 or v < grid(q, DIV[:1])[0][0]: break
        F.append(f"{m.sum()} multiples of {f:.1f} Hz"); q = q[~m]
    return q, F
def pairs(q):
    i, j = np.triu_indices(q.shape[-1], 1); d = np.abs(q[..., i] - q[..., j]); m = d % 1200
    return (((m < 12) | (m > 1188) | (np.abs(m - 498) < 12) | (np.abs(m - 702) < 12)) & (d > 100)).sum(-1)
SIMPLE = np.array(sorted({1200 * np.log2(a / b) for a in range(2, 25) for b in range(1, 11) if a > b and np.gcd(a, b) == 1 and (a <= 10 or b == 1)}))
MULT = 1200 * np.log2(np.arange(2, 25)); LK, LR = .6, .9
def together(e, q):
    """numbers the pitches so that overtones of one note share a number: linked are pitches in a simple ratio (within 8 cents) of which one sounds for at least half of its time while the other does"""
    e = e[e[:, 4] >= MINF]; T = (e[:, 0] + e[:, 1]).max(); dt = T / 20000; on = np.zeros((len(q), 20001), bool); u = np.arange(len(q))
    for i, p in enumerate(q):
        for a, l in e[np.abs(e[:, 2] - p) < 12][:, :2]: on[i, int(a / dt):int((a + l) / dt) + 1] = True
    o = np.argsort(q)
    for x, i in enumerate(o):
        for j in o[x + 1:]:
            if np.abs(SIMPLE - (q[j] - q[i])).min() < 8 and (on[i] & on[j]).sum() >= (LK if np.abs(MULT - (q[j] - q[i])).min() < 8 else LR) * on[j].sum(): u[u == u[j]] = u[i]
    return np.unique(u, return_inverse=True)[1], np.median(on.mean(1))
def judge(e, n=20000):
    q = pitches(e); K0 = len(q); q, F = strip(q); r = dict(tones=int((e[:, 4] >= MINF).sum()), pitches=K0, kept=len(q), rows='; '.join(F), L=0., D=0., rival=0, Q=0, Qc=0., p=1., tune=0., steps=0, half=(99., 99.), yes=False, q=q, free=0, share=0.)
    if len(q) < 6: return r
    u, r['share'] = together(e, q); r['free'] = int(u.max()) + 1
    if r['free'] < 5: return r
    L, t = grid(q); Q = pairs(q); g = np.random.default_rng(1); c = 0; Qc = 0.
    for _ in range(0, n, 1000): R = q + g.uniform(-300, 300, (1000, u.max() + 1))[:, u]; y = pairs(R); c += (grid(R, DIV[:1])[0][:, 0] + WQ * y >= L[0] + WQ * Q).sum(); Qc += y.sum() / n
    on = np.abs((q - t[0] + 50) % 100 - 50) < 20; e = e[e[:, 4] >= MINF]; mid = np.median(e[:, 0]); H = []
    for m in (e[:, 0] < mid, e[:, 0] >= mid):
        u, _ = strip(pitches(e[m])); H.append(abs((grid(u, DIV[:1])[1][0] - t[0] + 50) % 100 - 50) if len(u) >= 4 else 99.)
    i = 1 + L[1:9].argmax(); r.update(L=L[0], D=L[0] - L[i], rival=int(DIV[i]), D17=L[0] - L[9], Q=int(Q), Qc=Qc, p=(c + 1) / (n + 1), tune=t[0], steps=len(set(np.round((q[on] - t[0]) / 100) % 12)), half=tuple(H))
    r['yes'] = bool(r['p'] <= PMAX and r['L'] >= LMIN and r['D'] >= DMIN and r['steps'] >= 4 and max(H) <= HMAX and r['share'] <= .5); return r
PMAX, LMIN, DMIN, HMAX = .001, 3., 0., 25.
def line(name, s): return f"{name}\t{s['tones']}\t{s['pitches']}\t{s['kept']}\t{s['free']}\t{s['L']:.1f}\t{s['D']:.1f}\t{s['rival']}\t{s['Q']}\t{s['Qc']:.1f}\t{s['p']:.5f}\t{s['steps']}\t{s['tune']:.0f}\t{s['half'][0]:.0f}\t{s['half'][1]:.0f}\t{s['share']:.2f}\t{'YES' if s['yes'] else 'no'}\t{s['rows']}"
HEAD = "sound\ttones\tpitches\tpitches kept\tthat move by themselves\tL\tL less that of the best of 8 to 16 other steps\tthat number of steps\tpairs\tpairs by chance\tchance\tsteps in use\ttuning, cents\tfirst half off\tsecond half off\tshare of the time a pitch sounds\tplayed notes\trows of multiples taken off"
