"""read_right.py VIDEO : reads one round of the text in CLEAN's right channel, from the wave to the letters.
   python3 -B analysis/clean-page/walk/read_right.py "PATH OF A CLEAN VIDEO"     (needs numpy and ffmpeg)"""
import subprocess, sys, numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-t", "20", "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, "<f4").astype(float)                          # 1. right channel, first 20 seconds, 44,100 samples a second
F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > 150] = 0  #    nothing above 150 Hz
x = np.fft.irfft(F, len(x))
v = 128 + 128 * x[129::147]                                          # 2. one height for each character, as a number
r = v[242:242 + 90 * 21].reshape(90, 21)                             # 3. 90 rounds of 21 characters, all before the first break
raw21 = np.median(r, 0)
k = np.arange(21); T = np.stack([np.cos(2 * np.pi * 10 * k / 21), np.sin(2 * np.pi * 10 * k / 21)], 1)
runs = [[0, 1, 2], [14, 15, 16]]                                        # 4. the two runs of three marks: the added tone must make each level
M = np.concatenate([T[i] - T[i].mean(0) for i in runs]); y = np.concatenate([raw21[i] - raw21[i].mean() for i in runs])
fixed = raw21 - T @ np.linalg.lstsq(M, y, rcond=None)[0]
print("place  height  number  tone restored  rounded  character")     # 5. round, and look up in ASCII
for i in k: print("%5d  %6.3f  %6.1f  %13.1f  %7d  %s" % (i + 1, (raw21[i] - 128) / 128, raw21[i], fixed[i], round(fixed[i]), chr(round(fixed[i]))))
