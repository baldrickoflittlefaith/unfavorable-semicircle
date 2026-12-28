"""LANYARD: second check of the five-beat period, with separate code. Test 18 of CHECKS.txt. From the project folder: nice PYTHON -B analysis/lanyard-page/second.py MP4 > analysis/lanyard-page/second.txt"""
import subprocess, sys, numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-map", "0:a", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
h = []; z = []
for k in range(134):
    c = .1406 + k * .6666; s = x[max(0, int((c - .1) * 44100)):int((c + .1) * 44100)]
    if len(s) < 1000: h.append(0); z.append((0, 0, 0)); continue
    h.append(float(np.quantile(np.abs(s), .99))); still = (np.abs(s[1:-1] - s[:-2]) < .01) & (np.abs(s[2:] - s[1:-1]) < .01); v = np.abs(s[1:-1][still]); z.append((int((v < .03).sum()), int((np.abs(v - .475) < .03).sum()), int((np.abs(v - .95) < .03).sum())))
h = np.array(h); k = np.arange(1, 49); strong = np.isin(k % 5, (1, 3)); a = h[1:49]; best = min((int((strong != (a > t)).sum()), round(float(t), 2)) for t in np.arange(.2, 1.1, .01))
print("a) level by beat, five to a line, beats 1 to 60:"); [print("   ", h[i:i + 5].round(2)) for i in range(1, 60, 5)]
print("   beats on the wrong side of the best threshold:", best[0], "of 48, threshold", best[1]); print("   beats after 60: largest", h[60:].max().round(2), "middle", np.median(h[60:]).round(2))
f = [z[i] for i in k[strong] if z[i][2] >= 50]; print("b) beats with full height:", len(f), "| samples at rest at 0, half, full:", np.sum(f, 0).tolist())
