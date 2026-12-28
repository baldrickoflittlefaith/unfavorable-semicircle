"""same-tones.png: 20 seconds of the second tone recording in three forms, as spectrograms, and the likeness of the first two with the third.
From the project folder, after clips.sh:  python figure.py > figure.txt     numpy, scipy, matplotlib, Pillow, ffmpeg"""
import subprocess, sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages"]; from kit import *; from scipy.signal import spectrogram, butter, sosfiltfilt; from matplotlib import colormaps
D = "analysis/harvest-sound-page/"; R = 4410
def rd(n): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", D + n, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4")[:20 * R].astype(float)
A = [("2-harvest-70.56-times-as-fast.mp3", "Slowed layer, 70.56 times as fast"), ("2-decoded.mp3", "The same, decoded as VOX"), ("2-normal-speed-play.mp3", "Normal-speed play, unchanged")]
im, d = sheet(1130); X = [rd(n) for n, _ in A]
for k, (x, (n, t)) in enumerate(zip(X, A)):
    f, s, P = spectrogram(x, R, nperseg=1024, noverlap=1024 - 88, nfft=4096); P = 10 * np.log10(P[(f >= 40) & (f <= 400)] + 1e-14); P = P - np.median(P); v = np.clip((P + 2) / 24, 0, 1); y = 60 + k * 350
    rgb = (colormaps["inferno"](v[::-1])[..., :3] * 255); put(im, rgb, 110, y, 870, 270, True); words(d, 110, y - 14, t, [BLUE, GREEN, ORANGE][k], 36)
    for hz in (100, 200, 300): yy = y + 270 * (400 - hz) / 360; d.text((100, yy), str(hz), font=font(34), fill=DIM, anchor="rm"); d.line([104, yy, 110, yy], fill=DIM, width=3)
d.text((8, 60), "Hz", font=font(34), fill=DIM, anchor="lt")
for s in (0, 5, 10, 15, 20): d.text((110 + s / 20 * 870 - (14 if s == 20 else 0), 1056), str(s), font=font(34), fill=DIM, anchor="mm")
words(d, 110, 1112, "Seconds at the original speed", DIM, 34); im.save(D + "same-tones.png", optimize=True)
so = butter(4, [60, 1500], "band", fs=R, output="sos"); X = [sosfiltfilt(so, x) for x in X]; c = X[2]
for (n, _), x in zip(A[:2], X):
    q = x[R:19 * R]; r = [np.corrcoef(q, c[R + k:19 * R + k])[0, 1] for k in range(-600, 601)]; k = int(np.argmax(np.abs(r))); w = [abs(np.corrcoef(q[::-1], c[R + j:19 * R + j])[0, 1]) for j in range(-600, 601)]
    print(f"{n}: likeness with the normal-speed play {r[k]:+.2f}, moved by {(k - 600) / R * 1000:.1f} ms; played backwards {max(w):.2f} at most")
