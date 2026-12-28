"""Three pictures and one sound for the page on CULLET. From the project folder:
nice PYTHON -B analysis/cullet-page/walk/figures.py TEXT CAGE.pkl MODELS.json ORDER.json CULLET.pgm
TEXT: cullet_C.txt of analysis/sound-files/cullet_read.py. CAGE.pkl: analysis/cullet-shape/mesh.py. MODELS.json: analysis/cullet-parts/models.py, run in Blender 2.79b.
ORDER.json: the lists cullet and new() of analysis/cullet-blender/inside.py, as "old" and "new"; new() was run in Blender 4.2.23. CULLET.pgm: made by cullet_shape.py."""
import sys, json, pickle, subprocess, numpy as np; sys.path[:0] = ["analysis/shorter-pages", "analysis/cullet-parts"]
from kit import *; from PIL import Image; given = sys.argv; sys.argv = ["", "analysis/cullet-parts/cages.json"]; from match import target, name, flip; sys.argv = given
O2 = "analysis/cullet-page/walk/"; VIDEO = "one-offs/ot-channel/♐♐CULLET.mp4"
Image.open(sys.argv[5]).save(O2 + "program-picture.png", optimize=True)

# the 64 small faces of one larger face, in the order of the list
L = json.load(open(sys.argv[4])); im, d = sheet(640); ramp = lambda t: tuple(int(a + (b - a) * t) for a, b in zip((38, 62, 110), (255, 160, 70)))
for x0, k, h, g in ((20, "old", "CULLET, and", "Blender 2.79b"), (520, "new", "Blender", "4.2.23")):
    words(d, x0, 45, h, INK, 38); words(d, x0, 90, g, INK, 38); u = 57; at = lambda p: (x0 + p[0] * u, 115 + p[1] * u); mid = []
    for i, f in enumerate(L[k]):
        q = np.array(f); d.rectangle([*at(q.min(0)), *at(q.max(0))], fill=ramp(i / 63), outline=BG, width=2); mid.append(at(q.mean(0)))
    for i in range(16): x, y = mid[i]; d.text((x, y), str(i + 1), font=font(34), fill="#ffffff", anchor="mm")
words(d, 20, 620, "1 to 16: the first small faces. Blue: early. Orange: late", DIM, 34); im.save(O2 + "small-faces.png", optimize=True)

# three parts beside the shapes made in Blender
D = json.load(open(sys.argv[3])); X = np.asarray(pickle.load(open(sys.argv[2], "rb"))["X"], float)
def rot(a, b): ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b); return np.array([[ca, sa, 0], [sa * sb, -ca * sb, cb], [-sa * cb, ca * cb, sb]]).T      # to across, up, near
def draw(d, F, V, R, cx, cy, size, number):
    V = np.asarray(V, float); use = np.unique(np.concatenate([np.asarray(f) for f in F])); W = (V - (V[use].min(0) + V[use].max(0)) / 2) @ R; W[:, :2] *= size / max(np.ptp(W[use, 0]), np.ptp(W[use, 1])); c0 = (W[use].min(0) + W[use].max(0)) / 2
    p = lambda v: (cx + W[v, 0] - c0[0], cy - W[v, 1] + c0[1]); n = len(F); order = sorted(range(n), key=lambda i: W[F[i], 2].mean()); front = []
    for i in order:
        q = W[F[i]]; nrm = np.cross(q[1] - q[0], q[2] - q[0]); lit = .55 + .45 * abs(nrm @ [.3, .5, .8]) / (np.linalg.norm(nrm) + 1e-9); d.polygon([p(v) for v in F[i]], fill=tuple(int(c * lit) for c in ramp(i / (n - 1))), outline=BG, width=3)
    if number:      # a number on every face that can be seen well, in the middle of what is seen of it
        seen = Image.new("L", (1000, 1130)); s = ImageDraw.Draw(seen); [s.polygon([p(v) for v in F[i]], fill=i + 1) for i in order]; a = np.asarray(seen)
        for i in range(n):
            y, x = np.nonzero(a == i + 1)
            if len(x) > 2500: d.text((x.mean(), y.mean()), str(i + 1), font=font(38), fill="#ffffff", anchor="mm", stroke_width=4, stroke_fill="#000000")
im, d = sheet(1130); words(d, 330, 45, "Blender 2.79b", INK, 38, "ms"); words(d, 780, 45, "CULLET", INK, 38, "ms")
for k, (nm, key, T, el, y, size) in enumerate((("Drum", "drum", target(28), -.45, 230, 300), ("Rod", "rod", target(30, 1, 1), .55, 580, 340), ("Open box", "open", target(33, 2), .6, 920, 340))):
    B = D[key]["F"]; V = D[key]["V"]
    if name(T) != name(B): T = flip(T)
    assert name(T) == name(B); m = {}; [m.__setitem__(a, b) for f, g in zip(T, B) for a, b in zip(f, g)]; a = list(m); A = X[a]; Z = np.asarray(V, float)[[m[x] for x in a]]; ca, cb = A.mean(0), Z.mean(0); U, S, Vt = np.linalg.svd((A - ca).T @ (Z - cb)); Y = np.zeros_like(X); Y[a] = (A - ca) @ (U @ Vt)
    R = rot(-.5, el); draw(d, B, V, R, 330, y, size, len(B) < 12); draw(d, T, Y, R, 780, y, size, len(B) < 12); words(d, 20, y + 10, nm if nm != "Open box" else "Open", INK, 36)
    if nm == "Open box": words(d, 20, y + 52, "box", INK, 36)
words(d, 20, 1110, "Blue: early in the list. Orange: late", DIM, 34); im.save(O2 + "parts-match.png", optimize=True)

# two seconds of the sound, the lines in them, and the same frames
b = open(sys.argv[1], "rb").read(); lines = b.split(b"\r\n"); starts = np.cumsum([0] + [len(l) + 2 for l in lines]); f0 = 184320; t0 = .049 + starts[f0] / 300; n = int(np.searchsorted(starts, starts[f0] + 600)) - f0 - 1
C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); T = np.array([[int(x) for x in l.split(b",")] for l in lines[f0:f0 + n]]); print("from %.2f s: %d whole lines; within 3 levels of the same frame: %d" % (t0, n, (np.abs(T - C[f0:f0 + n]).max(1) <= 3).sum()))
print("  ".join(l.decode() for l in lines[f0:f0 + n]))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.4f" % t0, "-i", VIDEO, "-t", "2", "-af", "highpass=f=20,volume=-6dB,afade=t=in:d=0.03,afade=t=out:st=1.95:d=0.05", "-map", "a:0", "-map_metadata", "-1", "-b:a", "128k", O2 + "two-seconds.mp3"], check=True)
