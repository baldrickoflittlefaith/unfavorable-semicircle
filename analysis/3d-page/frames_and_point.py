"""Two pictures for the page on composites in 3D. From the project folder:
nice python3 -B analysis/3d-page/frames_and_point.py
three-frames.png: three real frames of BREADTH 0, decoded from the saved video and enlarged. thumbs/point.png: the 42,672 small faces of POINT (models/point-surface, "Small faces, as sent"), filled and coloured by
their place in the list, purple first and yellow last. The colours and the shading are ours. Seen from the direction in which the 3D view of the page opens."""
import base64, glob, json, subprocess, sys; sys.path[:0] = ["analysis/shorter-pages"]
import matplotlib; from kit import *
D = "analysis/3d-page/"; F = ((20954, "11:38", (103, 106, 112)), (97000, "53:53", (131, 72, 74)), (384468, "3:33:35", (98, 119, 108)))
v = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BREADTH 0-*")[0]; im, d = sheet(470)
for i, (n, t, c) in enumerate(F):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{n / 30 - .01:.3f}", "-i", v, "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(50, 50, 3)
    m = a.reshape(-1, 3).mean(0); print("frame", n, "mean colour decoded here", m.round(1), "in the saved list", c); assert np.abs(m - c).max() < 3
    x = 5 + i * 335; put(im, a, x, 5, 320, 320); d.rectangle([x, 5, x + 319, 324], outline="#3a3a38"); words(d, x, 370, f"Frame {n:,}", INK, 38); words(d, x, 412, t, DIM, 34); words(d, x, 454, " · ".join(map(str, c)), ORANGE, 34)
im.save(D + "three-frames.png", optimize=True)

p = json.load(open("analysis/point-page/point-surface.model.json"))["parts"][0]; b = lambda k, t: np.frombuffer(base64.b64decode(p[k]), t); P = b("points", "<u2").reshape(-1, 3) / 257; Q = P[b("faces", "<u2").reshape(-1, 4)]; print(p["name"], len(Q), "faces")
y, t = -.62, .42; cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(t), np.sin(t); Q = Q @ np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]]).T   # as in viewer/web/cloud.js
N = np.cross(Q[:, 2] - Q[:, 0], Q[:, 3] - Q[:, 1]); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; light = .4 + .6 * np.abs(N @ np.array([.3, .5, .81])); C = 600; lo, hi = Q.reshape(-1, 3).min(0), Q.reshape(-1, 3).max(0); r = (hi - lo)[:2].max() / 2 * 1.05
g = np.linspace(0, 1, 14); u, w = [a.ravel() for a in np.meshgrid(g, g)]; W = np.stack([(1 - u) * (1 - w), u * (1 - w), u * w, (1 - u) * w]); X = np.einsum("fkc,kn->fnc", Q, W).reshape(-1, 3) - (hi + lo) / 2
ink = np.array(matplotlib.colormaps["plasma"](.12 + .85 * np.arange(len(Q)) / len(Q)))[:, :3] * 255 * light[:, None]; ink = np.repeat(ink, len(u), 0); k = np.argsort(X[:, 2], kind="stable"); ink = ink * (.6 + .4 * np.clip(X[:, 2:] / r * .5 + .5, 0, 1))
px = np.full((C, C, 3), 12, np.uint8); px[(C / 2 - X[k, 1] / r * C / 2).astype(int), (C / 2 + X[k, 0] / r * C / 2).astype(int)] = ink[k]
Image.fromarray(px).resize((300, 300), Image.LANCZOS).quantize(96, dither=0).save(D + "thumbs/point.png", optimize=True)
