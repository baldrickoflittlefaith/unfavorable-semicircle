"""LOCK's frames, JALVINSACH's two pictures and Stabilitory Newing's three, drawn large, raw beside smoothed, with outlines. From the project folder:
nice python3 -B analysis/shorter-pages/pictures.py"""
import sys, glob, subprocess; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
# --- LOCK: frames 25001 to 25004, their dots, their pixels
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{25000 / 30 - .001:.4f}", "-i", glob.glob("one-offs/first-channel/*LOCK-P5*")[0], "-frames:v", "5", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50, 3)[1:5]; V = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3); n = len(V)
im, d = sheet(560); words(d, 10, 42, "1. Four frames. Each has one black dot, ringed here")
for i, f in enumerate(F):
    x = 10 + i * 248; put(im, f, x, 62, 235, 235); b = np.median(f.reshape(-1, 3), 0); r, c = np.unravel_index((b - f).sum(-1).argmax(), (50, 50)); ring(d, x + (c + .5) * 4.7, 62 + (r + .5) * 4.7, 22, INK); arrow(d, x + 117, 312, x + 117, 420); print("frame", 25001 + i, "colour", b.astype(int), V[25001 + i], "dot in row", r, "column", c)
    put(im, V[None, 25001 + i][None], x, 440, 235, 60)
words(d, 10, 545, "2. Each frame becomes one pixel of its color"); save(im, "lock-frames.png")
# --- LOCK: two row lengths
br = lambda q: np.clip(q.astype(float) * 1.5, 0, 255); rows = lambda w: V[:n // w * w].reshape(-1, w, 3)
im, d = sheet(590); put(im, br(rows(190)), 5, 60, 490, 525); put(im, br(rows(197)), 505, 60, 490, 525); words(d, 5, 42, "190 frames to a row"); words(d, 505, 42, "197 frames to a row"); save(im, "lock-rows.png")
# --- LOCK: places of the lost pixels, and the shapes in the copy of 2022
full = np.zeros((62500, 3)); full[:] = (231, 102, 36); full[np.floor(np.arange(n) * 19 / 15 + .35).astype(int)] = V; full = full.reshape(250, 250, 3); P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB"))
im, d = sheet(560); put(im, full[100:140, 100:140], 5, 60, 490, 490); put(im, br(P), 505, 60, 490, 490); words(d, 5, 42, "Video: lost pixels orange"); words(d, 505, 42, "Copy posted in 2022")
q = lambda x, y: (505 + x * 1.96, 60 + y * 1.96)
arrow(d, *q(70, 150), *q(100, 128)); words(d, *q(48, 164), "ring", ORANGE, 34, "mm"); arrow(d, *q(60, 40), *q(76, 70)); words(d, *q(55, 28), "outer arc", ORANGE, 34, "mm"); arrow(d, *q(150, 224), *q(100, 226)); words(d, *q(196, 224), "streak", ORANGE, 34, "mm"); save(im, "lock-size.png")
# --- JALVINSACH: even and odd rows apart, brightness averaged
J = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3)[:250000].reshape(500, 500, 3); im, d = sheet(1150)
for k, (t, h) in enumerate((("Even rows", J[::2]), ("Odd rows", J[1::2]))):
    y = 60 + k * 545; s = mean(h[2:].mean(-1).repeat(2, 0), 6); s = s / np.percentile(s, 99.5) * 255; put(im, h.repeat(2, 0), 5, y, 490, 490); put(im, s, 505, y, 490, 490, True); words(d, 5, y - 16, f"{t}, as sent"); words(d, 505, y - 16, "Averaged by this project")
    if k == 0:
        for L in (((128, 0), (165, 130), (232, 280), (305, 490)), ((192, 0), (232, 130), (285, 280), (335, 490))): d.line([(505 + u, y + v) for u, v in L], fill=ORANGE, width=5)
        words(d, 505 + 95, y + 380, "dark band", ORANGE, 34, "mm"); arrow(d, 505 + 180, y + 380, 505 + 262, y + 350)
save(im, "jalvinsach.png")
# --- Stabilitory Newing: bar 3 as sent, and averaged
im, d = sheet(1640)
for k, (nm, w, s) in enumerate((("RATE", 128, 1.2), ("BROTHER", 100, 2), ("BELT", 365, 5))):
    a = np.fromfile(f"viewer/composites/columns/{nm.lower()}.col", np.uint8).reshape(50, -1)[2]; print(nm, a.shape); a = a[:w * w].reshape(w, w) / 38 * 255; m = mean(a, s); lo, hi = np.percentile(m, (.5, 99.5)); y = 60 + k * 545; put(im, a, 5, y, 490, 490); put(im, (m - lo) / (hi - lo) * 255, 505, y, 490, 490, True); words(d, 5, y - 16, f"{nm}, as sent"); words(d, 505, y - 16, "Averaged by this project")
    X = lambda u, v: (505 + u, y + v)
    for name, at, a0, a1 in {"RATE": (("black L", (95, 330), (175, 310), (290, 215)), ("block", (300, 40), (355, 45), (408, 50))), "BROTHER": (("pale band", (330, 90), (300, 115), (250, 190)),), "BELT": (("dark patch", (170, 235), (270, 235), (365, 235)), ("dark edge", (170, 400), (265, 425), (325, 470)))}[nm]: words(d, *X(*at), name, ORANGE, 34, "mm"); arrow(d, *X(*a0), *X(*a1))
[save(im.crop((0, k * 545 + 6, 1000, k * 545 + 550)), f"newing-{t}.png") for k, t in enumerate(("rate", "brother", "belt"))]
