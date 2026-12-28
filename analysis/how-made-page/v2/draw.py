"""Draws process.png (the kinds of source and the common steps, with the certainty of each) and chain.png (one video, LOCK, from its sources to the upload).
Everything shown is measured, decoded or taken from a genuine file. The bytes in chain.png are those printed in ../file_to_sound.txt; the icon is cut out of ../file-to-sound.png.
Run from the project's top folder, with LOCK decoded to raw frames and raw sound:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:v:0 -fps_mode passthrough -pix_fmt rgb24 -f rawvideo WORK/LOCK.rgb
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le WORK/LOCK.f32
  nice python3 -B analysis/how-made-page/v2/draw.py WORK > analysis/how-made-page/v2/draw.txt"""
import re, sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import *
from scipy.signal import butter, sosfiltfilt
W, H0, O2 = sys.argv[1] + "/", "analysis/how-made-page/", "analysis/how-made-page/v2/"
F = np.memmap(W + "LOCK.rgb", np.uint8, "r").reshape(-1, 50, 50, 3); n = len(F); L = np.memmap(W + "LOCK.f32", "<f4", "r").reshape(-1, 2)
M = np.concatenate([np.median(F[i:i + 2000].reshape(-1, 2500, 3), 1) for i in range(0, n, 2000)]).astype(np.uint8)      # the colour of every frame
P = np.floor(np.arange(n) * 19 / 15 + .35).astype(int); assert n == 49342 and len(set(P)) == n and P.max() < 62500          # the pixel that each frame shows
pic = np.full((62500, 3), 12, np.uint8); pic[P] = M; light = np.clip(pic.reshape(250, 250, 3).astype(int) * 2, 0, 255)
print("LOCK:", n, "frames;", 62500 - n, f"of 62500 pixels without a frame, {(62500 - n) / 62500:.1%}; {n / 30:.2f} s")
f0 = 18647; p0 = P[f0]; print("frames", f0, "to", f0 + 3, f"at {f0 / 30:.2f} s show pixels", (P[f0:f0 + 4] - p0).tolist(), "after", p0)
T = lambda x, y, s, c=INK, z=34: words(d, x, y, s, c, z)
head = lambda y, s, x=20: T(x, y, s, ORANGE, 42)
def lines(x, y, *t, c=INK, step=44):
    for i, s in enumerate(t): T(x, y + step * i, s, c)
def tile(x, y, w, c=DIM): d.rectangle([x - 3, y - 3, x + w + 2, y + w + 2], outline=c, width=3)

# 1. the kinds of source and the common steps
im, d = sheet(1580); u, X = 180, lambda i: 20 + 195 * i
head(48, "1  Sources"); y = 76
put(im, light, X(0), y, u, u, True)
put(im, np.asarray(Image.open("analysis/cullet-shape/faces.png").convert("RGB").crop((30, 70, 760, 800))), X(1), y, u, u, True)
for i, s in enumerate(("Violet", "orange", "often gives", "rise ...")): T(X(2) + 6, y + 40 + 42 * i, s, INK, 32)
put(im, np.asarray(Image.open("analysis/lock-icons/lock-and-doom3.png").convert("RGB").crop((21, 47, 383, 410))), X(3), y, u, u, True)      # decoded from LOCK's sound there
v = sosfiltfilt(butter(6, (500, 1700), "band", fs=48000, output="sos"), np.array(L[20 * 48000:42 * 48000, 1], float))[int(6.5 * 48000):int(15.5 * 48000)]      # the voice in LOCK; the low throbbing is left out
v = v[:len(v) // 2700 * 2700].reshape(-1, 2700); q = 80 / np.abs(v).max()
for i, r in enumerate(v): x = X(4) + 10 + i * (u - 20) / len(v); d.line([x, y + 90 - r.max() * q, x, y + 90 - r.min() * q], fill=BLUE, width=2)
for i, (s, t) in enumerate((("Picture", "LOCK"), ("3D model", "CULLET"), ("Text", "FEND"), ("File", "LOCK"), ("Voice", "LOCK"))):
    tile(X(i), y, u); d.text((X(i) + 90, y + u + 40), s, font=font(36), fill=INK, anchor="ms"); d.text((X(i) + 90, y + u + 84), t, font=font(34), fill=DIM, anchor="ms")
for a, b in ((X(0) + 90, 150), (X(1) + 90, 270), (X(2) + 90, 600), (X(3) + 90, 710), (X(4) + 90, 830)): arrow(d, a, 356, b, 402, DIM, 5)
head(462, "2  Frames"); head(462, "3  Sound", 510)
for j in range(3): put(im, F[f0 + j], 20 + j * 152, 486, 144, 144)
w = np.array(L[60 * 48000:60 * 48000 + 1792, 0]); d.line(list(zip(np.linspace(510, 980, len(w)), 612 - w * 118)), fill=BLUE, width=4, joint="curve")
lines(20, 680, "One color to a frame:", "a pixel, or a corner of", "a shape. Dots are added"); lines(510, 680, "One height of the wave", "for each number. Voices", "and music: cut or slowed")
T(20, 832, "Models: Blender", GREEN); lines(20, 876, "Proven for BREADTH,", "likely or better for ten"); T(20, 984, "Frames: unknown", ORANGE)
T(510, 832, "Files: Audacity", GREEN); lines(510, 876, "Proven for LOCUS,", "likely for the others")
arrow(d, 240, 1010, 240, 1054, DIM, 5); arrow(d, 700, 940, 470, 1064, DIM, 5)
head(1112, "4  One video, posted"); T(20, 1166, "Short clips: very likely by a script"); T(20, 1210, "Long videos: unknown"); arrow(d, 240, 1232, 240, 1276, DIM, 5)
head(1334, "5  YouTube compresses it")
c = F[f0].astype(int); e = np.abs(c - M[f0].astype(int)).sum(2); r, s0 = np.unravel_index(e.argmax(), e.shape); r1, c1 = r // 8 * 8, s0 // 8 * 8
put(im, np.clip((c[r1 - 1:r1 + 9, c1 - 1:c1 + 9] - M[f0]) * 6 + M[f0], 0, 255), 20, 1362, 190, 190); print("dot of frame", f0, "at row", r, "column", s0, "from 0")
lines(236, 1410, "Left: a dot in LOCK, contrast raised", "6 times. Compression left marks", "round it, in 8 × 8 pixels")
im.save(O2 + "process.png", optimize=True); print("process.png", im.size)

# 2. one video, LOCK
im, d = sheet(1960); R = 520; d.line([500, 70, 500, 1390], fill="#3a3a38", width=2)
head(46, "The picture"); head(46, "The left sound channel", R)
head(118, "1  A picture", 20); head(118, "1  A program", R)
put(im, light, 20, 142, 210, 210, True); icon = Image.open(H0 + "file-to-sound.png").convert("RGB").crop((20, 192, 210, 382)); im.paste(icon.resize((210, 210), Image.LANCZOS), (R, 142))
lines(246, 190, "250 × 250", "pixels", "The original", "is unknown"); lines(R + 226, 190, "Hearthstone", ".exe. Shown:", "its icon,", "part of it")
head(424, "2  Read by rows"); head(424, "2  Read as bytes", R)
b = eval(re.search(r"heard from [\d.]+ s: (\[.*?\])", open(H0 + "file_to_sound.txt").read()).group(1))[:6]
seq = np.arange(6); shown = {int(p - p0): k + f0 for k, p in enumerate(P[f0:f0 + 6])}
for i in seq:
    x = 20 + i * 76; k = shown.get(int(i))
    if k is not None: d.rectangle([x, 448, x + 70, 518], fill=tuple(int(z) for z in M[k]))
    else: d.rectangle([x, 448, x + 70, 518], outline=DIM, width=3); d.text((x + 35, 483), "?", font=font(36), fill=DIM, anchor="mm")
    x = R + i * 76; d.rectangle([x, 448, x + 70, 518], fill="#3a3a38"); d.text((x + 35, 483), str(b[i]), font=font(34), fill=INK, anchor="mm")
lines(20, 566, "Six pixels, left to right.", "\"?\": lost in step 4"); lines(R, 566, "Six bytes, from the end", "of the file to its start")
head(682, "3  Frames, dots"); head(682, "3  Heights", R)
for j in range(3): put(im, F[f0 + j], 20 + j * 152, 706, 144, 144)
Y = lambda z: 846 - z / 255 * 130; g = 76; k0 = (11236450 - int(re.search(r"bytes (\d+) down", open(H0 + "file_to_sound.txt").read()).group(1))) * 32 + 16      # as in ../file_to_sound.py: 32 samples a byte, counted back from byte 11,236,450
for i in seq: d.rectangle([R + i * g + 2, Y(b[i]), R + i * g + g - 3, 850], fill="#3a3a38"); d.line([R + i * g + 2, Y(b[i]), R + i * g + g - 3, Y(b[i])], fill=ORANGE, width=6)
w = np.array(L[k0:k0 + 6 * 32, 0], float); w = (w - w.min()) / (w.max() - w.min()) * 235 + 10; d.line(list(zip(R + (np.arange(len(w)) + .5) * g / 32, Y(w))), fill=BLUE, width=5, joint="curve"); print("bytes", b, "heard from sample", k0)
lines(20, 898, "One pixel fills a frame of", "50 × 50. One dot is added"); lines(R, 898, "Orange: the bytes.", "Blue: the video's sound")
head(1014, "4  Speed"); head(1014, "4  Speed", R)
lines(20, 1068, "38 pixels a second, saved", "at 30 frames a second.", "13,158 pixels, 21%, lost"); lines(R, 1068, "1,500 bytes a second,", "raised to a sound rate by a", "common method of slowing")
head(1228, "How certain"); head(1228, "How certain", R)
lines(20, 1282, "Rows: proven", c=GREEN); lines(20, 1326, "250 columns: very likely", c=BLUE); lines(20, 1370, "Program: unknown", c=ORANGE)
lines(R, 1282, "Program: very likely", c=BLUE); lines(R, 1326, "Slowing: very likely", c=BLUE); lines(R, 1370, "Audacity: likely", c="#d9a441")
arrow(d, 240, 1396, 240, 1444, DIM, 5); arrow(d, 740, 1396, 740, 1444, DIM, 5)
head(1502, "5  Mixed and joined in one video")
for y, t, k in ((1530, "picture: 49,342 frames", "#8f8f8c"), (1588, "left: Hearthstone.exe and DOOM3.exe", BLUE), (1646, "right: very likely another file, unknown", "#d98bc0")): d.rectangle([20, y, 980, y + 50], fill=k); d.text((500, y + 25), t, font=font(34), fill="#000000", anchor="mm")
T(20, 1744, "27 minutes 24 seconds. A voice says L, O, C, K"); arrow(d, 240, 1768, 240, 1816, DIM, 5)
head(1874, "6  Posted, and compressed by YouTube"); T(20, 1928, "July 18, 2015")
im.save(O2 + "chain.png", optimize=True); print("chain.png", im.size)
