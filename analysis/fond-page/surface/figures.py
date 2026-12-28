"""The drawings of the section on FOND's surface, and that of the upright lines. WORK holds fond-fill.npz (fond_place.py, fond_fill.py in analysis/mnat-repo/solids/).
Run from the project folder: python3 analysis/fond-page/surface/figures.py WORK    needs numpy, scipy, numba, PIL, matplotlib
square.png: square 1,586, its six colours and corners. ray.png: the places on its ray, and those the order leaves. shuffled.png: the first calculation (fond_place.py) on the real list and on the squares in random order.
settle.png: the columns of lines in the first 60 rows."""
import sys; sys.path[:0] = ["analysis/mnat-repo/solids", "analysis/remesh-order", "analysis/shorter-pages"]
import contextlib, io, os, warnings; warnings.simplefilter("ignore")
import kit; from kit import *; kit.O = "analysis/fond-page/surface/"; INK_, BL = INK, BLUE
with contextlib.redirect_stdout(io.StringIO()): import fond_place as fp; from fond_place import *
BLUE = BL; kit.O = "analysis/fond-page/surface/"; ORG = np.array([1.25, 1.5, 1.4]); n = 64; W = sys.argv[1]; z = np.load(W + "/fond-fill.npz"); R6 = R; COL = c.reshape(-1, 6, 3); sq = 1585
# 1. one square
s = COL[sq]; im, d = sheet(1210); words(d, 20, 46, "Square 1,586: six colors as sent"); lab = "123341"; print("colors of the square", s.round().astype(int).tolist())
for k in range(6): d.rectangle([20 + 163 * k, 66, 20 + 163 * k + 145, 176], fill=tuple(int(v) for v in s[k].round())); d.text((92 + 163 * k, 121), lab[k], font=font(56), fill=INK, anchor="mm", stroke_width=3, stroke_fill="#000000")
words(d, 20, 240, "The same, made equally bright"); e = s / s.max(1, keepdims=True) * 230
for k in range(6): d.rectangle([20 + 163 * k, 260, 20 + 163 * k + 145, 370], fill=tuple(int(v) for v in e[k].round())); d.text((92 + 163 * k, 315), lab[k], font=font(56), fill=INK, anchor="mm", stroke_width=3, stroke_fill="#000000")
words(d, 20, 440, "Their directions, seen from black"); v = s / np.linalg.norm(s, axis=1, keepdims=True); m = v.mean(0); m /= np.linalg.norm(m); x = np.cross([0, 1, 0], m); x /= np.linalg.norm(x); y = np.cross(m, x); Q = np.degrees(np.stack([v @ x, v @ y], 1)); Q -= (Q.max(0) + Q.min(0)) / 2; S = 330; X = [(500 + S * a, 800 - S * b) for a, b in Q]; print("directions in degrees", Q.round(2).tolist())
for a, b, col in ((0, 1, ORANGE), (1, 2, ORANGE), (3, 4, BLUE), (4, 5, BLUE)): arrow(d, X[a][0], X[a][1], X[b][0] * .94 + X[a][0] * .06, X[b][1] * .94 + X[a][1] * .06, col, 6)
for k in range(6): d.ellipse([X[k][0] - 13, X[k][1] - 13, X[k][0] + 13, X[k][1] + 13], fill=(ORANGE, BLUE)[k > 2])
cen = np.mean(X, 0)
for t, a, b in (("1", 0, 5), ("2", 1, 1), ("3", 2, 3), ("4", 4, 4)): p = (np.array(X[a]) + X[b]) / 2; o = (p - cen) / np.linalg.norm(p - cen) * 62; d.text(tuple(p + o), t, font=font(60), fill=INK, anchor="mm")
words(d, 20, 1185, "Orange: colors 1 to 3", ORANGE); words(d, 440, 1185, "Blue: 4 to 6", BLUE); d.line([740, 1172, 740 + S / 2, 1172], fill=INK, width=6); d.text((740 + S / 2 + 12, 1185), "½°", font=font(36), fill=INK, anchor="ls"); save(im, "square.png")
# 2. the ray
idx = np.where(use)[0]; K, E, N = options(ray[idx[idx == sq]], ORG, n, R6, .5); e = E[0, :N[0]]; k = K[0, :N[0]]; q = np.stack([e // n**2 % n, e // n % n, e % n], 1) + 1.; q[np.arange(len(q)), e // n**3] -= .5; dist = np.linalg.norm(q - ORG, axis=1)
t = np.where(z["face"] == sq)[0][0]; lo, me, hi = z["rank"][t - 1:t + 2]; print("ray: places", len(k), "distance", dist.min().round(1), dist.max().round(1), "| before, this, after: squares", (z["face"][t - 1:t + 2] + 1).tolist(), "places", [int(lo), int(me), int(hi)], "| left", sorted(zip(k[(k > lo) & (k < hi)].tolist(), dist[(k > lo) & (k < hi)].round(1).tolist())))
im, d = sheet(1330); words(d, 20, 46, "Every place that lies on the ray of square 1,586")
def panel(y0, h, a, b, x0, x1, dots, xt):
    fx = lambda v: 200 + 760 * (v - x0) / (x1 - x0); fy = lambda v: y0 + h - h * (v - a) / (b - a); d.rectangle([200, y0, 960, y0 + h], outline="#555555", width=2); in_ = [(p, w) for p, w in zip(dist, k) if a <= w <= b and x0 <= p <= x1]
    y1, y2 = fy(hi), fy(lo); d.rectangle([202, y1 - (y2 - y1 < 5) * 3, 958, y2 + (y2 - y1 < 5) * 3], fill="#3a3a18")
    for p, w in in_: c_ = GREEN if w == me else ORANGE if lo < w < hi else BLUE; r_ = dots * (1.5 if lo < w < hi and dots > 8 else 1); d.ellipse([fx(p) - r_, fy(w) - r_, fx(p) + r_, fy(w) + r_], fill=c_)
    for v in xt: d.text((fx(v), y0 + h + 44), str(v), font=font(34), fill=DIM, anchor="ms")
    return fx, fy
fx, fy = panel(100, 410, 0, 762048, 0, 80, 6, (0, 20, 40, 60, 80))
for v, s_ in ((0, "0"), (400000, "400,000"), (762048, "762,048")): d.text((188, fy(v) + (12 if v == 0 else 0)), s_, font=font(34), fill=DIM, anchor="rm" if v else "rs")
d.text((960, 600), "Distance in boxes", font=font(34), fill=DIM, anchor="rs"); words(d, 20, 600, "Up: number in Remesh's order", DIM, 34); words(d, 20, 690, "Enlarged around the squares before and after")
fx, fy = panel(715, 430, int(lo) - 36, int(hi) + 36, 54, 64, 13, (54, 56, 58, 60, 62, 64))
for v in (lo, hi): d.text((188, fy(v)), f"{v:,}", font=font(34), fill=INK, anchor="rm"); d.line([202, fy(v), 958, fy(v)], fill="#d8d060", width=3)
d.text((948, fy(hi) - 8), "square after", font=font(34), fill="#d8d060", anchor="rs"); d.text((948, fy(lo) + 40), "square before", font=font(34), fill="#d8d060", anchor="rs"); words(d, 20, 1250, "Orange: also allowed by the two neighbors", ORANGE, 34); words(d, 20, 1300, "Green: allowed, and chosen", GREEN, 34); save(im, "ray.png")
# 3. real and shuffled
if not os.path.exists(W + "/first.npz"):
    cor = np.stack([fp.a, g[:, 1], fp.d, g[:, 4]], 1); cor = cor / np.linalg.norm(cor, axis=2, keepdims=True); al = np.zeros(8); al[[1, 7]] = 1; r = run(ray[use], cor[use], R, 14, al, False); perm = np.random.default_rng(2).permutation(use.sum()); q = run(ray[use][perm], cor[use][perm], R, 14, al, False); np.savez(W + "/first.npz", a=r[3], av=r[4], b=q[3], bv=q[4])
f1 = np.load(W + "/first.npz")
def view(box, V, size, ax=1.97, ay=.3, sc=7.4):
    B = np.stack([box // n**2, box // n % n, box % n], -1) + .5 - ORG; u_ = V[box]; t = (B * u_).sum(-1, keepdims=True); X = np.where(np.isfinite(t) & (np.abs(u_).sum(-1, keepdims=True) > 0), u_ * t, B); X = B + np.clip(X - B, -.75, .75) + ORG - 32
    ca, sa, cb, sb = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay); X = X @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T @ np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]).T; nr = np.cross(X[:, 2] - X[:, 0], X[:, 3] - X[:, 1]); nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9; L = .3 + .7 * np.abs(nr @ np.array([.45, .5, .74]))
    im = Image.new("RGB", (size, size), BG); d = ImageDraw.Draw(im)
    for i in np.argsort(X[..., 2].mean(1)): d.polygon([(size / 2 + a * sc, size / 2 - b * sc) for a, b in X[i, :, :2]], fill=tuple(int(v * L[i]) for v in (240, 176, 80)))
    return im
im, d = sheet(595); words(d, 20, 46, "FOND's list"); words(d, 510, 46, "The same squares, shuffled"); im.paste(view(f1["a"], f1["av"], 470), (20, 66)); im.paste(view(f1["b"], f1["bv"], 470), (510, 66)); d.text((20, 580), f"{len(f1['a']):,} of 6,388 placed", font=font(34), fill=DIM, anchor="ls"); d.text((510, 580), f"{len(f1['b']):,} of 6,388 placed", font=font(34), fill=DIM, anchor="ls"); save(im, "shuffled.png")
# 4. the lines settle
P = c.reshape(228, 200, 3); cols = [6, 10, 12, 21, 62]; im, d = sheet(1150); words(d, 20, 46, "Columns 1 to 60, rows 1 to 60, made equally bright"); H = P / P.max(2, keepdims=True).clip(1) * 255; put(im, H[:60, :60], 20, 66, 960, 480)
A = np.where((P[..., 0] >= 12) & (P[..., 1] >= 12) & (P[..., 2] < 8), np.degrees(np.arctan2(P[..., 1], P[..., 0])), np.nan); words(d, 20, 620, "Mixture of red and green in five columns"); fx = lambda r: 110 + 850 * r / 60; fy = lambda v: 1060 - 400 * (v - 15) / 75
for v, s_ in ((20, "red"), (52.4, "rest"), (85, "green")): d.text((100, fy(v)), s_, font=font(34), fill=DIM, anchor="rm")
d.line([110, fy(52.4), 960, fy(52.4)], fill="#777777", width=2)
for q, col in zip(cols, (ORANGE, BLUE, GREEN, "#d8d060", "#e07ad0")):
    r = np.where(np.isfinite(A[:60, q]))[0]; d.line([(fx(a + .5), fy(A[a, q])) for a in r], fill=col, width=5)
    for a in r: d.ellipse([fx(a + .5) - 6, fy(A[a, q]) - 6, fx(a + .5) + 6, fy(A[a, q]) + 6], fill=col)
for r in (1, 10, 20, 30, 40, 50, 60): d.text((fx(r - .5), 1110), str(r), font=font(34), fill=DIM, anchor="ms")
d.text((20, 1110), "Row", font=font(34), fill=DIM, anchor="ls"); save(im, "settle.png")
