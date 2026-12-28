"""Two drawings for the page DUAL, from the raw colours. From the project folder: nice PYTHON -B analysis/dual-page/figures.py
frames-to-triangle.png: twelve frames in a row and the two triangles they draw. triangles-to-surface.png: a stretch of the list, alone and in its place on the whole."""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/dual-page"]
import numpy as np, kit; from kit import *; from skin import points; kit.O = "analysis/dual-page/"
P = points(); T = P[:591360].reshape(-1, 3, 3)
# a face of four corners: point 3 of one triangle is point 1 of the next, and the other way round; large, seen well from the front, away from the edges of the list
A, B = T[:-1], T[1:]; miss = np.maximum(np.abs(A[:, 2] - B[:, 0]).max(1), np.abs(A[:, 0] - B[:, 2]).max(1)); n = lambda t: np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); a, b = n(A), n(B); size = np.minimum(np.abs(a[:, 2]), np.abs(b[:, 2])); good = (miss == 0) & (a[:, 2] * b[:, 2] > 0); side = np.maximum(*[((np.roll(t, -1, 1) - t) ** 2).sum(2).max(1) for t in (A, B)]); k = np.flatnonzero(good & (size >= 4))[np.argmax((size / side)[good & (size >= 4)])]
print("pair of triangles", k, k + 1, "| frames", 6 * k + 1, "to", 6 * k + 12, "| DUAL", 6 * k // 120000, "at %.1f s" % (6 * k % 120000 / 30), T[k].tolist(), T[k + 1].tolist()); print("pairs that meet exactly at both ends: %.1f%% of neighbours" % (100 * (miss == 0).mean()))
im, d = sheet(1290); two = T[k:k + 2]; lo = two.reshape(-1, 3)[:, :2].min(0) - 1.0; hi = two.reshape(-1, 3)[:, :2].max(0) + 1.0; span = (hi - lo).max(); lo = (lo + hi - span) / 2
for r, (t, c) in enumerate(((two[0], ORANGE), (two[1], BLUE))):
    y = 70 + r * 300; words(d, 20, y - 20, ("First triangle: six frames", "Next triangle: six frames")[r], c, 36); words(d, 980, y - 20, "red · green · blue", DIM, 32, "rs")
    for i in range(6): x = 20 + i * 161; d.rectangle([x, y, x + 150, y + 90], fill=tuple(int(v) for v in t[i // 2].round()), outline="#77777c")
    for i in range(3): x = 20 + i * 322; words(d, x + 155, y + 132, f"Corner {'123'[i] if r == 0 else '341'[i]}", INK, 34, "mm"); words(d, x + 155, y + 178, " · ".join(f"{v:.0f}" for v in t[i]), DIM, 36, "mm")
x0, y0, w = 230, 690, 520; at = lambda p: (x0 + (p[0] - lo[0]) / span * w, y0 + w - (p[1] - lo[1]) / span * w)
for v in range(int(np.ceil(lo[0])), int(lo[0] + span) + 1): X = at((v, 0))[0]; d.line([X, y0, X, y0 + w], fill="#2c2c30", width=2)
for v in range(int(np.ceil(lo[1])), int(lo[1] + span) + 1): Y = at((0, v))[1]; d.line([x0, Y, x0 + w, Y], fill="#2c2c30", width=2)
for t, c, f in ((two[0], ORANGE, "#3a2718"), (two[1], BLUE, "#17293d")): q = [at(p) for p in t]; d.polygon(q, fill=f); d.line(q + [q[0]], fill=c, width=6)
c0 = np.mean([at(p) for p in (two[0][0], two[0][1], two[0][2], two[1][1])], 0)
for p, m in ((two[0][0], "1"), (two[0][1], "2"), (two[0][2], "3"), (two[1][1], "4")): x, y = at(p); d.ellipse([x - 27, y - 27, x + 27, y + 27], fill=INK); d.text((x, y), m, font=font(38), fill="#0c0c0c", anchor="mm")
words(d, 20, y0 + 40, "Up: green", DIM, 34); words(d, x0 + w + 15, y0 + w - 8, "Across: red", DIM, 34); words(d, 20, y0 + w + 60, "One square of the grid is one level. Blue, the depth, is left out.", DIM, 32); save(im, "frames-to-triangle.png")
# a stretch of the list
m = 400; best = None
for s in range(2000, 190000, 400):
    t = T[s:s + m]; q = np.abs(n(t)); share = q[:, 2].sum() / np.linalg.norm(n(t), axis=1).sum(); ext = np.ptp(t.reshape(-1, 3), axis=0)
    score = share - ext[:2].max() / 100 - ext[2] / 100
    if best is None or score > best[0]: best = (score, s)
s = best[1]; t = T[s:s + m]; print("stretch: triangles", s + 1, "to", s + m, "| extent", np.ptp(t.reshape(-1, 3), axis=0), "| score %.2f" % best[0], "| DUAL", 6 * s // 120000, "at %.0f to %.0f s" % (6 * s % 120000 / 30, 6 * (s + m) % 120000 / 30))
im, d = sheet(660); C = 485; words(d, 10, 44, "400 triangles in a row", ORANGE, 36); words(d, 510, 44, "Their place among all", INK, 36); y0 = 70; q = t.reshape(-1, 3); c = (q.min(0) + q.max(0)) / 2; r = np.ptp(q, axis=0)[:2].max() / 2 * 1.06; f = lambda p: (5 + C / 2 - (p[0] - c[0]) / r * C / 2, y0 + C / 2 - (p[1] - c[1]) / r * C / 2)
for g in t[np.argsort(-t[:, :, 2].mean(1))]: h = [f(p) for p in g]; d.polygon(h, fill="#3a2718"); d.line(h + [h[0]], fill=ORANGE, width=2)
px = np.asarray(im).copy(); X = (505 + C / 2 - (P[:, 0] - 124.5) / 118 * C / 2).astype(int).clip(505, 987); Y = (y0 + C / 2 - (P[:, 1] - 132) / 118 * C / 2).astype(int).clip(y0, y0 + C - 3); z = np.full(px.shape[:2], 999.)
for a, b in np.ndindex(3, 3): np.minimum.at(z, (Y + a, X + b), P[:, 2])
show = z < 999; px[show] = (np.array([215, 215, 210]) * (1.02 - z[show][:, None] / 150)).clip(30, 255)
im = Image.fromarray(px); d = ImageDraw.Draw(im); u = lambda p: (505 + C / 2 - (p[0] - 124.5) / 118 * C / 2, y0 + C / 2 - (p[1] - 132) / 118 * C / 2); l, h = u(q.max(0)), u(q.min(0)); d.rectangle([l[0] - 4, l[1] - 4, h[0] + 4, h[1] + 4], outline=ORANGE, width=4)
for x in (5, 505): d.rectangle([x, y0, x + C - 1, y0 + C - 1], outline="#3a3a38")
words(d, 10, 610, "Gaps and overlaps come from the video, whose rounding", DIM, 32); words(d, 10, 640, "and compression move the corners a little.", DIM, 32); save(im, "triangles-to-surface.png")
