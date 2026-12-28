"""tones-29-seconds.png: seconds 146 to 175 of the averaged first tone recording, the picture of tones-29-seconds.mp3. From the project folder, a few seconds:
   python analysis/harvest-sound-page/tones_drawing.py      Tones: analysis/harvest-map/main.json (found by maintones.py)"""
import sys, json, subprocess, numpy as np; sys.path[:0] = ["analysis/shorter-pages"]
from kit import *; from scipy.signal import spectrogram
r = 4410; w = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "analysis/harvest-map/harvest-tone-recording-first-averaged.mp3", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
q, s, P = spectrogram(w, r, nperseg=1024, noverlap=1024 - 128, nfft=8192); k = (q >= 30) & (q <= 380); P = 10 * np.log10(P[k] + 1e-14); P -= np.median(P); P = P[:, (s >= 146) & (s <= 175)]
im, d = sheet(860); L, T, W, H = 100, 30, 880, 660; put(im, P[::-1] / 24 * 255, L, T, W, H, True)
x = lambda t: L + (t - 146) / 29 * W; y = lambda f: T + H - (f - 30) / 350 * H
for f in (100, 200, 300): d.text((L - 12, y(f)), str(f), font=font(36), fill=DIM, anchor="rm")
d.text((L - 12, T + 20), "Hz", font=font(36), fill=DIM, anchor="rm")
for t in json.load(open("analysis/harvest-map/main.json"))["early"]:
    a, b, f = max(t["a"], 146), t["b"], t["f"]
    if b - a > .4 and b > 146.5: d.line([x(a), y(f) - 26, x(b), y(f) - 26], fill=ORANGE, width=6); d.text((x(a) if f != 88 else x(b), y(f) - 32), "%.0f" % f, font=font(38), fill=ORANGE, anchor="ls", stroke_width=4, stroke_fill="#000000")
for t in (150, 155, 160, 165, 170): d.text((x(t), T + H + 34), str(t), font=font(36), fill=DIM, anchor="mm")
d.text((L, T + H + 100), "Seconds into the first tone recording", font=font(36), fill=DIM, anchor="ls")
im.save("analysis/harvest-sound-page/tones-29-seconds.png", optimize=True)
