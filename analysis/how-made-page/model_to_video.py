"""Draws model-to-video.png: how a 3D model became a video, with the real case BREADTH. Real: the frames and their numbers. Calculated by this project: the model and its faces, from a run of tools/repeat/breadth_blender.py in Blender 2.79b.
From the project folder: nice PYTHON -B analysis/how-made-page/model_to_video.py STEPS.npz BREADTH-1.webm      STEPS.npz comes from analysis/breadth-page/run.sh. Prints the numbers that the drawing shows."""
import sys, subprocess, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import *
z = np.load(sys.argv[1]); U = 20.99; V = {k: z["v%d" % k] * U for k in (1, 2, 3, 5, 8, 9)}; E8 = z["e8"]; MID = np.array([111.2, 107, 109]); rng = np.random.default_rng(0)
RING, EDGE = 107, 9431                    # ring 107 of BREADTH 1, counted from the first whole one, is edge 9,431 of step 8: the nearest of the edges within 45 places
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[2], "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); C, KEEP = [], {}
while b := p.stdout.read(7500 * 1000):
    a = np.frombuffer(b, np.uint8).reshape(-1, 50, 50, 3); n0 = sum(map(len, C)); C.append(a.reshape(-1, 2500, 3).mean(1)); KEEP.update({n0 + i: a[i].copy() for i in range(len(a)) if 9000 < n0 + i < 9300})
C = np.concatenate(C); n = np.arange(len(C)); entry = (102 * n + 414) // 90; k = entry // 6 - 9; place = entry % 6
def corner(face, c):                      # c: 1 to 4. 1 and 2 are the ends of the edge at this step of the turn, 4 and 3 the same ends one step later
    P = V[8][E8[EDGE, (0, 1, 1, 0)[c - 1]]]; a = 2 * np.pi * (face + (c > 2)) / 16; return np.array([np.cos(a) * P[0] - np.sin(a) * P[1], np.sin(a) * P[0] + np.cos(a) * P[1], P[2]]) + MID
LIST = (1, 2, 3, 3, 4, 1); w = np.flatnonzero(k // 16 == RING); miss = [np.abs(C[i] - corner(k[i] % 16, LIST[place[i]])).max() for i in w]; print("frames", len(C), "| ring: %d frames from %d, largest miss of a color: middle %.1f, worst %.1f levels" % (len(w), w[0], np.median(miss), max(miss)))
full = [f for f in range(16) if len(set(place[w[k[w] % 16 == f]])) == 6]; print("faces with all six frames:", full); F = full[len(full) // 2]; fr = w[k[w] % 16 == F]
calc = np.array([corner(F, c) for c in LIST]); print("face", F, "frames", fr[0], "to", fr[-1], "at %.1f s" % (fr[0] / 30)); print("calculated", calc.round().astype(int).tolist()); print("sent      ", C[fr].round().astype(int).tolist())

im, d = sheet(1865); head = lambda y, t: words(d, 20, y, t, ORANGE, 40); mid = lambda x, y, t, n=34: d.text((x, y), t, font=font(n), fill=INK, anchor="ms")
def rot(y, p): cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); return np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])
VIEW = rot(.5, -1.1)
def cloud(P, col, cx, cy, half, reach, r, lines=()):
    S = 3; t = Image.new("RGB", (2 * half * S, 2 * half * S), BG); e = ImageDraw.Draw(t); q = P @ VIEW.T; xy = np.stack([half + q[:, 0] * half / reach, half - q[:, 1] * half / reach], 1) * S; f = .35 + .65 * ((q[:, 2] / reach + 1) / 2).clip(0, 1); o = np.argsort(q[:, 2])
    for i, j in lines: e.line([*xy[i], *xy[j]], fill=tuple((col[i] * f[i]).astype(int)), width=4)
    for i in o: e.ellipse([xy[i, 0] - r * S, xy[i, 1] - r * S, xy[i, 0] + r * S, xy[i, 1] + r * S], fill=tuple((col[i] * f[i]).astype(int)))
    im.paste(t.resize((2 * half, 2 * half), Image.LANCZOS), (cx - half, cy - half))
own = lambda P: (P + MID).clip(0, 255) * .75 + 64; one = lambda P: np.tile([240, 150, 60.], (len(P), 1)); some = lambda P, m: P[np.sort(rng.permutation(len(P))[:m])]
head(48, "1  A model, made in nine steps in Blender")
for i, (s, t, m, reach, r) in enumerate(((1, "Rounded cube", 386, 19, 2), (2, "Half deleted", 177, 19, 2.6), (5, "Turned twice", 26000, 90, .55), (9, "Turned again", 26000, 90, .55))):
    P = some(V[s], m) if m > 1000 else V[s]; cloud(P, one(P) if s < 9 else own(P), 130 + 247 * i, 190, 112, reach, r, z["e%d" % s] if s < 3 else ()); mid(130 + 247 * i, 340, t, 32)
head(428, "2  One face of it, four corners"); R = np.array([[corner(f, c) - MID for c in (1, 2, 3, 4)] for f in range(16)]); q = R @ VIEW.T; s = 1.75; X = 180 + q[..., 0] * s; Y = 590 - q[..., 1] * s; o = np.argsort(q[..., 2].mean(1))
for f in o: d.polygon([(X[f, j], Y[f, j]) for j in range(4)], outline="#8a8a86", fill="#202020", width=2)
d.polygon([(X[F, j], Y[F, j]) for j in range(4)], fill=ORANGE); m = (X[F].mean(), Y[F].mean())
for j in range(4): u = np.array([X[F, j] - m[0], Y[F, j] - m[1]]); u = u / np.linalg.norm(u) * 24; d.text((X[F, j] + u[0], Y[F, j] + u[1]), str(j + 1), font=font(30), fill=INK, anchor="mm")
for i, t in enumerate(("Gray: the 16 faces that the last", "turn makes from one edge.", "Orange: one of them. It is listed", "as triangles 1, 2, 3 and 3, 4, 1")): words(d, 370, 520 + 46 * i, t, INK, 34)
def table(y, title, rows, cell):
    head(y, title)
    for i in range(6): put(im, cell(i), 160 + 138 * i, y + 28, 128, 128)
    for j, t in enumerate(("red", "green", "blue")):
        words(d, 20, y + 200 + 42 * j, t, DIM, 34)
        for i in range(6): mid(224 + 138 * i, y + 200 + 42 * j, "%d" % round(rows[i][j]))
table(790, "3  Their places, taken as colors", calc, lambda i: np.tile(calc[i].clip(0, 255), (2, 2, 1)))
for i in range(6): x, y = 224 + 138 * i, 882; d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=BG); d.text((x, y), str(LIST[i]), font=font(36), fill=INK, anchor="mm")
table(1140, "4  The six frames in the video", C[fr], lambda i: KEEP[fr[i]])
head(1490, "5  All its frames, as places again"); P = some(C[np.linalg.norm(C - MID, axis=1) < 100] - MID, 60000); cloud(P, own(P), 180, 1680, 160, 92, .55)
for i, t in enumerate(("60,000 of the 788,571 frames of", "BREADTH 1. The model returns: a", "full ball inside two hollow ones")): words(d, 370, 1640 + 46 * i, t, INK, 34)
im.save("analysis/how-made-page/model-to-video.png", optimize=True); print(im.size)
