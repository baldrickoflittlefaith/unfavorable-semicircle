"""Reading pieces of sound and picture, lining two copies up, and the marks S1 to S4 of CHECKS.txt. Imported by the other scripts."""
import subprocess, numpy as np
from scipy import ndimage, signal
from scipy.fft import next_fast_len
R = 44100
ff = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]

kept = {}
def sound(path, start, length, channels, whole=0):
    """as sound_, but a file of whole seconds is read once and cut in memory"""
    if not whole or whole > 800: return sound_(path, start, length, channels)
    if (path, channels) not in kept:
        if len(kept) > 3: kept.pop(next(iter(kept)))
        kept[path, channels] = sound_(path, 0, whole + 5, channels).astype("<f4")
    a = round(start * R); n = round(length * R); out = np.zeros((n, channels)); x = kept[path, channels][max(a, 0):max(a + n, 0)]; out[max(-a, 0):max(-a, 0) + len(x)] = x
    return out

def sound_(path, start, length, channels):
    """length seconds from start at 44,100 samples a second; before 0 and past the end it is silence"""
    s0 = max(0.0, start)
    raw = subprocess.run(ff + ["-ss", f"{s0:.3f}", "-t", f"{length + start - s0:.3f}", "-i", "file:" + path, "-map", "0:a:0", "-vn", "-ac", str(channels), "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, "<f4").reshape(-1, channels).astype(np.float64); n = round(length * R); out = np.zeros((n, channels)); lead = round((s0 - start) * R)
    x = x[:n - lead]; out[lead:lead + len(x)] = x
    return out

def spectrum(x):
    """mean power in bands of 100 Hz of a one-dimensional sound, dB of full scale"""
    f, p = signal.welch(x, R, window=("kaiser", 14), nperseg=8192, scaling="spectrum")
    return np.array([10 * np.log10(p[(f >= a) & (f < a + 100)].sum() + 1e-20) for a in range(0, 22000, 100)])

def edge(bands):
    ok = np.flatnonzero((bands > bands.max() - 90) & (bands > -110))
    return int(ok[-1] + 1) * 100 if len(ok) else 0

def shifted(x, d):
    """x moved d samples earlier, d may be a fraction"""
    n = len(x); return np.fft.irfft(np.fft.rfft(x) * np.exp(2j * np.pi * np.fft.rfftfreq(n) * d), n)

def line_up(a, b, most):
    """b (longer by `most` samples on both sides) cut and moved so that it fits a. Gives the cut b, the shift in samples and the likeness."""
    n = len(a); N = signal.fftconvolve(b, a[::-1], "valid"); c = np.r_[0, (b ** 2).cumsum()]
    norm = np.sqrt(np.maximum(c[n:] - c[:-n], 1e-12) * max((a ** 2).sum(), 1e-12)); s = N / norm; k = int(np.argmax(np.abs(s)))
    f = 0.0
    if 0 < k < len(s) - 1:
        y0, y1, y2 = np.abs(s[k - 1:k + 2]); den = y0 - 2 * y1 + y2; f = 0.5 * (y0 - y2) / den if den else 0.0
        f = float(np.clip(f, -.5, .5))
    best = b[k:k + n]
    if n > 64 and abs(s[k]) > .3:                       # fine search for the fraction
        lo, hi = max(0, k - 64), min(len(b), max(0, k - 64) + next_fast_len(n + 128, real=True)); w = b[lo:hi]; tries = [(float(np.dot(shifted(w, g)[k - lo:k - lo + n], a)), g) for g in np.linspace(f - .3, f + .3, 7)]
        f = max(tries, key=lambda q: abs(q[0]))[1]; best = shifted(w, f)[k - lo:k - lo + n]
    return best, k + f - most, float(s[k])

def cells(x):
    _, _, z = signal.stft(x, R, "hann", 1024, 512, padded=False, boundary=None); p = np.abs(z) ** 2 + 1e-24
    return p, ndimage.uniform_filter(p, (31, 9)) + 1e-22

def holes(a, b, top):
    """counts of cells (500 Hz to top): only a empty, only b empty, all looked at (neighbourhood above -100 dB of full scale in both)"""
    pa, na = cells(a); pb, nb = cells(b); lo, hi = int(500 / R * 1024), max(int(top / R * 1024), int(500 / R * 1024) + 1); s = slice(lo, hi)
    pa, na, pb, nb = pa[s], na[s], pb[s], nb[s]; live = (na > 1e-13) & (nb > 1e-13)
    return int((live & (pa < na * 1e-3) & (pb > nb * 1e-2)).sum()), int((live & (pb < nb * 1e-3) & (pa > na * 1e-2)).sum()), int(live.sum())

BANDS = [(0, 500), (500, 4000), (4000, 8000), (8000, 16000), (16000, 22050)]
def agreement(a, b):
    """power of sound a and of a - g b in the five bands, and g"""
    g = float(np.dot(a, b) / max(np.dot(b, b), 1e-12)); f = np.fft.rfftfreq(len(a), 1 / R); w = np.hanning(len(a)); A = np.abs(np.fft.rfft(a * w)) ** 2; D = np.abs(np.fft.rfft((a - g * b) * w)) ** 2
    return np.array([[X[(f >= l) & (f < h)].sum() for l, h in BANDS] for X in (A, D)]), g
