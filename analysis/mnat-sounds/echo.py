"""Claim C: is a sound added to itself, turned upside down, after a delay? Level of x(t) + x(t - d) against x(t) for every d.
Usage: python -B echo.py > echo.txt   (project folder; ffmpeg; under 500 MB)"""
import subprocess, numpy as np
from scipy.signal import fftconvolve
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐"; R = 16000
def snd(n, s, t, how="mono"):
    af = ["-ac", "1"] if how == "mono" else ["-af", "pan=mono|c0=" + how]
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-t", str(t), "-i", A + n + ".mp4", "-map", "0:a:0", *af, "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)
def curve(x, top=2.0):          # normalised likeness c(d) of x(t) with x(t-d), and the level of the sum in dB against x
    x = x - x.mean(); n = len(x); m = min(int(top * R), n // 2); a = fftconvolve(x, x[::-1])[n - 1:n - 1 + m]; e = np.r_[0, np.cumsum(x * x)]; i = np.arange(m)
    late = e[n] - e[i]; early = e[n - i]; return a / np.sqrt(late * early), 10 * np.log10((late + early + 2 * a) / late)
def best(x, lo=.005, hi=1.0):
    c, l = curve(x); a, z = int(lo * R), min(int(hi * R), len(l)); k = a + int(l[a:z].argmin()); return k / R * 1000, l[k], c, l
def at(c, ms, w=1.0): k = int(ms * R / 1000); j = int(w * R / 1000); s = c[k - j:k + j + 1]; return float(s[np.abs(s).argmax()]) if len(s) else float("nan")
print("RUN. Deepest level of x(t) + x(t - d) over all d from 5 ms to 1 s; likeness (sign kept) at 1, 2, 3, 4, 5 times that d")
for s, t in ((10.0, 4.5), (10.2, 13.5), (25.5, 6), (32.5, 3.5), (37.5, 3), (40, 4), (48.5, 46), (95.6, 12.4), (108.8, 6.6), (116.4, 11.2), (129.5, 13.5)):
    x = snd("RUN", s, t); d, l, c, L = best(x); print(f"   {s:6.1f} to {s + t:6.1f} s: d {d:7.2f} ms, {l:+.2f} dB; at 375.88 {L[int(.37588 * R)]:+.2f}, at 377.40 {L[int(.3774 * R)]:+.2f}, middle of all d {np.median(L[80:R]):+.2f} | likeness", " ".join(f"{at(c, k * d):+.2f}" for k in (1, 2, 3, 4, 5) if k * d < len(c) / R * 1000 - 2))
x = snd("RUN", 10.0, 4.5)
print("   10.0 to 14.5 s, the ten deepest separate d (ms, dB):", end=" "); c, L = curve(x); o = np.argsort(L[80:R]) + 80; got = []
for k in o:
    if all(abs(k - g) > 80 for g in got): got.append(k)
    if len(got) == 10: break
print("  ".join(f"{g / R * 1000:.1f}: {L[g]:+.2f}" for g in got))
print("PORT. Deepest d in stretches of 20 s and 5 s; the level at 68.84 ms")
for s, t in ((0, 5), (0, 20), (2, 20), (30, 20), (100, 20), (300, 20), (500, 20), (715.354, 20), (4409, 5.5), (4400, 18)):
    x = snd("PORT", s, t); d, l, c, L = best(x); q = L[80:min(R, len(L))]; k = int(.06884 * R); w = L[k - 32:k + 33]; print(f"   {s:7.1f} s, {t:4.1f} s long: d {d:7.2f} ms {l:+.2f} dB | within 2 ms of 68.84: {w.min():+.2f} at {(k - 32 + w.argmin()) / R * 1000:.2f} | deeper d elsewhere {100 * (q < w.min()).mean():.1f}% | middle {np.median(q):+.2f}")
print("NODE's five sounds")
for n, s, t in (("squeal 8:04", 483.8, 3), ("squeal 20:40", 1240.4, 3), ("high noise 23:28", 1407.77, .92), ("crunching 58:49", 3529, 33), ("melody 2:16:59", 8219.4, 11.2)):
    x = snd("NODE", s, t); d, l, c, L = best(x, .005, min(1., t / 2.2)); print(f"   {n:17s}: d {d:7.2f} ms {l:+.2f} dB | likeness at 1 to 3 d", " ".join(f"{at(c, k * d):+.2f}" for k in (1, 2, 3) if k * d < len(c) / R * 1000 - 2), f"| middle {np.median(L[80:]):+.2f}")
