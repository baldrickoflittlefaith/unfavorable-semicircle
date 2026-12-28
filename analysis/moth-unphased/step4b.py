"""Step 4b: how much of a known source comes back? Run: python -B step4b.py"""
from step2c import *
def undo(y, t0, fb, wet, n=1 << 16):
    f = np.fft.rfftfreq(n, 1 / SR); u = np.pi * f / SR; u[-1] *= .9999; h = np.hanning(n); z = np.zeros(len(y))
    for a in range(0, len(y) - n, n // 4): A = np.exp(-48j * np.arctan(np.tan(u) / cgain(t0 + (a + n / 2) / SR))); H = wet * A / (1 - fb * np.exp(-2j * u) * A) + 1 - wet; z[a:a + n] += np.fft.irfft(np.fft.rfft(y[a:a + n] * h) * np.conj(H) / (np.abs(H) ** 2 + 1e-5), n) / 2
    return z
def like(z, s):
    Z, S = np.fft.rfft(z), np.fft.rfft(s); f = np.fft.rfftfreq(len(z), 1 / SR); o = []
    for l, h in ((100, 500), (500, 2000), (2000, 6000), (6000, 16000)):
        m = (f > l) & (f < h); w = lambda X: X[m] / np.sqrt(np.convolve(np.abs(X[m]) ** 2, np.ones(201) / 201, "same")); Q = np.zeros(len(f), complex); Q[m] = w(Z) * np.conj(w(S)); c = np.fft.irfft(Q, len(z)) * len(z) / 2 / m.sum(); o.append(np.abs(np.r_[c[:3000], c[-3000:]]).max())
    return o
if __name__ == "__main__":
    rng = np.random.default_rng(8); R = {}
    for t in (10, 100, 200, 300, 400, 500, 600):
        s = noise(30 * SR, 23, 6, rng); y = fwd(s, .99, .5, t0=t); l = np.clip(y * 10 ** .5, -1, 1); v = codec(np.stack([l, l], 1), "vorbis")[:, 0]
        for n, q in (("no limit", y), ("limit", l), ("limit and Vorbis", v)):
            for wet in (.5, .3): z = undo(q, t, .99, wet); R.setdefault((n, wet), []).append(like(z[6 * SR:26 * SR], s[6 * SR:26 * SR]))
    for k, v in R.items(): print(f"{k[0]}, reversed with wet {k[1]}: likeness with the true source at 100-500, 500-2,000, 2,000-6,000, 6,000-16,000 Hz: {np.round(np.mean(v, 0), 3)}; lowest and highest moment {np.round(np.min(v, 0), 3)} {np.round(np.max(v, 0), 3)}")
