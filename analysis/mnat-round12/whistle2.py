"""LANYARD's whistle: does the wave return, and is it a tone or noise? python -B whistle2.py ; marks: CHECKS.txt, test 5b."""
from whistle import *
r, x = sound(glob.glob(f"{P}/archive-org/unfavorable-semicircle-archive/extracted/*/Second YouTube/*LANYARD.mp4")[0]); x = x[:, 0]
def back(z, r, lo=.3, hi=14.):
    "likeness of the complex wave with itself at every distance; quiet and loud moments weigh the same"
    z = z / np.maximum(abs(z), 1e-3 * np.median(abs(z)) + 1e-9) * np.minimum(abs(z), np.median(abs(z))); n = len(z); m = 2 * n; F = np.fft.fft(z, m); c = np.fft.ifft(F * np.conj(F))[:n]; e = np.r_[0, np.cumsum(abs(z) ** 2)]; k = np.arange(int(lo * r), min(int(hi * r), n - r)); return k / r, abs(c[k]) / np.sqrt((e[n] - e[k]) * e[n - k])
for lo, hi in ((2680, 2790), (2000, 2650), (2850, 3800)):
    z = band(x, r, lo, hi)[::4]; q = r / 4
    for a, b in ((0, 32), (45, 88)):
        t, s = back(z[int(a * q):int(b * q)], q); off = abs((t + .333325) % .66665 - .333325) > .02; on = ~off; i, j = np.argmax(np.where(on, s, 0)), np.argmax(np.where(off, s, 0)); o = np.argsort(-np.where(on, s, 0)); top = []
        for k in o:
            if all(abs(t[k] - u) > .1 for u, _ in top): top.append((round(float(t[k]), 4), round(float(s[k]), 3)))
            if len(top) == 6: break
        print(f"{lo} to {hi} Hz, {a} to {b} s: best near a multiple of the beat {top} | best elsewhere {t[j]:.4f} s {s[j]:.3f}", flush=True)
def fourth(z, n):
    m = len(z) // n; Z = abs(z[:m * n].reshape(m, n)) ** 2; p = Z.mean(1); ok = p > np.median(p) / 10; return float(np.median((Z ** 2).mean(1)[ok] / p[ok] ** 2)), float((Z[ok] ** 2).mean() / Z[ok].mean() ** 2)
def meas(y): z = band(y, r, 2680, 2790)[::16]; n = int(.2 * r / 16); return [round(v, 3) for v in fourth(z, n)] + [round(fourth(z, int(1.0 * r / 16))[0], 3)]
z = band(x, r, 2680, 2790); X = np.fft.rfft(np.real(z)); t = np.arange(len(x)) / r; w = gaussian_filter(rng.normal(0, 1, len(x)), .1 * r); w *= 8 / w.std()
print("fourth power (middle of 0.2 s pieces, all pooled, middle of 1 s pieces): LANYARD", meas(x), "| noise of the same spectrum", [meas(np.fft.irfft(abs(X) * np.exp(2j * np.pi * rng.random(len(X))), len(x))) for _ in range(3)], "| tone wavering by 8 Hz", meas(np.sin(2 * np.pi * (2733 * t + np.cumsum(w) / r))))
