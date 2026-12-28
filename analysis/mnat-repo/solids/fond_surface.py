"""FOND's surface from the places of fond_fill.py: fond-surface.model.json for the 3D viewer, fond-surface.obj for 3D programs, fond-surface.png for the page. Run: python3 fond_surface.py WORK"""
import sys, pathlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(ROOT / "tools")); from model import save, faces, points
z = np.load(sys.argv[1] + "/fond-fill.npz"); box, V, N, face = z["box"], z["V"], z["N"], z["face"]; n = 64; O = np.array([1.25, 1.5, 1.4])
used, F = np.unique(box, return_inverse=True); F = F.reshape(box.shape); c = np.stack([used // n**2, used // n % n, used % n], 1) + .5
v = V[used]; have = N[used] > 0; t = ((c - O) * v).sum(1); P = np.where(have[:, None], v * t[:, None] + O, c)            # the point of the ray that comes nearest to the middle of its box
P = np.clip(P, c - .75, c + .75); raw = P.copy()
A = np.concatenate([F, np.roll(F, -1, 1)]).T.reshape(-1); a = np.concatenate([F.ravel(), np.roll(F, -1, 1).ravel()]); b = np.concatenate([np.roll(F, -1, 1).ravel(), F.ravel()])
for lam in (.5, -.53) * 6:                                 # Taubin's smoothing: every corner towards the average of its neighbours, and back again
    s = np.zeros_like(P); np.add.at(s, a, P[b]); m = np.bincount(a, minlength=len(P))[:, None]; P = P + lam * (s / m - P)
print("squares", len(F), "corners", len(P), "| size in boxes", np.ptp(raw, 0).round(1), "| moved by the smoothing, boxes, median", np.median(np.linalg.norm(P - raw, axis=1)).round(2))
q = np.linalg.svd(raw - raw.mean(0), compute_uv=False); print("spread along its three own axes, first = 1:", (q / q[0]).round(3))
sc = lambda X: (X * 255 / 64).clip(0, 255); o = np.argsort(face)
save(HERE / "fond-surface.model.json", "FOND: the surface", [faces("Smoothed", sc(P), F[o], "#e0a040", number=face[o]), faces("As calculated", sc(raw), F[o], "#8fb4e0", number=face[o], hidden=True)], about="4,220 of the 7,600 squares of FOND, those that could be placed. Red, green and blue give the direction, the order of the list the distance")
with open(HERE / "fond-surface.obj", "w") as f:
    for p in raw: f.write("v %.2f %.2f %.2f\n" % tuple(p))
    for s in F[o] + 1: f.write("f %d %d %d %d\n" % tuple(s))
def view(X, ax, ay, w, h, s):
    ca, sa = np.cos(ax), np.sin(ax); cb, sb = np.cos(ay), np.sin(ay); Q = (X - 32) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T @ np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]).T
    T = Q[F]; nr = np.cross(T[:, 2] - T[:, 0], T[:, 3] - T[:, 1]); nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9; L = .25 + .75 * np.abs(nr @ np.array([.45, .5, .74])); im = Image.new("RGB", (w, h), (24, 26, 30)); d = ImageDraw.Draw(im)
    for i in np.argsort(T[..., 2].mean(1)): d.polygon([(w / 2 + x * s, h / 2 - y * s) for x, y in T[i, :, :2]], fill=tuple(int(k * L[i]) for k in (240, 176, 80)))
    return im
W, H = 500, 460; im = Image.new("RGB", (2 * W + 10, 2 * H + 10), (255, 255, 255))
for i, (ax, ay) in enumerate(((0.4, .3), (1.97, .3), (3.54, .3), (5.11, .3))): im.paste(view(P, ax, ay, W, H, 6.6), ((i % 2) * (W + 10), (i // 2) * (H + 10)))
im.save(HERE / "fond-surface.png")
