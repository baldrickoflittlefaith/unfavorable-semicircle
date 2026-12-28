"""Test 7b: a regular beat of 17 to 21 a second in LIMIT's tone near 387 Hz? Run with scipy: python -B limit_comb.py"""
import subprocess, glob, numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert
SR = 4000; X = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob("one-offs/second-channel/LIMIT-*.webm")[0], "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype(float)
N = int(4.6 * SR); f = np.fft.rfftfreq(1 << 16, 1 / SR); w = np.hanning(N)
def height(e): e = e / (e.mean() + 1e-9) - 1; M = np.abs(np.fft.rfft(e * w, 1 << 16)); a = (f >= 17) & (f <= 21); j = np.flatnonzero(a)[M[a].argmax()]; return M[j] / np.median(M[(f > 3) & (f < 40)]), f[j], M[(f > 3) & (f < 40)].max() / M[j]
band = butter(4, (330, 440), "band", fs=SR, output="sos")
for ch in (0, 1):
    b = sosfiltfilt(band, X[:, ch]); e = np.abs(hilbert(b)); lim = .02 * np.quantile(e, .999); R = [(*height(e[i:i + N]), i / SR) for i in range(0, len(e) - N, SR // 2) if (e[i:i + N] > lim).mean() > .8]; R.sort(reverse=True)
    print(f"{'left' if ch == 0 else 'right'}: {len(R)} windows with the tone; highest lines from 17 to 21 a second (height, rate, strongest line of 3 to 40 over it, second):", [tuple(round(v, 1) for v in r) for r in R[:5]])
b = sosfiltfilt(band, X[:, 1]); i = 2770 * SR; g = np.zeros(len(b)); t = np.arange(N) / SR
for d in (.5, .25, .1): p = b[i:i + N] * (1 + d * np.cos(2 * np.pi * 87 / 4.6 * t)) / (1 + d); print(f"planted, {d:.0%} deep: height {height(np.abs(hilbert(p)))[0]:.1f}; without {height(np.abs(hilbert(b[i:i + N])))[0]:.1f}")
