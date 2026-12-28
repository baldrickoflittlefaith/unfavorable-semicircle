"""Pitch and coming-and-going of bands in the averaged passage, beside test sounds.  PY -B character.py WORK SOUNDS   (loop.f32 in WORK; SOUNDS as in controls.py)"""
import sys, numpy as np
from scipy.fft import rfft, irfft
from scipy.signal import resample, butter, sosfiltfilt
W, S = sys.argv[1:3]; SR = 44100; r = np.random.default_rng(2)
def squeeze(x, g=3): x = x / x.std(); y = np.tanh(x * g); return np.where(y > 0, .5 * y, .8 * y).astype("f4")
def surrogate(x): X = rfft(x - x.mean()); return irfft(np.abs(X) * np.exp(2j * np.pi * r.random(len(X))), len(x))
def pitch(x):
    s = np.sign(x - np.median(x)).astype("f4"); o = []
    for p in range(0, len(s) - SR, SR):
        a = s[p:p + SR] - s[p:p + SR].mean(); z = irfft(np.abs(rfft(a, 2 * SR)) ** 2)[:SR]; z = z / z[0] / (1 - np.arange(SR) / SR); k = int(.005 * SR); neg = np.flatnonzero(z < 0); k = max(k, neg[0] if len(neg) else k); o.append(z[k:int(.4 * SR)].max())
    return np.array(o)
def bands(x):
    n = SR // 10; m = len(x) // n; Z = np.abs(rfft(x[:m * n].reshape(m, n) * np.hanning(n), axis=1)) ** 2; f = lambda a, b: 10 * np.log10(Z[:, a // 10:b // 10].mean(1) + 1e-12); h = f(2000, 4000); return np.array([(f(300, 550) - h).std(), (f(900, 1300) - h).std(), h.std()])
def row(n, x):
    y = squeeze(surrogate(x)); a, b = pitch(x), pitch(y); u, v = bands(x), bands(y); print(f"{n:16s} pitch: middle {np.median(a):.3f} (yardstick {np.median(b):.3f}), {100*np.mean(a > np.percentile(b, 99)):.0f}% of pieces above the yardstick's 99th percentile; bands' spread over the yardstick's: 300-550 {u[0]/v[0]:.2f}, 900-1,300 {u[1]/v[1]:.2f}; 2-4 kHz {u[2]/v[2]:.2f}", flush=True)
m = np.fromfile(W + "/loop.f32", "f4"); row("FOND left", m); row("noise", np.fromfile(W + "/noise.f32", "f4"))
for n in ("alsavoice", "robotvoice", "saints", "greensleeves"):
    x = np.fromfile(f"{S}/{n}_0.f32", "f4"); x = x - x.mean()
    for q in (4, 8, 16): row(f"{n} x{q}", squeeze(resample(x[:len(x) if q < 16 else len(x) // 2], q * (len(x) if q < 16 else len(x) // 2))))
f = np.fft.rfftfreq(4410, 1 / SR); n = 4410; M = len(m) // n; Z = np.abs(rfft(m[:M * n].reshape(M, n) * np.hanning(n), axis=1)) ** 2; e = Z[:, (f >= 900) & (f < 1300)].sum(1) / Z[:, (f >= 500) & (f < 800)].sum(1); hi = e > np.percentile(e, 97); lo = e < np.median(e)
print("the 3% of moments with most at 900-1,300 Hz, against the lower half, dB by pitch:", " ".join(f"{a}:{10*np.log10(Z[hi][:, (f>=a)&(f<a+100)].mean()/Z[lo][:, (f>=a)&(f<a+100)].mean()):.1f}" for a in list(range(0, 2000, 100)) + list(range(2000, 5000, 300))))
t = np.array([]); s = np.sign(m + .15); c = np.flatnonzero(s[1:] != s[:-1]); d = np.diff(c) / SR * 1000; print("time between jumps, ms: 1%, 10%, half, 90%, 99%:", np.round(np.percentile(d, [1, 10, 50, 90, 99]), 2))
