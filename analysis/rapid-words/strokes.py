"""Part A of CHECKS.txt.  PY -B analysis/rapid-words/strokes.py WORK > analysis/rapid-words/strokes.txt    (WORK as in analysis/rapid-voice, after decode.sh). Writes WORK/strokes.json, WORK/stroke.f32"""
import sys, json, numpy as np; sys.path.insert(0, "analysis/rapid-voice"); import damage as D
from scipy.signal import butter, sosfiltfilt, resample_poly, fftconvolve; from scipy.stats import ks_2samp
SR = 44100; Q = 20; R = SR // Q; L = 48 * SR
rapid = lambda W: np.fromfile(W + "/rapid-webm.f32", "<f4").astype(float)[SR:49 * SR]
def band(x, a, b, sr=SR): return sosfiltfilt(butter(4, (a, b), "band", fs=sr, output="sos"), x)
def null(x, rng):
    X = np.abs(np.fft.rfft(x)); X[np.fft.rfftfreq(len(x), 1 / SR) > 5000] = 0; X = np.sqrt(np.convolve(X ** 2, np.ones(201) / 201, "same"))
    y = np.fft.irfft(X * np.exp(2j * np.pi * rng.random(len(X))), len(x)); y /= y.std(); g = .8 / .945 / np.quantile(np.abs(y), 1 - .709); return D.coder(D.mp3(.945 * np.clip(g * y, -1, 1)))
SHAPES = [(a, b, d) for a in (90, 100, 110, 120, 130) for b in (70, 75, 80, 85, 90) if b < a for d in (.08, .15, .25, .4)]
def chirp(s, n0=None): a, b, d = s; t = np.arange(int(d * R)) / R; w = np.hanning(len(t)); c = w * np.exp(2j * np.pi * (a * t + (b - a) * t * t / 2 / d)); return c / np.sqrt((w * w).sum())
def curve(y, s): c = chirp(s); return np.abs(fftconvolve(y, np.conj(c[::-1]), "same"))       # y: 80 to 160 Hz at 2,205 a second; the value stands at the tone's middle
def low(x): return resample_poly(band(x, 80, 160), 1, Q)
def peaks(c, gap=.3, n=None, over=0):
    c = c.copy(); g = int(gap * R); out = []
    while True:
        i = int(c.argmax())
        if c[i] <= over or (n and len(out) == n): return out
        out.append((i / R, float(c[i]))); c[max(0, i - g):i + g] = 0
def grid(t, P=np.geomspace(.3, 1.5, 1500)): r = np.abs(np.exp(2j * np.pi * np.asarray(t)[None] / P[:, None]).mean(1)); return float(r.max()), float(P[r.argmax()])
def regular(t, rng, name):
    t = np.sort(t); g = np.diff(t); r, P = grid(t); sh = [grid(np.r_[0, np.cumsum(rng.permutation(g))])[0] for _ in range(1000)]; q = np.quantile(g, (.1, .25, .5, .75, .9)); near = np.mean(np.abs(g / q[2] - 1) <= .15)
    ch = []
    for _ in range(200):
        e = rng.exponential(max(g.mean() - g.min(), 1e-3), len(g)) + g.min(); ch.append(e)
    p = ks_2samp(g, np.concatenate(ch)).pvalue; v = "GRID" if r >= .6 and r > np.quantile(sh, .99) else "STEADY WITH JITTER" if near >= .5 else "RANDOM" if p > .05 else "UNEVEN"
    print(f"{name}: {len(t)} places; gaps 10, 25, 50, 75, 90%: {np.round(q, 2).tolist()} s; spread {(q[3] - q[1]) / q[2]:.2f}; within 15% of the middle {near:.2f}; best grid {P:.3f} s, R {r:.2f} (other orders: 99% below {np.quantile(sh, .99):.2f}); against chance places p {p:.3f} -> {v}", flush=True); return v
def pieces(x, t, a, b, d=.35):
    y = resample_poly(band(x, a, b), 1, 2) if b > 1000 else resample_poly(band(x, a, b), 1, 10); r = SR // (2 if b > 1000 else 10); n = int(d * r); m = int(.02 * r); return y, r, n, m
def pairs(x, t, a, b, shift=0., d=.35):
    """best likeness within 20 ms of every pair of strokes; shift: the second piece is taken that much later"""
    y, r, n, m = pieces(x, t, a, b, d); T = [int((u - d / 2) * r) for u in t]; T = [u for u in T if u > m and u + n + m + int(.5 * r) < len(y)]; k = 2 ** int(np.ceil(np.log2(2 * n + 2 * m))); s = int(shift * r)
    A = np.array([np.fft.rfft(y[u:u + n], k) for u in T]); ea = np.array([(y[u:u + n] ** 2).sum() for u in T]); B = [y[u + s - m:u + s + n + m] for u in T]; FB = np.array([np.fft.rfft(b, k) for b in B]); C = [np.r_[0, np.cumsum(b * b)] for b in B]; eb = np.array([c[n:n + 2 * m + 1] - c[:2 * m + 1] for c in C]); out = []
    for i in range(len(T)):
        c = np.fft.irfft(FB * np.conj(A[i]), k)[:, :2 * m + 1] / np.sqrt(ea[i] * eb + 1e-12); v = c.max(1); out += [v[j] for j in range(len(T)) if (j > i if not s else j != i)]
    return np.array(out)
def alike(x, t, name):
    for a, b in ((80, 300), (300, 5000)):
        p = pairs(x, t, a, b); q = np.concatenate([pairs(x, t, a, b, s) for s in (.2, .3, .4, .5)]); print(f"{name}, {a} to {b} Hz: pairs, middle {np.median(p):.3f}, 90% {np.quantile(p, .9):.3f}, best {p.max():.3f} | shifted, middle {np.median(q):.3f}, 95% below {np.quantile(q, .95):.3f} -> {'above' if np.median(p) > np.quantile(q, .95) else 'NOT above'} the shifted; share of pairs above that point {np.mean(p > np.quantile(q, .95)):.3f}", flush=True)
def mean_stroke(x, t, d=.6, it=6):
    """average of the strokes in the wave from 80 Hz up, lined up with one another within 20 ms"""
    y = sosfiltfilt(butter(4, 80, "high", fs=SR, output="sos"), x); lo = sosfiltfilt(butter(4, 400, "low", fs=SR, output="sos"), y); n = int(d * SR); m = int(.02 * SR); T = np.array([int((u - d / 2) * SR) for u in t]); T = T[(T > m) & (T + n + m < len(y))]; o = np.zeros(len(T), int)
    ref = lo[T[0]:T[0] + n]
    for _ in range(it):
        for j, u in enumerate(T): z = lo[u - m:u + n + m]; c = fftconvolve(z, ref[::-1], "valid") / np.sqrt(fftconvolve(z * z, np.ones(n), "valid") + 1e-9); o[j] = int(c.argmax()) - m
        ref = np.mean([lo[u + k:u + k + n] for u, k in zip(T, o)], 0)
    return np.mean([y[u + k:u + k + n] for u, k in zip(T, o)], 0), (T + o) / SR
def made(rng, t, vary, x, g=1.):
    """control: strokes (a falling tone with a click) at the given times, fresh rumble and noise, the damage"""
    import make as M; n = L; s = np.zeros(n + SR)
    for u in t:
        k = 1 + vary * rng.uniform(-1, 1); q = 1 + vary * rng.uniform(-1, 1); d = SHAPE[2] * q; v = np.arange(int(.45 * SR)) / SR; f0, f1 = SHAPE[0] * k, SHAPE[1] * k; f = np.where(v < d, f0 + (f1 - f0) * v / d, f1); a = int(max(0, u - d / 2) * SR); s[a:a + len(v)] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-v / d * 1.5) * np.minimum(1, v / .004)
    return s[:n]
if __name__ == "__main__":
    W = sys.argv[1]; x = rapid(W); rng = np.random.default_rng(1); y = low(x); N = [low(null(x, np.random.default_rng(100 + i))) for i in range(20)]; best = None
    for s in SHAPES:
        v = np.mean([p[1] for p in peaks(curve(y, s), n=40)]); q = [np.mean([p[1] for p in peaks(curve(z, s), n=40)]) for z in N]; z = v / np.mean(q)
        if best is None or z > best[0]: best = (z, s, v, q)
    z, s, v, q = best; print(f"tone used: {s[0]} to {s[1]} Hz in {s[2]} s; mean of the 40 best places {v:.3f}, null mean {np.mean(q):.3f}, highest of 20 {max(q):.3f}: {'above all' if v > max(q) else 'NOT above all'}")
    A = [[p[1] for p in peaks(curve(w, s), n=140)] for w in N]; al = np.sort(np.concatenate(A))[::-1]; B = al[int(.05 * 48 * 20)]; P = peaks(curve(y, s), over=B); t = np.sort([p[0] for p in P]); print(f"bound {B:.3f}: null 0.05 a second, RAPID {len(t) / 48:.3f} a second ({len(t)} strokes) -> {'STROKES EXIST' if len(t) / 48 >= .15 and v > max(q) else 'MARK MISSED'}")
    print("times:", np.round(t, 2).tolist()); regular(t, rng, "strokes"); alike(x, t, "RAPID"); json.dump(dict(shape=s, bound=float(B), t=t.tolist()), open(W + "/strokes.json", "w"))
    m, tt = mean_stroke(x, t); m.astype("<f4").tofile(W + "/stroke.f32"); o, _ = mean_stroke(x, t[::2]); e, _ = mean_stroke(x, t[1::2]); print(f"average of odd strokes against average of even ones, best within 20 ms, 80 to 400 Hz: ", end=""); f = lambda z: sosfiltfilt(butter(4, 400, "low", fs=SR, output="sos"), z)[2000:-2000]; o, e = f(o), f(e); print(f"{max(np.corrcoef(o[900:-900], np.roll(e, k)[900:-900])[0, 1] for k in range(-882, 883, 9)):.3f}")
