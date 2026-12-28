"""Draws how one square is sent: FEND, three of four corners (fend-square.png); DUAL, two triangles (dual-square.png).  From the project folder: PYTHON -B analysis/dual-faces/how_sent.py WORK
The three colours in the first drawing are those of one square of FEND's third chart, as decoded: the one whose red and green lie nearest to the calculated places (WORK, written by decode.py). The side of DUAL's square is schematic."""
import sys; from points import fend; sys.path.insert(0, "analysis/shorter-pages"); import kit; from kit import *; kit.O = "analysis/dual-faces/"
T = fend(sys.argv[1])[2 + 2 * 29403:2 + 3 * 29403].reshape(99, 99, 3, 3); R, K = np.mgrid[0:99, 0:99] * 255 / 99; E = np.stack([np.stack([K + b * 255 / 99, R + a * 255 / 99], -1) for a, b in ((0, 1), (1, 1), (0, 0))], 2); miss = np.abs(T[..., :2] - E).max((2, 3)); r, c = np.unravel_index(miss.argmin(), miss.shape); Q = T[r, c]     # the square whose red and green the video kept best
print("chart 3, row", r + 1, "square", c + 1, Q.round(1).tolist(), "off by at most %.2f; all squares, middle value %.2f" % (miss.min(), np.median(miss)))
def dot(d, x, y, t, col, r=32): d.ellipse([x - r, y - r, x + r, y + r], fill=col); d.text((x, y), t, font=font(40), fill="#0c0c0c", anchor="mm")
im, d = sheet(760); words(d, 30, 56, "One square of the net"); words(d, 560, 56, "The three frames"); G = "#4a4a50"
x0, y0, s = 110, 190, 300
for k in (-1, 0, 1, 2):
    a = y0 + k * s; b = x0 + k * s
    if 90 < a < 560: d.line([20, a, 500, a], fill=G, width=3)
    if 20 < b < 500: d.line([b, 100, b, 580], fill=G, width=3)
d.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s)], fill="#3a2718"); d.line([x0, y0, x0 + s, y0, x0 + s, y0 + s, x0, y0 + s, x0, y0], fill=INK, width=6)
arrow(d, x0 + s, y0 + 40, x0 + s, y0 + s - 38); arrow(d, x0 + s - 28, y0 + s - 28, x0 + 30, y0 + 30)
for (x, y), t, col in zip(((x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)), "1234", (ORANGE, ORANGE, ORANGE, "#77777c")): dot(d, x, y, t, col)
for k, (q, n) in enumerate(zip(Q, "231")):
    y = 100 + k * 160; d.rectangle([560, y, 680, y + 120], fill=tuple(int(v) for v in q.round())); dot(d, 730, y + 60, n, ORANGE); [d.text((790, y + 20 + 41 * j), f"{w} {q[j]:.0f}", font=font(34), fill=INK, anchor="lm") for j, w in enumerate(("red", "green", "blue"))]
for k, t in enumerate(("Orange: the corners that are sent, in the order 2, 3, 1.", "Gray: corner 4, which is left out. The next square", "of the net begins one step to the right.")): words(d, 30, 640 + 48 * k, t, DIM, 36)
save(im, "fend-square.png")
im, d = sheet(640); s = 280
for k, (x0, head, tri, order) in enumerate(((90, "First triangle: 1, 2, 3", (0, 1, 2), "123"), (600, "Second: 3, 4, 1", (2, 3, 0), "341"))):
    y0 = 150; C = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]; words(d, x0 - 50, 60, head); d.polygon([C[i] for i in tri], fill="#3a2718" if k == 0 else "#17293d"); d.line(C + [C[0]], fill=INK, width=6); col = (ORANGE, BLUE)[k]
    for a, b in zip(tri, tri[1:]): (ax, ay), (bx, by) = C[a], C[b]; ux, uy = np.sign(bx - ax), np.sign(by - ay); arrow(d, ax + 34 * ux, ay + 34 * uy, bx - 36 * ux, by - 36 * uy, col)
    for i, p in enumerate(C): dot(d, *p, str(i + 1), col if i in tri else "#77777c")
for k, t in enumerate(("Six points for a face of four corners, two frames each.", "A face of three corners is sent as one triangle.")): words(d, 40, 540 + 50 * k, t, DIM, 36)
save(im, "dual-square.png")
