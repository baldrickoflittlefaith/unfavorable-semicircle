"""The worked example of the page on composites in 3D: three frames of BREADTH 0 and the places that their colours give.
From the project folder: nice PYTHON -B analysis/3d-page/v2/example.py > analysis/3d-page/v2/example.txt   (numpy, Pillow, matplotlib's font list, ffmpeg)
The frames lie after the last replaced hue (frame 258,608), so that their places are those of the model and not of the second picture. One was chosen in each of the three balls, with colours that are easy to tell apart.
Writes frames.png and colour-position.model.json (then viewer/clouds.py)."""
import glob, subprocess, sys; sys.path[:0] = ["analysis/shorter-pages", "tools"]
from kit import *
import model
D = "analysis/3d-page/v2/"; F = ((384468, "inner ball"), (605412, "middle ball"), (300030, "outer ball")); M = np.array([110, 107, 109.])
v = sorted(glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BREADTH 0-*"))[0]; both = [np.fromfile(f"viewer/composites/series/breadth-{i}.rgb", np.uint8).reshape(-1, 3).astype(float) for i in (0, 1)]; P = both[0]; A = np.concatenate(both)
r = np.linalg.norm(A - M, axis=1); print("frames", len(A), "middle", np.median(A, 0), "| within 30 levels: %.1f%%, 40 to 60: %.1f%%, 78 to 95: %.1f%%" % tuple(100 * x.mean() for x in (r < 30, (r > 40) & (r < 60), (r > 78) & (r < 95))))
im, d = sheet(470); T = []
for i, (n, ball) in enumerate(F):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{n / 30 - .01:.3f}", "-i", v, "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(50, 50, 3)
    c = P[n]; T.append(c); s = n // 30; print("frame", n, "at %d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60), "saved mean colour", c.astype(int), "decoded here", a.reshape(-1, 3).mean(0).round(1), "| from the middle %.1f levels" % np.linalg.norm(c - M)); assert np.abs(a.reshape(-1, 3).mean(0) - c).max() < 3
    x = 5 + i * 335; put(im, a, x, 5, 320, 320); d.rectangle([x, 5, x + 319, 324], outline="#3a3a38"); words(d, x, 370, f"Frame {n:,}", INK, 38); words(d, x, 412, "%d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60), DIM, 34); words(d, x, 454, " · ".join(str(int(k)) for k in c), ORANGE, 34)
im.save(D + "frames.png", optimize=True)
g = np.random.default_rng(0); ball = lambda c, k=350, R=4.5: c + (lambda u: u / np.linalg.norm(u, axis=1)[:, None])(g.normal(size=(k, 3))) * R; q = T[1]
clean = P[258609:]; far = np.linalg.norm(clean - M, axis=1); keep = np.concatenate([g.permutation(np.where(far < 30)[0])[:9000], g.permutation(np.where(far >= 30)[0])[:14000]]); C = clean[np.sort(keep)]
path = np.array([[0, 0, 0], [q[0], 0, 0], [q[0], 0, 0], [q[0], q[1], 0], [q[0], q[1], 0], q])
model.save(D + "colour-position.model.json", "How a color becomes a position", [model.lines("Path to the green point", path, "#ff8a3d"), model.points("Three frames", np.concatenate([ball(c) for c in T]), tints=np.repeat(np.array(T) * .75 + 64, 350, 0), size=1.6), model.points("BREADTH 0 after 2:23:40", C, tints=C * .7 + 76, size=1, hidden=True)],
    labels=[((q[0] / 2, -14, 0), f"red {int(q[0])}"), ((q[0] + 14, q[1] / 2, 0), f"green {int(q[1])}"), ((q[0], q[1] + 16, q[2] / 2), f"blue {int(q[2])}")])
