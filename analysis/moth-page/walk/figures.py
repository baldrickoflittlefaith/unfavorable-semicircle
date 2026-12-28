"""Figures and sounds of the MOTH page. Inputs: the mean colours in viewer/composites/series/moth-*.rgb and the video and sound of MOTH 0.
Run from the project folder: OMP_NUM_THREADS=1 nice python -B analysis/moth-page/walk/figures.py VIDEO_OF_MOTH_0 WORKFOLDER   (needs numpy, scipy, matplotlib, PIL, ffmpeg)"""
import subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "analysis/shorter-pages"); import kit
from kit import *
kit.O = "analysis/moth-page/walk/"; V, W = sys.argv[1:3]
def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a)
src = open("analysis/moth-page/walk/every_frame.py").read(); exec(src[src.index("BASIC"):src.index("def runs")])
K = [k for k in range(56) if k != 46]; SER = lambda k: k * 1000000 - (1668 if k > 47 else 0)
S, N = np.zeros((9801, 3)), np.zeros(9801)
for k in K:
    x = video(k); p, _ = place(SER(k) + np.arange(len(x))); ok = x.max(1) > 8; N += np.bincount(p[ok], minlength=9801)
    for c in range(3): S[:, c] += np.bincount(p[ok], x[ok, c], 9801)
C = (S / N[:, None]).reshape(99, 99, 3); r, c = np.mgrid[0:99, 0:99].astype(float); M = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1)
E = C - (M @ np.linalg.lstsq(M, C.reshape(-1, 3), rcond=None)[0]).reshape(99, 99, 3)

# 1 the chart, and what the plain rule leaves
im, d = sheet(640)
put(im, C, 10, 70, 480, 480); put(im, 127.5 + E * 85, 510, 70, 480, 480)
words(d, 10, 48, "The chart"); words(d, 510, 48, "Less the plain rule"); words(d, 10, 604, "99 columns, 99 rows", DIM); words(d, 510, 604, "contrast raised 85 times", DIM); save(im, "chart-and-rest.png")

# 2 one frame and its square
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1", "-i", V, "-vf", "select=eq(n\\,10000)", "-frames:v", "1", W + "/frame.png"], check=True)
im, d = sheet(640); f = np.asarray(Image.open(W + "/frame.png")); put(im, f, 10, 110, 300, 300)
words(d, 10, 48, "Frame 10,000"); words(d, 10, 90, "50 × 50 pixels", DIM); words(d, 10, 462, "red 26", "#ff8a80"); words(d, 10, 508, "green 93", GREEN); words(d, 10, 554, "blue 157", BLUE)
put(im, C, 430, 70, 495, 495); words(d, 430, 48, "Row 57, column 87"); x0, y0 = 430 + 86 * 5, 70 + 56 * 5; d.rectangle([x0 - 7, y0 - 7, x0 + 12, y0 + 12], outline=INK, width=5); arrow(d, 325, 260, x0 - 22, y0 + 2, INK)
words(d, 430, 616, "The chart, 99 × 99", DIM); save(im, "frame-to-square.png")

# 3 one round
w, h = 900, 396; im, d = sheet(560); a = np.full((h, w, 3), 24.); t = np.arange(0, END[-1], 400); p = place(t)[0]; col = C.reshape(-1, 3)[p]; X = (t * w // END[-1]).astype(int); Y = p // 99 * 4
for i in range(-3, 6): a[(Y + i).clip(0, h - 1), X] = col * .75 + 64
put(im, a, 90, 70, w, h); words(d, 8, 100, "1", DIM); words(d, 8, 462, "99", DIM); words(d, 90, 48, "Row of the chart, during one round")
for q in (0, 50, 100): words(d, 90 + int(q / 139.392 * w), 512, f"{q}", DIM)
words(d, 990, 512, "139 hours", DIM, a="rs"); save(im, "one-round.png")

# 4 the whole series as a flat picture, 16,038 frames to a row
wide = 16038; G = np.full((55890000, 3), 0, np.uint8)
for k in K: x = video(k); G[SER(k):SER(k) + len(x)] = x
rows = len(G) // wide // 5 * 5; g = G[:rows * wide].reshape(rows, wide, 3)[:, :16032].reshape(rows, 1002 * 1, 16, 3)[:, :, ::4].mean(2); g = g.reshape(rows // 5, 5, 1002, 3).mean(1)
H1 = g.shape[0]; im, d = sheet(H1 + 90); put(im, g, 10, 70, 760, H1, True); words(d, 10, 48, "MOTH 0 begins at the top left"); y46 = 70 + int(46.5e6 / wide / 5); arrow(d, 860, y46 - 60, 776, y46, INK); words(d, 785, y46 - 116, "MOTH 46"); words(d, 785, y46 - 76, "missing"); words(d, 785, 70 + H1 - 4, "MOTH 55"); save(im, "whole-series.png")
print("rows", rows)

# 5 the two stretches of sound
import matplotlib; from scipy.io import wavfile; from scipy.signal import spectrogram
cm = matplotlib.colormaps["magma"]; im, d = sheet(1130)
for n, (at, long, top, lab) in enumerate(((0, 14.7, 1000, "Opening, 0:00 to 0:14"), (6900.5, 678, 12000, "1:55:00 to 2:06:18"))):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(at), "-i", V, "-t", str(long), "-map", "0:a:0", "-af", "pan=mono|c0=c0", W + "/s.wav"], check=True); sr, x = wavfile.read(W + "/s.wav"); x = x / 32768 if x.dtype.kind == "i" else x
    ns = (8192, 4096)[n]; F, t, P = spectrogram(x, sr, nperseg=ns, noverlap=ns * (7, 0)[n] // 8); P = 10 * np.log10(P[F <= top] + 1e-12)[::-1]
    if n: k = P.shape[1] // 880; P = np.median(P[:, :k * 880].reshape(len(P), 880, k), 2)
    lo, hi = np.percentile(P, (15, 99.5)); y = 70 + n * 550; put(im, 255 * cm(((P - lo) / (hi - lo)).clip(0, 1))[..., :3], 110, y, 880, 400, True); words(d, 110, y - 20, lab)
    for v in ((0, 500, 1000), (0, 6000, 12000))[n]: words(d, 100, int(y + 400 - 400 * v / top) + 12, f"{v / 1000:g}", DIM, a="rs")
    words(d, 990, y + 446, "14.7 s" if not n else "11 min 18 s", DIM, a="rs"); words(d, 110, y + 446, "kHz upward, left channel", DIM)
im = im.quantize(200); save(im, "sound.png")
for out, at, long, f in (("opening.mp3", 0, 14.7, "volume=0.3"), ("second-12-times.mp3", 6900.5, 678.1, "asetrate=529200,aresample=44100,volume=0.3")): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(at), "-t", str(long), "-i", V, "-map", "0:a:0", "-af", f, "-map_metadata", "-1", "-b:a", "128k", "analysis/moth-page/walk/" + out], check=True)
