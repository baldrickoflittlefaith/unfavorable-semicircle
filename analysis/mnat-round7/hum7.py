"""hum7.py : marks for the speed of CREM and DEPTH that need no text: hum lines, words a second, pitch of the voice, upper edge. Run from the project folder"""
import json, subprocess, sys, numpy as np
from scipy.ndimage import median_filter
FS = 11025
def load(f, a=0, d=None):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-i", f] + (["-t", str(d)] if d else []) + ["-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout; return np.frombuffer(r, "<f4").astype(float)
def spec(x, n):
    w = np.hanning(n); k = range(0, len(x) - n + 1, n // 2); return np.mean([np.abs(np.fft.rfft(x[i:i+n] * w)) ** 2 for i in k], 0)
def lines(x, sec=8):
    n = int(sec * FS); h = len(x) // 2; f = np.fft.rfftfreq(n, 1 / FS); R = []
    for y in (x[:h], x[h:]): p = 10 * np.log10(spec(y, n) + 1e-20); R.append(p - median_filter(p, int(6 * sec) | 1))
    ok = (f > 25) & (f < 500); m = np.minimum(*R); i = np.argsort(-m * ok)[:6]; return [(round(float(f[k]), 2), round(float(m[k]), 1)) for k in i if ok[k]], {q: round(float(m[(f > q - .7) & (f < q + .7)].max()), 1) for q in (32.3, 38.7, 40, 48, 50, 60, 64.5, 77.4, 80, 96, 100, 120)}
def pitch(x, lo=60, hi=400, win=.06):
    """autocorrelation pitch of the louder frames, share of clear ones"""
    n = int(win * FS); k = np.arange(0, len(x) - n, n // 3); X = x[k[:, None] + np.arange(n)] * np.hanning(n); e = (X ** 2).sum(1); X = X[e > np.percentile(e, 60)]; A = np.fft.irfft(np.abs(np.fft.rfft(X, 4 * n)) ** 2); w = np.fft.irfft(np.abs(np.fft.rfft(np.hanning(n), 4 * n)) ** 2); a, b = int(FS / hi), int(FS / lo); r = A[:, a:b] / w[a:b] / (A[:, :1] / w[0]); j = r.argmax(1); c = r.max(1) > .6; f = FS / (a + j[c]); return len(f), round(float(c.mean()), 2), np.round(np.percentile(f, [10, 25, 50, 75, 90]), 0).tolist() if len(f) else None
C = json.load(open("analysis/crem-control/cases.json")); rate = np.array([c["words"] / (c["b"] - c["a"]) for c in C]); cr = 43 / (37.68 - 19.1)
print("words a second: 24 readers, 5 25 50 75 95 %:", np.round(np.percentile(rate, [5, 25, 50, 75, 95]), 2), "| CREM lines 7 to 12: %.2f, 1.25 times faster %.2f, 1.4 times %.2f; readers as fast or faster: %d, %d, %d of 24" % (cr, cr * 1.25, cr * 1.4, (rate >= cr).sum(), (rate >= 1.25 * cr).sum(), (rate >= 1.4 * cr).sum()))
x = load("one-offs/second-channel/CREM-XCDr5WjuMbw.webm", 1.2, 39.6); print("CREM hum:", *lines(x, 4)); print("CREM pitch (frames, share clear, 10 25 50 75 90 %):", pitch(x))
x = load("analysis/mnat-round3/DEPTH-files-in-order.mp3"); print("DEPTH hum:", *lines(x)); print("DEPTH pitch 60 to 400 Hz:", pitch(x)); print("DEPTH pitch 100 to 600 Hz:", pitch(x, 100, 600))
p = spec(x, 4096); f = np.fft.rfftfreq(4096, 1 / FS); b = [(round(a), round(float(10 * np.log10(p[(f >= a) & (f < a * 1.06)].mean() / p[(f > 100) & (f < 500)].mean())), 1)) for a in np.geomspace(200, 2500, 30)]; print("DEPTH spectrum, dB:", b)
