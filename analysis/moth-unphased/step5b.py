"""Step 5b: is the source mirrored at 361.83 s? Low pitches. Run: python -B step5b.py"""
from step2c import *
from step4b import undo
from scipy.signal import resample_poly, butter, sosfiltfilt
Q = 20; fs = SR / Q; TURN = 361.83
def low(y): z = undo(y, 0., .99, .5); d = resample_poly(z[:len(z) // Q * Q], 1, Q); return sosfiltfilt(butter(4, (2, 100), "band", fs=fs, output="sos"), d)
def go(y, name):
    d = low(y); i = int(TURN * fs); n = int(290 * fs); w = int(.5 * fs); d = d / np.sqrt(np.convolve(d ** 2, np.ones(w) / w, "same") + 1e-12); a = d[i - n:i][::-1]; pad = int(25 * fs); b = d[i - pad:i + n + pad]; N = 1 << 21; c = np.fft.irfft(np.fft.rfft(b, N) * np.conj(np.fft.rfft(a, N)), N)[:2 * pad] / n; c = np.abs(c); s = np.arange(2 * pad) / fs / 2 + TURN - 12.5; near = (s > 361.3) & (s < 362.4); far = np.abs(s - TURN) > 2.5; j = np.flatnonzero(near)[c[near].argmax()]
    print(f"{name}: likeness near the turn {c[near].max():.4f} (at {s[j]:.3f} s), highest elsewhere {c[far].max():.4f}, ratio {c[near].max() / c[far].max():.2f}", flush=True)
if __name__ == "__main__":
    x = moth(); [go(x[:, k], n) for k, n in ((0, "MOTH left"), (1, "MOTH right"))]; T_ = len(x); rng = np.random.default_rng(78)
    for q in range(3):
        for m in (True, False):
            s = noise(T_, 23, 6, rng); i = int(TURN * SR)
            if m: s[i:] = s[i - (T_ - i):i][::-1]
            y = np.clip(10 ** .5 * fwd(s, .99, .5), -1, 1); go(codec(np.stack([y, y], 1), "vorbis")[:, 0], "control, mirrored source" if m else "control, plain source")
