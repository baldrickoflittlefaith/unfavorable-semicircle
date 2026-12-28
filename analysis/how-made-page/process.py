"""Draws the whole process on one sheet (process.png), then its two halves in detail (frames.png, sound.png), with the video LOCK as the example. Everything shown is measured or decoded; nothing is invented.
Run from the project's top folder, with LOCK decoded to raw frames and raw sound:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:v:0 -fps_mode passthrough -pix_fmt rgb24 -f rawvideo WORK/LOCK.rgb
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le WORK/LOCK.f32
  python3 -B analysis/how-made-page/process.py WORK"""
import sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
from PIL import Image
W = sys.argv[1] + "/"; OUT = "analysis/how-made-page/"
F = np.memmap(W + "LOCK.rgb", np.uint8, "r").reshape(-1, 50, 50, 3); n = len(F)
M = np.concatenate([np.median(F[i:i + 2000].reshape(-1, 2500, 3), 1) for i in range(0, n, 2000)]).astype(np.uint8)      # the colour of every frame
P = np.floor(np.arange(n) * 19 / 15 + .35).astype(int)                       # the pixel each frame shows: 38 pixels to 30 frames
assert n == 49342 and len(set(P)) == n and P.max() < 62500
pic = np.full((62500, 3), 12, np.uint8); pic[P] = M; pic = pic.reshape(250, 250, 3)      # a pixel that no frame shows stays the colour of the page
print("frames", n, "pixels without a frame", 62500 - n, f"{(62500 - n) / 62500:.1%}")
f0 = 18647; fr = np.arange(f0, f0 + 8); p0 = P[f0]; row, col = divmod(p0, 250)
print("frames", f0, "to", f0 + 7, f"at {f0 / 30:.2f} s; pixels", P[fr] - p0, "after", p0, "= row", row + 1, "columns", col + 1, "to", col + 10)
L = np.fromfile(W + "LOCK.f32", "<f4").reshape(-1, 2); peaks = L[64:64 + 264 * 256 * 128, 0].reshape(-1, 128).max(1)
icon = np.roll(peaks.reshape(264, 256), 55, axis=1)[:, ::-1]                 # as in analysis/lock-page/sound_picture.py
cube = Image.open("analysis/lock-icons/lock-and-doom3.png").convert("RGB").crop((21, 47, 383, 410))      # decoded from the sound there
def T(x, y, s, c=INK, z=26, **k): a.text(x, y, s, va="center", fontsize=z, color=c, **k)
def head(y, s, x=20): T(x, y, s, ORANGE, 31, weight="bold")
def img(im, x, y, w, h=None, **k): a.imshow(im, extent=(x, x + w, y + (h or w), y), aspect="auto", interpolation=k.pop("interpolation", "nearest"), **k)
def arrow(x0, y0, x1, y1): a.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=DIM, lw=3, mutation_scale=24, shrinkA=0, shrinkB=0))
def save(name, h): a.set_xlim(0, 1000); a.set_ylim(h, 0); f.savefig(OUT + name, dpi=100, pil_kwargs={"optimize": True}); plt.close(f); print("wrote", OUT + name)
light = np.clip(pic.astype(int) * 2, 0, 255).astype(np.uint8)

# 1. the whole process
H = 1010; f, a = canvas(H / 100); u = 184; X = lambda i: 20 + i * 194; y = 58
head(30, "1  Sources")
img(light, X(0), y, u, interpolation="antialiased")
img(np.asarray(Image.open("analysis/cullet-shape/faces.png").convert("RGB").crop((30, 70, 760, 800))), X(1), y, u, interpolation="antialiased")
for i, s in enumerate(("Violet orange", "often gives", "rise to the the", "blue moon", "of yesteryear")): a.text(X(2) + 10, y + 26 + 33 * i, s, va="center", fontsize=18.5)
img(np.asarray(cube), X(3), y, u, interpolation="antialiased")
from scipy.signal import butter, sosfiltfilt                                 # LOCK's own right channel at the voice; only 500 to 1,700 Hz, to leave out the throbbing under it
v = sosfiltfilt(butter(6, (500, 1700), "band", fs=48000, output="sos"), L[20 * 48000:42 * 48000, 1])[int(6.5 * 48000):int(15.5 * 48000)]
v = v[:len(v) // 2400 * 2400].reshape(-1, 2400); q = 80 / np.abs(v).max(); a.vlines(np.linspace(X(4) + 8, X(4) + u - 8, len(v)), y + 92 - v.max(1) * q, y + 92 - v.min(1) * q, color=BLUE, lw=1.6)
for i, (s, t, on) in enumerate((("Picture", "LOCK", 1), ("3D object", "CULLET", 0), ("Text", "FEND", 0), ("File", "LOCK", 1), ("Recording", "LOCK", 1))):
    a.add_patch(plt.Rectangle((X(i), y), u, u, fill=False, ec=ORANGE if on else FAINT, lw=5 if on else 2)); T(X(i) + u / 2, y + u + 22, s, ha="center"); T(X(i) + u / 2, y + u + 54, t, ORANGE if on else DIM, 24, ha="center")
for i, x in ((0, 180), (1, 280)): arrow(X(i) + u / 2, 320, x, 368)
for i, x in ((2, 640), (3, 740), (4, 840)): arrow(X(i) + u / 2, 320, x, 368)
head(396, "2  Frames"); head(396, "3  Sound", 510)
for j in range(3): img(F[f0 + j], 20 + j * 156, 424, 148)
w = L[60 * 48000:60 * 48000 + 1792, 0]; a.plot(np.linspace(510, 980, len(w)), 545 - w * 115, color=BLUE, lw=2.4)
T(20, 598, "One frame for each pixel of"); T(20, 632, "the picture, or point of the"); T(20, 666, "shape. 30 frames a second")
T(510, 598, "One height of the wave for"); T(510, 632, "each number in the file, or"); T(510, 666, "a recording cut and slowed")
arrow(240, 690, 240, 728); arrow(740, 690, 740, 728)
head(754, "4  One video, posted by a script"); T(20, 794, "LOCK: 27 minutes 24 seconds, July 18, 2015")
arrow(120, 814, 120, 846)
head(872, "5  YouTube compresses it")
q = f0; c = F[q].astype(int); d = np.abs(c - M[q].astype(int)).sum(2); r, s0 = np.unravel_index(d.argmax(), d.shape); print("dot of frame", q, "at row", r, "column", s0)
r1, c1 = r // 8 * 8, s0 // 8 * 8; z = np.clip((c[r1 - 1:r1 + 9, c1 - 1:c1 + 9] - M[q]) * 6 + M[q], 0, 255).astype(np.uint8); img(z, 20, 898, 100)
print("differences from the plain color in the dot's block, sum of red, green, blue:", d[r1:r1 + 8, c1:c1 + 8].tolist())
print("outside that block, largest", np.where((np.arange(50)[:, None] // 8 == r // 8) & (np.arange(50)[None] // 8 == s0 // 8), 0, d).max())
T(145, 916, "Left: the dot of the first frame, with the contrast"); T(145, 950, "raised 6 times. Compression has left marks"); T(145, 984, "around it, in a block of 8 × 8 pixels")
save("process.png", H)

# 2. picture to frames
H = 700; f, a = canvas(H / 100)
y = 30; head(y, "LOCK's picture is read out"); u = 96; X2 = lambda i: 20 + i * u
img(light, 20, y + 32, 250, interpolation="antialiased"); a.add_patch(plt.Rectangle((20 + col - 5, y + 32 + row - 6), 20, 13, fill=False, ec=ORANGE, lw=4))
for i, s in enumerate(("250 × 250 pixels, put together from", "the video and shown twice as bright.", "Read from left to right and from top to", "bottom, at 38 pixels a second.")): T(295, y + 54 + 38 * i, s)
T(295, y + 226, "Orange: ten pixels of row 95, enlarged", ORANGE); T(295, y + 262, "below", ORANGE)
y = 340; head(y, "One pixel becomes one frame"); y += 34
for i in range(10):
    k = np.flatnonzero(P[fr] - p0 == i)
    if len(k):
        box(a, X2(i) + 3, y, u - 6, 64, M[fr[k[0]]] / 255); a.plot([X2(i) + u / 2, 20 + k[0] * 120.5 + 59], [y + 68, y + 112], color=DIM, lw=3)
    else: a.add_patch(plt.Rectangle((X2(i) + 3, y), u - 6, 64, fill=False, ec=DIM, lw=2, ls=(0, (4, 3)))); T(X2(i) + u / 2, y + 31, "lost", DIM, 25, ha="center")
y = 454
for j, q in enumerate(fr): img(F[q], 20 + j * 120.5, y + 36, 118)
T(20, y + 186, "Eight frames from 10:21.6, each with one dot. At 30 a")
T(20, y + 222, "second, 13,158 of the 62,500 pixels (21%) are lost")

save("frames.png", H)

# 3. files to sound
H = 880; f, a = canvas(H / 100)
y = 30; head(y, "Files and a voice become LOCK's sound")
D = n / 30; tx = lambda t: 20 + 960 * t / D; h = 42; yl, yr = y + 66, y + 212
def bar(t0, t1, yy, c, s, soft=None):
    if soft: g = np.linspace(0, 1, 60)[None, :, None]; a.imshow(g * np.array(matplotlib.colors.to_rgb(c)) + (1 - g) * np.array(matplotlib.colors.to_rgb(BG)), extent=(tx(soft), tx(t0), yy + h, yy), aspect="auto")
    box(a, tx(t0), yy, tx(t1) - tx(t0), h, c, lw=0); T((tx(t0) + tx(t1)) / 2, yy + h / 2 - 1, s, BG, 24, ha="center")
T(20, y + 44, "Left channel, 27 minutes"); bar(1.22, 359.13, yl, BLUE, "   an icon"); bar(96, D, yl + h + 5, "#d9a441", "program file of the game Doom 3, backward", soft=60)
T(20, yr - 22, "Right channel"); bar(34, D, yr, "#7fae7a", "an unidentified file, very probably")
for y0, y1 in ((yl - 5, yl + 2 * h + 10), (yr - 5, yr + h + 5)): box(a, tx(27), y0, tx(35) - tx(27), y1 - y0, INK, lw=0)
T(20, yr + 68, "White: the voice says L, O, C, K, from 0:27 to 0:35")
y = 370; T(20, y, "Each number in a file becomes one height of the wave:")
k = 14; first = 60 * 48000 // 128; w = L[64 + first * 128:64 + (first + k) * 128, 0]; pk = peaks[first:first + k]; g = 960 / k; base = y + 142; s = 110
a.plot(20 + np.arange(len(w)) / 128 * g, base - w * s, color=BLUE, lw=2.6)
a.plot([20 + (i + w[i * 128:(i + 1) * 128].argmax() / 128) * g for i in range(k)], base - pk * s, "o", color=ORANGE, ms=9)
for i in range(k): box(a, 20 + i * g + 2, y + 182, g - 4, 36, str(float(np.clip(1 - pk[i], 0, 1))))
y = 610; img(icon, 20, y, 250, cmap="gray_r", vmin=0, vmax=1, interpolation="antialiased")
T(295, y + 20, "Above: 14 peaks, one minute in,"); T(295, y + 56, "and the same as gray pixels."); T(295, y + 110, "Left: the peaks of the first three"); T(295, y + 146, "minutes in rows of 256. They draw"); T(295, y + 182, "the icon of the game Hearthstone")

save("sound.png", H)
