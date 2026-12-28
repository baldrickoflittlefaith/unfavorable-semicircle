"""The pictures and the clip of the page LANYARD. From the project folder (numpy, scipy, matplotlib, Pillow, ffmpeg):
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/draw.py MP4"""
import sys; sys.path[:0] = ["analysis/lanyard-page", "analysis/shorter-pages"]
from course import *
from kit import *
from matplotlib import colormaps
G = "analysis/lanyard-page/"; b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3); P = b[K]; x = sound(FILE)
def out(im, n, colours=0): (im.convert("P", palette=Image.ADAPTIVE, colors=colours) if colours else im).save(G + n, optimize=True); print(n, im.size)
# six frames in a row, both copies
im, d = sheet(500)
for r, (q, s) in enumerate(((b, "Copy of 2023"), (a, "Copy of 2019"))):
    y = 100 + r * 235; words(d, 0, y - 12, s, n=34)
    for i, k in enumerate(range(66, 72)): put(im, q[k], i * 168, y, 160, 160)
for i, k in enumerate(range(66, 72)): words(d, i * 168 + 80, 40, "same" if k % 3 == 1 else "new", DIM if k % 3 == 1 else ORANGE, 34, "ms")
out(im, "frames.png")
# a passage and its return
im, d = sheet(520)
for r, s in enumerate((159, 236)):
    y = 60 + r * 260; t = (s + 9) / 10; words(d, 0, y - 14, f"Pictures {s} to {s + 4}, from {t:.1f} s", n=34)
    for i in range(5): put(im, P[s + i], i * 202, y, 192, 192)
out(im, "return.png")
# all pictures against all
E = excess(P); im, d = sheet(990); put(im, 255 * (.5 - E / 14), 100, 60, 873, 873); words(d, 100, 44, "Every picture against every other. Bright = alike", n=34)
for t in range(5, 30, 5): z = (t * 10 - 9) * 3; d.text((90, 60 + z), f"{t} s", font=font(34), fill=DIM, anchor="rm"); d.text((100 + z, 945), f"{t} s", font=font(34), fill=DIM, anchor="ma")
for i in (98, 180): X, Y = 100 + (i + 77) * 3, 60 + i * 3; ring(d, X, Y, 16, ORANGE, 5)
out(im, "matrix.png", 128)
# the two rhythms
U, S, V = np.linalg.svd((P - P.mean(0)).reshape(291, -1), full_matrices=False); im, d = sheet(640)
for r, (c, s, col) in enumerate(((0, "Strongest pattern: about 1.9 s", ORANGE), (3, "Fourth pattern: about 0.38 s", BLUE))):
    y = 60 + r * 285; words(d, 0, y - 16, s, n=34); u = U[:, c] / np.abs(U[:, c]).max(); xy = [((i + 9) * 3.3, y + 105 - 95 * u[i]) for i in range(291)]; d.line(xy, fill=col, width=3)
for t in range(0, 31, 5): d.text((min(max(t * 33, 12), 965), 585), f"{t} s" if t else "0", font=font(34), fill=DIM, anchor="ma"); d.line([t * 33, 560, t * 33, 576], fill=DIM, width=3)
out(im, "course.png")
# the average picture
im, d = sheet(560, 1000); put(im, b[14:].mean(0), 0, 60, 490, 490); put(im, P[159], 510, 60, 490, 490); words(d, 0, 44, "Average of all, by this project", n=32); words(d, 510, 44, "One picture, at 16.8 s", n=32); out(im, "average.png")
# the whole sound
L, w, H, top, N = 90, 900, 300, 4500, 2048; im, d = sheet(70 + 3 * (H + 90)); words(d, 0, 40, "Whole sound, 0 to 4,500 Hz. White marks: the pulse", n=34); win = np.hanning(N); ph = .137
for r in range(3):
    y = 80 + r * (H + 90); c = [int((r * 30 + i / w * 30) * R) for i in range(w)]; Z = np.array([np.abs(np.fft.rfft(x[s:s + N] * win))[:int(top / R * N) + 1] if s + N < len(x) else np.zeros(int(top / R * N) + 1) for s in c]).T
    Z = dB(Z ** 2); Z = ((Z + 25) / 60).clip(0, 1)[::-1]; im.paste(Image.fromarray((colormaps["inferno"](Z)[..., :3] * 255).astype(np.uint8)).resize((w, H), Image.BILINEAR), (L, y))
    for t in np.arange(ph, 88.9, .6666):
        if r * 30 <= t < r * 30 + 30: X = L + (t - r * 30) * 30; d.line([X, y - 14, X, y - 3], fill=INK, width=3)
    for i in range(0, 30, 10): t = r * 30 + i; d.text((L + i * 30, y + H + 8), f"{t // 60}:{t % 60:02d}", font=font(34), fill=DIM, anchor="ma")
    for f in (0, 2000, 4000): d.text((L - 8, y + H - f / top * H), f"{f // 1000}k" if f else "0", font=font(32), fill=DIM, anchor="rm")
out(im, "map.png", 128)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "57", "-t", "12", "-i", FILE, "-map", "0:a", "-af", "volume=.6,afade=t=in:d=0.05,afade=t=out:st=11.9:d=0.1", "-b:a", "96k", "-map_metadata", "-1", G + "pauses.mp3"], check=True)
