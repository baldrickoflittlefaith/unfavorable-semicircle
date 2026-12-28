"""solve.py : all values of a sound solved at once with a fitted pulse and a noise-weighted sum (after mnat, poem/deconvolve.rs); both sides of the soundtrack together. Marks: CHECKS.txt, step 1.
solve.py GROUPS.pkl STRANDS.pkl FRAMES.pkl AUDIO OUT.pkl [least known letters]. FRAMES.pkl: (heights, named strings, errors) of analysis/mnat-round5/letters.py. Prints numbers only."""
import sys, pickle, os, numpy as np, warnings; warnings.simplefilter("ignore")
from scipy.signal import czt
from scipy.linalg import solve_toeplitz, cho_factor, cho_solve
from scipy.ndimage import uniform_filter1d
SR = 44100
def smooth(a, n): return uniform_filter1d(a.real, n) + 1j * uniform_filter1d(a.imag, n) if np.iscomplexobj(a) else uniform_filter1d(a, n)
class Sound:
    """one playing. x: samples, one row for each side; r: values a second; K: number of values; t0: time of value 0"""
    def __init__(s, x, r, K, t0=0., db=50):
        x = np.atleast_2d(np.asarray(x, float)); s.y = x - x.mean(1, keepdims=True); s.C, s.n = x.shape; s.N = 2 ** int(np.ceil(np.log2(s.n + 3000))); s.f = np.arange(s.N // 2 + 1) * SR / s.N; s.Y = np.fft.rfft(s.y, s.N); s.K = K; s.r = r; s.t0 = t0
        p = uniform_filter1d((np.abs(s.Y) ** 2).sum(0), int(100 * s.N / SR)); s.band = (s.f > 30) & (s.f < 17000) & (p > p.max() * 10 ** (-db / 10)); s.two = np.r_[1., np.full(s.N // 2 - 1, 2.), 1.] * s.band
    def spec(s, x, r=None, t0=None):
        r = r or s.r; t0 = s.t0 if t0 is None else t0; return czt(x, s.N // 2 + 1, np.exp(-2j * np.pi * SR / s.N / r)) * np.exp(-2j * np.pi * s.f * t0)
    def tune(s, x, span=6, G=None):
        """rate and start by the likeness with the heights x; G: what each pitch is multiplied with"""
        best = None; T = s.n / SR; r0 = s.r; G = s.Y[0] * s.band if G is None else G
        for d in np.linspace(-span, span, 25) / T / 4:
            Z = s.spec(x, r0 + d, 0.); C = np.conj(Z) * G; c = np.fft.irfft(np.r_[C, np.zeros(3 * (s.N // 2))], 4 * s.N); i = np.r_[0:160, 4 * s.N - 160:4 * s.N]; j = i[int(np.argmax(np.abs(c[i])))]
            if best is None or abs(c[j]) > best[0]: best = (abs(c[j]), r0 + d, (j if j < 2 * s.N else j - 4 * s.N) / 4 / SR)
        s.r, s.t0 = best[1], best[2]
    def doubt(s, unk, var):
        """power, pitch by pitch, of the error of the solved values, as if their neighbours were all unknown too"""
        a = s.sum(s.den * s.two) * s.n / s.N; e = a[::2][:400]; q = np.fft.rfft(np.r_[e, 0, e[:0:-1]]).real; q = np.maximum(q, 0) + 1 / var; c = np.fft.irfft(1 / q)[:400] * len(unk); z = np.zeros(s.K); z[0:2 * min(400, len(e)):2] = c[:len(z[0:2 * min(400, len(e)):2])]
        k = z * 2; k[0] = z[0]; return np.maximum(czt(k, s.N // 2 + 1, np.exp(-2j * np.pi * SR / s.N / s.r)).real, 0)
    def pulse(s, x, W, L=220, ridge=1e-4, D=0):
        """least squares pulse on sample lags -L .. L for each side"""
        Z = s.spec(x); H = []
        for c in range(s.C):
            w = W[c] * s.band; a = np.fft.irfft((np.abs(Z) ** 2 + D) * w, s.N)[:2 * L + 1]; b = np.fft.irfft(np.conj(Z) * s.Y[c] * w, s.N); b = np.r_[b[-L:], b[:L + 1]]; a[0] *= 1 + ridge; h = solve_toeplitz(a, b); q = np.zeros(s.N); q[:L + 1] = h[L:]; q[-L:] = h[:L]; H.append(np.fft.rfft(q))
        return np.array(H)
    def noise(s, x, H, bw, D=0):
        """power of what is left, side with side, over bw Hz"""
        n = max(3, int(bw * s.N / SR)); R = s.Y - H * s.spec(x); return np.array([[smooth(R[a] * np.conj(R[b]) + H[a] * np.conj(H[b]) * D, n) for b in range(s.C)] for a in range(s.C)])
    def inverse(s, S, load=1e-3):
        p = np.array([S[c, c].real for c in range(s.C)]); p = p + 1e-9 * p.max()
        if s.C == 1: return (1 / p)[None], 1 / p
        a, d, b = p[0] * (1 + load), p[1] * (1 + load), S[0, 1]; D = a * d - np.abs(b) ** 2; return np.array([[d / D, -b / D], [-np.conj(b) / D, a / D]]), 1 / p
    def solve(s, x, unk, H, V, mean=40., prior=0.):
        z = x.copy(); z[unk] = mean; R = s.Y - H * s.spec(z)
        if s.C == 1: hv = np.conj(H) * V[0]
        else: hv = np.array([np.conj(H[0]) * V[0, b] + np.conj(H[1]) * V[1, b] for b in (0, 1)])
        b = s.sum(((hv * R).sum(0)) * s.two * np.exp(2j * np.pi * s.f * s.t0))[unk]; s.den = (hv * H).sum(0).real; g = s.sum(s.den * s.two)
        A = g[np.abs(unk[:, None] - unk[None])]; A[np.diag_indices(len(unk))] += prior; F = cho_factor(A, lower=True, overwrite_a=True, check_finite=False); z[unk] += cho_solve(F, b, check_finite=False); return z, F
    def sum(s, G): return np.conj(czt(np.conj(G), s.K, np.exp(-2j * np.pi * SR / s.N / s.r))).real
def loop(s, x, known, turns=5, bw=300, L=110, tune=(1,), em=False, var=1e12):
    unk = np.flatnonzero(~known); W = np.ones((s.C, len(s.f))); D = 0
    for t in range(turns):
        H = s.pulse(x, W, L, D=D); V, W = s.inverse(s.noise(x, H, bw, D)); m = W[:, s.band].mean(); V = V / m; W = W / m
        if t in tune: s.tune(x, 1.5, (np.conj(H) * s.Y * W).sum(0) * s.band)
        x, F = s.solve(x, unk, H, V, prior=s.N / s.n / m / var)
        if em: s.den = s.den * m; D = s.doubt(unk, var)
    return x, H, V * m, F, unk
def playings(gf, sf, ff):
    A, G, link = pickle.load(open(gf, "rb")); st = pickle.load(open(sf, "rb")); O, FR, LO = pickle.load(open(ff, "rb")); out = []
    for n, s in enumerate(st):
        m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2]))
        for i, row in zip(s["mem"], s["M"]):
            a = int(np.flatnonzero(np.isfinite(row))[0]); x = A[i]; K = len(x["v"]); names = [(p + 2 * u - a, k[0]) for u, v, k in FR[n] if k and p + 2 * u - a >= 2 and p + 2 * v - a < K - 2]
            out.append(dict(strand=n, i=i, rec=x, off=a, par=(p - a) % 2, names=names, K=K, lo=LO[n]))
    return out
def start(P, AU, sides=1, **k):
    x = P["rec"]; y = np.array(np.load(f"{AU}/{x['track']}.npy", mmap_mode="r")[int((x["start"] + .004) * SR):int((x["start"] + x["length"] - .004) * SR)], float).T; c = "LR".index(x["side"]); y = y[[c, 1 - c]] if sides == 2 and y[1 - c].std() > 1e-3 * y[c].std() and np.abs(np.corrcoef(y)[0, 1]) < .9999 else y[[c]]; s = Sound(y, float(x["rate"]), P["K"], **k)
    h = np.zeros(P["K"]); q = np.arange(P["K"]); mv = q % 2 == P["par"]; o = x["o"]; k = q[mv][:len(o)]; h[k] = o[:len(k)]; a = []; b = []
    for u, t in P["names"]: a += list(h[u:u + 2 * len(t):2]); b += [c + 1 for c in t]
    a = np.array(a); b = np.array(b); g = (a @ b) / (a @ a); h = np.clip(h * g, -130, 130); s.tune(h); return s, h, ~mv, float(np.median(abs(a * g - b)))
def put(P, h, known, use):
    k = known.copy(); x = h.copy(); x[known] = 0
    for j, (u, t) in enumerate(P["names"]):
        if use(j): k[u:u + 2 * len(t):2] = True; x[u:u + 2 * len(t):2] = [z + 1 for z in t]
    return x, k
def left_out(P, AU, F=5, sides=1, db=50, **k):
    """errors of the names, each solved without knowing it; then the solution that knows all"""
    s, h, known, e0 = start(P, AU, sides, db=db); keep = s.r, s.t0; E = []
    for c in range(F):
        s.r, s.t0 = keep; x, kn = put(P, h, known, lambda j: j % F != c); x, *_ = loop(s, x, kn, **k); E += [(u, t, x[u:u + 2 * len(t):2] - np.array([z + 1 for z in t])) for j, (u, t) in enumerate(P["names"]) if j % F == c]
    s.r, s.t0 = keep; x, kn = put(P, h, known, lambda j: True); x, H, V, Fc, unk = loop(s, x, kn, **k); return dict(E=E, x=x, known=kn, H=H, den=s.den, r=s.r, t0=s.t0, e0=e0, sides=s.C, band=s.band)
if __name__ == "__main__":
    PL = playings(*sys.argv[1:4]); least = int(sys.argv[6]) if len(sys.argv) > 6 else 100; out = []
    for P in PL:
        nl = sum(len(t) for _, t in P["names"])
        if nl < least or len(P["names"]) < 5: continue
        try: d = left_out(P, sys.argv[4])
        except Exception as q: print("strand", P["strand"], "not solved:", type(q).__name__); continue
        e = np.concatenate([q[2] for q in d["E"]]); R = P["rec"]; d.update(strand=P["strand"], i=P["i"], off=P["off"], par=P["par"], med=float(np.median(abs(e))), rms=float(np.sqrt((e ** 2).mean())), K=P["K"]); out.append(d)
        print("strand %2d %-4s %s %6.2f s rate %.1f sides %d: %3d names %4d letters | round 5, strand (RMS) %4.1f | left out: median %5.2f RMS %5.2f mean %+.2f, within 1.5: %.2f" % (P["strand"], R["track"], R["side"], R["start"], d["r"], d["sides"], len(P["names"]), nl, P["lo"], d["med"], d["rms"], e.mean(), (abs(e) < 1.5).mean()), flush=True)
    pickle.dump(out, open(sys.argv[5], "wb"))
