"""figures.py CREM.webm OUTDIR : draws frames.png, plan.png and orders.png for CREM's page. Run from the project folder; orders.png needs Whisper large-v3, as order_test.py does."""
import sys, subprocess, runpy, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
V, O = sys.argv[1], sys.argv[2]
run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-i", V, *a, "-"], capture_output=True, check=True).stdout
F = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, 32, 32, 3)
im, d = sheet(1060)
for k, s in enumerate((0, 30, 60, 90)):
    x, y = 20 + 490 * (k % 2), 10 + 525 * (k // 2); put(im, F[s * 30], x, y, 470, 470); words(d, x, y + 508, f"{s // 60}:{s % 60:02d}")
im.save(O + "/frames.png", optimize=True)
# the sound: loudness of each tenth of a second, with the places of the lines (whisper-times.txt; line 1 from the first sound)
x = np.frombuffer(run("-ac", "1", "-ar", "44100", "-f", "f32le"), np.float32); n = 4410; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); e = e / e.max()
X = lambda t: 20 + t * 960 / 94
im, d = sheet(470); S = [1.2, 4.26, 7.17, 10.47, 14.24, 19.08, 23.6, 26.75, 29.69, 32.1, 34.62, 41.1]
for i, v in enumerate(e): d.rectangle([X(i / 10), 170 - 110 * v, X(i / 10 + .1), 170 + 110 * v], fill=INK)
words(d, 700, 150, "silence", DIM); words(d, 20, 42, "Sound")
for a, b, c, t in ((1.2, 19.5, DIM, "1 to 6"), (19.5, 40.9, ORANGE, "7 to 12")): d.rectangle([X(a) + 2, 300, X(b) - 2, 318], fill=c); words(d, X(a), 362, t, c)
words(d, 450, 330, "lines of the poem", DIM)
for t in (0, 20, 41, 60, 93): d.line([X(t), 400, X(t), 416], fill=DIM, width=3); words(d, min(X(t), 905), 452, f"{t // 60}:{t % 60:02d}", DIM)
im.save(O + "/plan.png", optimize=True)
# the short test
im, d = sheet(620); R = []
for a in (("19.5", "21.2"), ("0", "19.5")): sys.argv = ["order_test.py", V, *a]; g = runpy.run_path("analysis/crem-page/walk/order_test.py"); R.append((g["right"], g["wrong"]))
lo, hi = min(min(w) for _, w in R) - 2, max(max(r, max(w)) for r, w in R) + 4; P = lambda v: 30 + (v - lo) / (hi - lo) * 940
for k, ((r, w), t) in enumerate(zip(R, ("Lines 7 to 12 on 0:19 to 0:41", "Control: the same on 0:00 to 0:19"))):
    y = 60 + 250 * k; words(d, 30, y, t); d.line([30, y + 105, 970, y + 105], fill="#333333", width=3)
    for v in w: d.line([P(v), y + 65, P(v), y + 145], fill=DIM, width=3)
    d.line([P(r), y + 40, P(r), y + 170], fill=ORANGE, width=9)
words(d, 30, 600, "right order", ORANGE); words(d, 300, 600, "100 wrong orders", DIM); words(d, 700, 600, "better fit"); arrow(d, 890, 587, 960, 587, INK)
im.save(O + "/orders.png", optimize=True)
