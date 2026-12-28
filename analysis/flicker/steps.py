"""Is the quiet slope under CRIMP's flicker RECOVER's left channel?   python3 steps.py CRIMP RECOVER LIST"""
import subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d
from scipy.signal import fftconvolve


def sound(p, seconds=600):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-t", str(seconds), "-vn", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(b, "f4"); x = x[:len(x) // 20 * 20].reshape(-1, 10, 2).mean(1).T
    return x.astype(float)                                  # 4,410 values a second


def like(a, x, quiet=None):
    """likeness of a with every place of x, without the straight slope of each"""
    n = len(a); t = np.arange(n) - (n - 1) / 2; t /= np.linalg.norm(t)
    if len(x) < n: return np.zeros(1)
    z = a - a.mean() - (a @ t) * t; z /= np.linalg.norm(z)
    over = lambda k: fftconvolve(x, k[::-1], "valid")
    s = np.concatenate([[0], np.cumsum(x)]); s2 = np.concatenate([[0], np.cumsum(x * x)])
    e = s2[n:] - s2[:-n] - (s[n:] - s[:-n]) ** 2 / n - over(t) ** 2
    v = over(z) / np.sqrt(np.maximum(e, 1e-9)); v[e < n * 1e-8] = 0
    if quiet: v[maximum_filter1d(np.abs(x), n, origin=-(n // 2))[:len(v)] > quiet] = 0
    return v


c, r = sound(sys.argv[1])[0], sound(sys.argv[2])[0]; a = c[441:2778]; v = like(a, r)
left = v.copy(); print("CRIMP's left channel, 0.10 to 0.63 s, in RECOVER's left channel: likeness, second")
for _ in range(6):
    i = left.argmax(); print("  %.3f at %.4f" % (left[i], i / 4410), "-> frame 0 of CRIMP is at frame %.2f of RECOVER" % ((i - 441) / 147)); left[max(0, i - 1000):i + 1000] = -1
i = v[int(3.5 * 4410):int(4.6 * 4410)].argmax() + int(3.5 * 4410); b = r[i:i + len(a)]
g = np.polyfit(b, a, 1); print("height of CRIMP's = %.3f x RECOVER's + %.4f; rest %.5f, one step of RECOVER is 0.00215" % (*g, np.std(a - np.polyval(g, b))))
print("backward %.3f, upside down %.3f" % (like(a[::-1], r).max(), like(-a, r).max()))
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[3])]; best = []
rows = [x for x in rows if x[1] not in ("crimp", "recover") and x[0] != "belt"]; rows = rows[::max(1, len(rows) // 100)][:100]
for x in rows:
    s = sound(x[4], 300)
    if s.size: best.append(max((float(like(a, ch, .12).max()), x[1]) for ch in s))
print(len(best), "other soundtracks, first 5 minutes, quiet parts: highest", sorted(best)[::-1][:5], "| with none quiet:", sum(b[0] == 0 for b in best))

print("the same piece of RECOVER's four rounds, each with each:")
k = [i + round(j * 1.7292 * 4410) for j in (-2, -1, 0, 1)]
for p in k: print("  second %.3f:" % (p / 4410), ["%.3f" % like(r[p:p + len(a)], r[max(0, q - 20):q + len(a) + 20]).max() for q in k], "with CRIMP %.3f" % like(a, r[p - 20:p + len(a) + 20]).max())
