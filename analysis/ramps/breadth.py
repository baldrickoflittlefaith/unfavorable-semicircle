"""BREADTH as three signals. Delays between channels, spectra, X-Y plots, sound files. Uses the 1-in-1 file (breadth-0.s1)."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
import wave
x = load([DATA + "/breadth-0.s1.rgb"]); print(len(x), "frames", len(x) / 30 / 60, "minutes; mean", x.mean(0).round(1), "sd", x.std(0).round(1))
d = np.abs(np.diff(x, axis=0)).max(1); print("share of frames equal to the one before", (d == 0).mean().round(3), "change by frame mod 2..5", [[round(float(d[i::m].mean()), 1) for i in range(m)] for m in (2, 3, 4, 5)])
z = (x - x.mean(0)) / x.std(0); n = len(z)
for a, b in ((0, 1), (1, 2), (0, 2), (0, 0), (1, 1), (2, 2)):
    m = 1 << (2 * n).bit_length(); c = np.fft.irfft(np.fft.rfft(z[:, b], m) * np.fft.rfft(z[:, a], m).conj(), m) / n; c = np.r_[c[-200000:], c[:200001]]
    if a == b: c[200000 - 0] = 0
    i = np.argsort(-np.abs(c))[:8]; print("RGB"[a] + ">" + "RGB"[b], [(int(j - 200000), round(float(c[j]), 3)) for j in i])
f = np.abs(np.fft.rfft(z[:n // 4096 * 4096].reshape(-1, 4096, 3) * np.hanning(4096)[None, :, None], axis=1)) ** 2; s = f.mean(0)[1:]
print("spectral flatness (1 = white noise)", (np.exp(np.log(s).mean(0)) / s.mean(0)).round(3)); t = np.argsort(-s, 0)[:6] + 1; print("strongest bins of 2048", t.T.tolist(), "power over median", (np.sort(s, 0)[::-1][:3] / np.median(s, 0)).round(1).T.tolist())
print("kurtosis (noise 3)", (z ** 4).mean(0).round(2)); h = [np.histogram(x[:, c], 32, (0, 256))[0].tolist() for c in range(3)]; print(*h, sep="\n")
for r in (8000, 22050, 44100):
    with wave.open(f"{OUT}/breadth-0-{r}Hz-red-left-green-right.wav", "wb") as w:
        w.setparams((2, 2, r, 0, "NONE", "")); k = min(n, r * 12); w.writeframes((z[:k, :2] / 4).clip(-1, 1).__mul__(30000).astype("<i2").tobytes())
