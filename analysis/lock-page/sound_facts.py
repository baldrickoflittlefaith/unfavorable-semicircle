"""Three things about LOCK's sound: where the two sides agree (the voice), whether the wave's average is zero, and at what distances the
right side repeats. GSM sound would repeat every 160 samples.
Run from the project's top folder, with LOCK's sound as raw floats:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32 ; python3 -I analysis/lock-page/sound_facts.py LOCK.f32 > analysis/lock-page/sound_facts.txt"""
import numpy as np, sys, collections
a = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2).astype(float); R = 48000
half = a[:len(a) // 24000 * 24000].reshape(-1, 24000, 2)
c = np.nan_to_num([np.corrcoef(h.T)[0, 1] for h in half])
print(f"length {len(a) / R:.2f} s; left with right over the whole video {np.corrcoef(a.T)[0, 1]:+.4f} (1 is the same, 0 unrelated)")
print("half seconds in the first minute where they agree by more than 0.2:", [(i / 2, round(float(c[i]), 2)) for i in range(120) if abs(c[i]) > .2])
m = a[:len(a) // R * R].reshape(-1, R, 2).mean(1)
print(f"average of each second, left: within 0.02 of zero in {(abs(m[:, 0]) < .02).mean():.1%}, furthest {abs(m[:, 0]).max():.3f}; left at 60 s runs from {a[60 * R:61 * R, 0].min():.2f} to {a[60 * R:61 * R, 0].max():.2f}")
W = 10 * R; best = collections.Counter(); at = []
for i in range(len(a) // W):
    s = a[i * W:(i + 1) * W, 1]; s = s - s.mean(); f = np.fft.rfft(s, 1 << 20); r = np.fft.irfft(f * f.conj(), 1 << 20)[:700]; r = r / r[0] * W / (W - np.arange(700))
    k = [j for j in range(60, 600) if r[j] > r[j - 1] and r[j] > r[j + 1]]; best[max(k, key=lambda j: r[j]) if k else 0] += 1; at.append((r[160], r[128], r[198]))
at = np.array(at); near = sum(v for k, v in best.items() if 158 <= k <= 162)
print(f"right side in {len(at)} pieces of 10 s. Distance of the strongest repeat, and how many pieces (0 is none):", best.most_common(12))
print(f"pieces whose strongest repeat is 158 to 162 samples: {near}. Highest likeness at 160 samples {at[:, 0].max():.2f}; at 128, {at[:, 1].max():.2f}; at 198, {at[:, 2].max():.2f}")
