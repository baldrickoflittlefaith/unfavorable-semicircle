"""The drawings of FOND's page.   PYTHON -B analysis/fond-page/walk/figures.py RUNFOLDER VIDEOFOLDER   (from the project folder; RUNFOLDER holds FOND.ppm, written by fond_read.py)
fond.png: the whole picture. halves.png: columns enlarged, and the two pictures. even.png: both with the brightness evened out. held.png: XOR with and without repeated frames.
left.png: the repeat of the left channel. alphabet.png: the first page of the right channel. repeat.mp3, alphabet.mp3: clips."""
import glob, subprocess, sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages"]; import kit; from kit import *; from PIL import Image; kit.O = "analysis/fond-page/walk/"
RUN, V = sys.argv[1], sys.argv[2]; P = np.asarray(Image.open(RUN + "/FOND.ppm")).astype(float); film = glob.glob(V + "/FOND 0-*")[0]
Image.fromarray(P.astype(np.uint8)).resize((1000, 1140), 0).save(kit.O + "fond.png", optimize=True)
# which columns hold which picture: analysis/woven-halves/pull.txt, whose picture starts one place late (column j there is column j - 1 here)
s = [l.strip() for l in open("analysis/woven-halves/pull.txt") if len(l.strip()) == 200 and set(l.strip()) == {"A", "b"}][0]; A = np.array([c == "A" for c in s[1:] + ("b" if s[-1] == "A" else "A")]); print("bands", A.sum(), "lines", (~A).sum())
im, d = sheet(1290); words(d, 20, 46, "24 columns and 8 rows of the picture, enlarged"); x0, y0 = 54, 119; put(im, P[y0:y0 + 8, x0:x0 + 24], 20, 66, 960, 320)
for k in range(24): d.rectangle([20 + 40 * k + 3, 394, 20 + 40 * k + 36, 412], fill=ORANGE if A[x0 + k] else BLUE)
print("enlarged columns", x0 + 1, "to", x0 + 24, "rows", y0 + 1, "to", y0 + 8, "".join("BL"[not a] for a in A[x0:x0 + 24]))
words(d, 20, 470, "Orange columns: bands", ORANGE); words(d, 510, 470, "Blue columns: lines", BLUE); put(im, P[:, A], 20, 490, 470, 780); put(im, P[:, ~A], 510, 490, 470, 780); save(im, "halves.png")
E = P / np.maximum(P.max(2, keepdims=True), 1) * 255; im, d = sheet(850); words(d, 20, 46, "Bands, brightness evened"); words(d, 510, 46, "Lines, brightness evened"); put(im, E[:, A], 20, 64, 470, 766); put(im, E[:, ~A], 510, 64, 470, 766); save(im, "even.png")
R = [np.fromfile("viewer/composites/series/fond-%d.rgb" % i, np.uint8).reshape(-1, 3) for i in range(8)]; x = np.bitwise_xor.reduce(np.stack(R)); mid = (np.arange(5700) * 7.5 + 4).astype(int); y = x[mid]
im, d = sheet(560); words(d, 20, 46, "XOR of all saved frames"); words(d, 510, 46, "One frame for each color"); put(im, x[:60 * 60].reshape(60, 60, 3), 20, 64, 470, 470); put(im, y[:60 * 60 - 0][:3600].reshape(60, 60, 3), 510, 64, 470, 470); save(im, "held.png")
def sound(side, t, n, rate=44100): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", film, "-ss", str(t), "-t", str(n), "-af", "pan=mono|c0=c%d" % side, "-ar", str(rate), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
def curve(d, v, x, y, w, h, lo, hi, c, wd=3): d.line([(x + w * i / (len(v) - 1), y + h * (hi - a) / (hi - lo)) for i, a in enumerate(v)], fill=c, width=wd)
T = 258.1957930; im, d = sheet(1010); words(d, 20, 46, "The left channel, one bar for each turn")
for k in range(7):
    a, b = T * k, min(T * (k + 1), 1665.08); q = 20 + 940 * np.array([a, b]) / 1665.08; d.rectangle([q[0], 66, q[1] - 6, 136], fill="#28527f"); d.text(((q[0] + q[1]) / 2, 101), str(k + 1), font=font(36), fill=INK, anchor="mm")
for k in (0, 3, 6): q = 20 + 940 * (100 + T * k) / 1665.08; d.line([q, 60, q, 142], fill=ORANGE, width=6)
words(d, 20, 190, "0:00"); d.text((980, 190), "27:45", font=font(36), fill=INK, anchor="rs"); d.text((500, 190), "4:18.2 for a full turn", font=font(36), fill=DIM, anchor="ms"); words(d, 20, 270, "0.12 seconds at the three orange places")
for j, k in enumerate((0, 3, 6)): t = 100 + T * k; v = sound(0, t - 2, 2.2); i = round(2 * 44100); yy = 300 + 235 * j; curve(d, v[i:i + 5292], 20, yy + 50, 960, 160, -1, .8, (BLUE, GREEN, ORANGE)[j]); words(d, 20, yy + 38, "Turn %d, at %d:%04.1f" % (k + 1, t // 60, t % 60), DIM, 34)
save(im, "left.png")
v = 128 + 128 * sound(1, 0, 88); F = np.fft.rfft(v); F[np.fft.rfftfreq(len(v), 1 / 44100) > 50] = 0; v = np.fft.irfft(F, len(v)); im, d = sheet(560); words(d, 20, 46, "FOND's right channel, the first 12 seconds"); curve(d, v[:12 * 44100:147], 110, 70, 870, 380, 20, 118, BLUE, 3)
names = "bcdefghijklmnopqrstuvwxyz1234567890"; at = [2.35 + 2.36 * i for i in range(35)]; h = np.array([v[round(t * 44100) - 300:round(t * 44100) + 300].max() for t in at]); print("peaks", h.round(1).tolist())
for i in range(5): d.text((110 + 870 * at[i] / 12, 70 + 380 * (118 - h[i]) / 98 - 8), names[i], font=font(44), fill=ORANGE, anchor="ms")
for i in range(0, 13, 2): d.text((110 + 870 * i / 12, 495), str(i), font=font(34), fill=DIM, anchor="ms")
words(d, 110, 545, "Seconds", DIM, 34); d.text((100, 70 + 380 * (118 - np.median(v)) / 98), "blank", font=font(34), fill=DIM, anchor="rm"); save(im, "alphabet.png")
c = lambda t: ["-ss", str(t), "-t", "7", "-i", film]
subprocess.run(["ffmpeg", "-v", "error", "-y", *c(100), *c(100 + T), "-filter_complex", "[0:a]pan=mono|c0=c0,volume=-12dB,apad=pad_dur=1[a];[1:a]pan=mono|c0=c0,volume=-12dB[b];[a][b]concat=n=2:v=0:a=1", "-b:a", "96k", kit.O + "repeat.mp3"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "15", "-i", film, "-af", "pan=mono|c0=c1", "-b:a", "96k", kit.O + "alphabet.mp3"], check=True)
