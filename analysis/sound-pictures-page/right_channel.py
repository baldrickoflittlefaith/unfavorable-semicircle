"""Does LOCK's right channel repeat in 160-sample blocks once we allow for slowing down?  Three separate measurements:
 1. how far apart the exact repeats are;  2. the highest pitch the sound holds, which gives the sample rate it had before it was slowed
 (a sound of N samples a second holds nothing above N/2);  3. whether the sound changes only at the edges of those blocks.
Run from the project's top folder, with LOCK's sound as raw floats:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  python3 -I analysis/sound-pictures-page/right_channel.py LOCK.f32 > analysis/sound-pictures-page/right_channel.txt"""
import numpy as np, sys
R = 48000; x = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2)[:, 1].astype(float); i = np.arange(len(x))
at = lambda t: np.interp(t, i, x)

print("1. distance between repeats, in samples, and how alike they are (1 is identical), in ten steady stretches")
for s in (12, 52, 112, 182, 352, 642, 912, 1192, 1392, 1522):
    y = x[s * R:s * R + 9 * R]; j = np.arange(len(y)); t = np.arange(0, 8 * R, 5.); best = max((np.corrcoef(np.interp(t, j, y), np.interp(t + P, j, y))[0, 1], P) for P in np.arange(11790, 11841, .2))
    print(f"   from {s // 60}:{s % 60:02d}  {best[1]:.1f}  {best[0]:.3f}")
P = 160 * R / 650; print(f"   160 samples at 650 a second would be {P:.1f}")

n = 1 << 16; pw = 0
for s in range(0, len(x) - n, n // 2): pw = pw + np.abs(np.fft.rfft(x[s:s + n] * np.hanning(n))) ** 2
f = np.fft.rfftfreq(n, 1 / R); lev = lambda a, b: 10 * np.log10(pw[(f >= a) & (f < b)].mean())
print("2. strength in decibels by pitch, against 300 to 310 Hz:", *(f"{a}: {lev(a, a + 5) - lev(300, 310):.0f}" for a in range(290, 360, 5)))

D = 8; t = np.arange(P, len(x) - 1, D); a = at(t); d = a - at(t - P); k = int(P / D); w = 64
rms = np.sqrt(np.convolve(a * a, np.ones(k) / k, "same")); e = np.sqrt(np.convolve(d * d, np.ones(w) / w, "same")); r = e / np.maximum(rms, .02); on = rms > .02
print(f"3. there is sound {on.mean():.0%} of the time; of that, the wave is within a fifth of the one a block earlier {(r[on] < .2).mean():.0%} of the time")
st = []; last = -1e9
for j in np.flatnonzero(r > .3):
    if t[j] - last > .6 * P: st.append(t[j] + w * D / 2)
    last = t[j]
ph = (np.array(st) % P) / P; h = np.histogram(ph, 20, (0, 1))[0]
print(f"   {len(st)} clear changes. Where in the block they start, in twentieths: {h.tolist()}; busiest three in a row {max(h[j] + h[(j + 1) % 20] + h[(j + 2) % 20] for j in range(20))}, spread evenly it would be about {3 * len(st) / 20:.0f}")
