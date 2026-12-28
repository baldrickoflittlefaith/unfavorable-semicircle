"""Step 3: the reversal itself: lines before and after, for MOTH and for noise sent through the same chain. Run: python -B step3.py"""
from step2c import *
from numpy.lib.stride_tricks import sliding_window_view
s = np.load(f"{W}/chosen.npy", allow_pickle=True)[0]; print("chain used for the control:", s); x = moth(); To, Te = T[ODD], T[~ODD]
def lines(segs, T): return np.nanmean([measure(y, t)[43:] for y, t in zip(segs, T)], 0)
def cutm(T, k): return [x[int((t - 8) * SR):int((t + 2.5) * SR), k] for t in T]
def undo(segs, T, fb, wet):
    if wet == 1: return [inv(y, fb, t0=t - 8, stages=False)[6 * SR:6 * SR + NL] for y, t in zip(segs, T)]
    o = []
    for y, t in zip(segs, T):                                             # other mixes: divided by the effect's curve in blocks of 0.37 s, overlapping by three quarters
        y = np.asarray(y)[5 * SR:]; n = 1 << 14; h = np.hanning(n); f = np.fft.rfftfreq(n, 1 / SR); u = np.pi * f / SR; u[-1] *= .9999; z = np.zeros(len(y))
        for a in range(0, len(y) - n, n // 4): A = np.exp(-48j * np.arctan(np.tan(u) / cgain(t - 3 + (a + n / 2) / SR))); H = wet * A / (1 - fb * np.exp(-2j * u) * A) + 1 - wet; z[a:a + n] += np.fft.irfft(np.fft.rfft(y[a:a + n] * h) * np.conj(H) / (np.abs(H) ** 2 + 1e-3), n) / 2
        o.append(z[SR:SR + NL])
    return o
def ctl(T, seed):
    rng = np.random.default_rng(seed); Y = [np.clip(10 ** (s[5] / 20) * fwd(noise(16 * SR, s[1], 6, rng), s[3], s[4], t0=max(t - 13, 0))[5 * SR:int(15.5 * SR)], -1, 1) for t in T]; n = len(Y[0]); z = codec(np.stack([np.concatenate(Y)] * 2, 1) * [1, .5], "vorbis")[:, 0]; return [z[i * n:(i + 1) * n] for i in range(len(Y))]
D = {"MOTH left": lambda T: cutm(T, 0), "MOTH right": lambda T: cutm(T, 1), "control": lambda T: ctl(T, 31)}
G = [(fb, 1.) for fb in (0., .2, .4, .5, .6, .7, .8, .9, .99)] + [(fb, w) for w in (.8, .5, .3) for fb in (.5, .8, .99)]
for n, f in D.items():
    o, e = f(To), f(Te); R = {k: lines(undo(o, To, *k), To) for k in G}; b = min(R, key=lambda k: np.abs(R[k]).mean()); be = lines([y[6 * SR:6 * SR + NL] for y in e], Te); a = lines(undo(e, Te, *b), Te); t = lines(undo(e, Te, .99, .5), Te)
    print(f"{n}: best on odd: feedback {b[0]}, wet {b[1]}. Even stretches, height of the lines in five bands, dB: before {np.round(be, 1)}, mean height {np.abs(be).mean():.2f}; after {np.round(a, 1)}, mean {np.abs(a).mean():.2f}; with the chain's own feedback .99: {np.round(t, 1)}, mean {np.abs(t).mean():.2f}", flush=True); print("   odd, mean height by setting:", {k: round(float(np.abs(v).mean()), 2) for k, v in R.items()})
