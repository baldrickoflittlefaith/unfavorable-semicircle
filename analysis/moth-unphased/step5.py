"""Step 5: what happens at 361.83 s? Run: python -B step5.py"""
from step2c import *
from step4 import undo, even, TOT
import scipy.fft as sf
from scipy.linalg import solve_toeplitz
from scipy.signal import resample_poly, lfilter
TURN = 361.83
def mirror(z, name):                                                      # z: one channel, reversed sound from 0 to 678 s
    i = int(TURN * SR); n = int(300 * SR); a = z[i - n:i][::-1]; q = []; pad = int(25 * SR); b = z[i - pad:min(len(z), i + n + pad)]
    N = 1 << 25
    def ev(x): X = sf.rfft(x.astype(np.float32), N); g = np.linspace(0, SR / 2, len(X)); m = (g > 100) & (g < 1000); k = 20001; p = uniform(np.abs(X[m]) ** 2, k); Y = np.zeros_like(X); Y[m] = X[m] / np.sqrt(p); return Y, m.sum()
    A, m = ev(a); B, _ = ev(b); c = sf.irfft(B * np.conj(A), N); c = np.abs(c[:2 * pad]); s = np.arange(2 * pad) / SR / 2 + TURN - 12.5  # a slides along b; the turn moves by half
    near = (s > 361.3) & (s < 362.4); far = np.abs(s - TURN) > 2.5; j = np.flatnonzero(near)[c[near].argmax()]; print(f"  {name}: highest near the turn {c[near].max() / c[far].std():.1f} spreads (turn {s[j]:.3f} s), highest elsewhere {c[far].max() / c[far].std():.1f}; ratio {c[near].max() / c[far].max():.2f}", flush=True)
from scipy.ndimage import uniform_filter1d as uniform
def join(y, at):                                                          # place among 61, 1 = highest; y: piece of the wave, at: seconds of the point within it
    d = resample_poly(y[int((at - 6) * SR):int((at + 6) * SR)], 1, 20); fs = SR / 20; d = d - d.mean(); r = np.correlate(d, d, "full")[len(d) - 1:len(d) + 300]; r[0] *= 1.0005; w = solve_toeplitz(r[:-1], r[1:]); e = lfilter(np.r_[1, -w], 1, d) ** 2; e = np.convolve(e, np.ones(int(.06 * fs)) / int(.06 * fs), "valid"); t = np.arange(len(e)) / fs - 6; med = np.median(e[(np.abs(t) < 4.2)])
    top = lambda p: e[(t > p - .15 - .06) & (t < p + .15)].max() / med
    o = [top(p) for p in np.r_[np.linspace(-4, -.4, 30), np.linspace(.4, 4, 30)]]; v = top(0); return 1 + sum(q >= v for q in o), v
def vorb(y): return codec(np.stack([y, y], 1).astype(np.float32), "vorbis")[:, 0]
if __name__ == "__main__":
    x = moth()[:TOT]; rng = np.random.default_rng(77); print("(a) mirrored source")
    for k, n in ((0, "MOTH left"), (1, "MOTH right")): mirror(undo(x[:, k]), n)
    s = noise(TOT, 23, 6, rng); i = int(TURN * SR); s[i:] = s[i - (TOT - i):i][::-1]; mirror(undo(vorb(np.clip(10 ** .5 * fwd(s, .99, .5), -1, 1))), "control, mirrored source"); s = noise(TOT, 23, 6, rng); mirror(undo(vorb(np.clip(10 ** .5 * fwd(s, .99, .5), -1, 1))), "control, plain source"); del s
    print("(b) join: place of the turn among 61 points, and its height"); print("  MOTH left, right:", [join(x[int((TURN - 10) * SR):int((TURN + 10) * SR), k], 10) for k in (0, 1)])
    U, J = [], []
    for q in range(12):
        run = lambda: np.clip(10 ** .5 * fwd(noise(45 * SR, 23, 6, rng), .99, .5, t0=TURN - 30), -1, 1); a, b = run(), run(); m = 30 * SR
        U.append(join(vorb(a[m - 10 * SR:m + 10 * SR]), 10)[0]); J.append(join(vorb(np.r_[a[m - 10 * SR:m], b[m - 10 * SR:m][::-1]]), 10)[0])
    print("  unbroken controls:", sorted(U), "| joined controls:", sorted(J))
    print("(c) moments equally far before and after"); D = []
    for d in np.linspace(8, 305, 12):
        M = [[measure(x[int((t - 2) * SR):int((t - 2) * SR) + NL, k], t) for k in (0, 1)] for t in (TURN - d, TURN + d)]; q = np.mean(M[1], 0) - np.mean(M[0], 0); D.append([q[0], np.log(np.mean(M[1], 0)[1] / np.mean(M[0], 0)[1]), q[2:15].mean(), q[15:28].mean(), q[28:43].mean(), q[43], q[45], q[47]])
    D = np.array(D); z = np.nanmean(D, 0) / (np.nanstd(D, 0, ddof=1) / np.sqrt((~np.isnan(D)).sum(0))); print("  " + "; ".join(f"{n} {a:+.3f} ({b:+.1f} errors)" for n, a, b in zip(("between", "crossings (log)", "thirds 1-20 Hz", "20-400 Hz", "400-16,000 Hz", "lines low", "lines middle", "lines high"), np.nanmean(D, 0), z)))
