"""Draws frames-to-picture.png: six frames of LOCK, their colours as pixels, and all 49,342 pixels at a wrong and at the right row length.
Also measures how alike neighbouring rows are at both lengths. Run from the project's top folder:
nice python3 -B analysis/what-is-this-page/walk/frames_to_picture.py > analysis/what-is-this-page/walk/frames_to_picture.txt"""
import glob, subprocess, sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import *
OUT = "analysis/what-is-this-page/walk/"
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", glob.glob("one-offs/first-channel/*LOCK-P5*")[0], "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
F0, N, cols, keep = 18647, 6, [], []
while (b := p.stdout.read(7500 * 1000)):
    a = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3); k = sum(map(len, cols))
    for f in range(max(F0, k), min(F0 + N, k + len(a))): keep.append(a[f - k].reshape(50, 50, 3).copy())
    cols.append(np.median(a, 1).astype(np.uint8))
C = np.concatenate(cols); n = len(C); assert n == 49342 and len(keep) == N
print("frames", n, "| frames shown", F0, "to", F0 + N - 1, "from %.2f s" % (F0 / 30)); print("their colours", [c.tolist() for c in C[F0:F0 + N]])
def lay(w):
    s = np.round(np.arange(int(n / w)) * w).astype(int); m = int(w); return np.stack([C[i:i + m] for i in s if i + m <= n])
bright = C.astype(float).mean(1)
for w in (180, 197, 197.4): s = lay(w).astype(float).mean(2); print("row length", w, "| rows", len(s), "| likeness of each row to the next: %.2f" % np.corrcoef(s[:-1].ravel(), s[1:].ravel())[0, 1])
im, d = sheet(1130); T = lambda x, y, s, c=INK, z=36: words(d, x, y, s, c, z)
T(20, 48, "1  Frames: one plain color each, and a dot", ORANGE, 40)
T(20, 288, "2  Each color becomes one pixel in a row", ORANGE, 40)
for i in range(N):
    x = 20 + i * 160; put(im, keep[i], x, 72, 148, 148); d.rectangle([x, 312, x + 159, 372], fill=tuple(int(v) for v in C[F0 + i])); d.line([x + 74, 226, x + 74, 242], fill=DIM, width=4)
T(20, 442, "3  All 49,342 pixels, row below row", ORANGE, 40)
for x, w, t in ((20, 180, "180 to a row: no picture"), (510, 197.4, "197.4 to a row: a disc")):
    put(im, np.clip(lay(w).astype(int) * 2, 0, 255), x, 466, 470, 594, True); T(x, 1106, t, INK, 36)
y = 466 + int(F0 / 197.4 / (n / 197.4) * 594); xx = 510 + int((F0 % 197.4) / 197.4 * 470); d.rectangle([xx - 9, y - 9, xx + 25, y + 11], outline=ORANGE, width=5)
im.save(OUT + "frames-to-picture.png", optimize=True); print("frames-to-picture.png", im.size)
