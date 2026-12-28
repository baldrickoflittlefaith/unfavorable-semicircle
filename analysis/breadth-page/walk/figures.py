"""Drawings for the page BREADTH, from the raw colours. From the project folder: nice PYTHON -B analysis/breadth-page/walk/figures.py WORK [NAME...]
WORK holds bm/align.npz and bm/rule.npz (analysis/breadth-mixed/run.sh) and breadth-slice.pgm (breadth_shape.py). face.png, order.png, hue.png, hidden.png, red.png, rows.png, slice.png"""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/breadth-mixed", "analysis/breadth-point"]
import numpy as np, kit; from kit import *; kit.O = "analysis/breadth-page/walk/"
W = sys.argv[1]; NAMES = sys.argv[2:]; rgb = lambda v: np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(float); dots = lambda p: " · ".join(f"{x:.0f}" for x in p)

def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a)

def face():
    P = rgb(1); n = np.arange(len(P)); e = (102 * n + 414) // 90; s = np.flatnonzero(e[:-5] % 6 == 0); s = s[e[s + 5] == e[s] + 5]; A = np.stack([P[s + i] for i in range(6)], 1); ok = (A[:, 2] == A[:, 3]).all(1); s, A = s[ok], A[ok]; C = A[:, [0, 1, 2, 4]]; back = np.abs(A[:, 5] - A[:, 0]).max(1); s, C, A = s[back == 0], C[back == 0], A[back == 0]
    side = np.linalg.norm(np.roll(C, -1, 1) - C, axis=2); d1, d2 = C[:, 2] - C[:, 0], C[:, 3] - C[:, 1]; area = np.linalg.norm(np.cross(d1, d2), axis=1) / 2; k = np.argmax(np.where((side.min(1) > 9) & (side.max(1) < 22), area, 0)); s, C, A = s[k], C[k], A[k]; print("face: BREADTH 1, frames", s, "to", s + 5, "at %.1f s" % (s / 30), A.tolist())
    ar = np.abs(np.cross(C[2] - C[0], C[3] - C[1])); u, v = [(1, 2), (0, 2), (0, 1)][ar.argmax()]; name = ("red", "green", "blue"); im, d = sheet(1040); words(d, 20, 44, "Six frames in a row", INK, 38); words(d, 980, 44, "red · green · blue", DIM, 32, "rs")
    for i in range(6): x, y = 20 + i % 3 * 322, 66 + i // 3 * 195; d.rectangle([x, y, x + 306, y + 80], fill=tuple(int(q) for q in A[i])); words(d, x + 153, y + 104, dots(A[i]), DIM, 34, "mm"); words(d, x + 153, y + 148, f"corner {'123341'[i]}", ORANGE if i < 3 else BLUE, 36, "mm")
    c = (C.min(0) + C.max(0)) / 2; r = 16; S = 540 / 2 / r; X0, Y0 = 500, 750; at = lambda p: (X0 + (p[u] - c[u]) * S, Y0 - (p[v] - c[v]) * S); q = [at(p) for p in C]; L, R, T, B = X0 - 270, X0 + 270, Y0 - 270, Y0 + 270
    for g in range(0, 256, 5):
        X, Y = X0 + (g - c[u]) * S, Y0 - (g - c[v]) * S
        if L <= X <= R: d.line([X, T, X, B], fill="#2c2c30", width=2)
        if T <= Y <= B: d.line([L, Y, R, Y], fill="#2c2c30", width=2)
    d.polygon([q[0], q[1], q[2]], fill="#3a2718"); d.polygon([q[2], q[3], q[0]], fill="#17293d"); d.line([q[0], q[1], q[2], q[0]], fill=ORANGE, width=5); d.line([q[2], q[3], q[0]], fill=BLUE, width=5)
    for i, (x, y) in enumerate(q): d.ellipse([x - 27, y - 27, x + 27, y + 27], fill=INK); d.text((x, y), str(i + 1), font=font(38), fill=BG, anchor="mm")
    words(d, 20, T + 40, f"Up: {name[v]}", DIM, 34); words(d, 785, B - 8, f"Across: {name[u]}", DIM, 30); save(im, "face.png")

def order():
    import re; R = [(tuple(map(int, m[:3])), int(m[3]), float(m[4])) for m in re.findall(r"seeds (\d) (\d) (\d), extra corner +(-?\d+) +edges \d+ +in order +([\d.]+)%", open("analysis/breadth-steps/lead_seeds.txt").read())]; best = (1, 2, 4); im, d = sheet(600); X = lambda v: 40 + v * 9.1
    rows = [("Seeds 1, 2 and 4", [v for t, c, v in R if t == best and c == 113], GREEN)] + [(f"Another seed in step {n}", [v for t, c, v in R if c == 113 and t[i] != best[i]], ORANGE) for i, n in enumerate((2, 6, 7))]; rows += [("Seeds 1, 2 and 4, without the extra corner", [v for t, c, v in R if t == best and c == -1], ORANGE)]
    for g in range(0, 101, 25): d.line([X(g), 10, X(g), 470], fill="#2c2c30", width=2); words(d, min(X(g), 950), 500, f"{g}%", DIM, 34, "mm")
    for i, (t, v, c) in enumerate(rows): y = 20 + 90 * i; print(t, v); words(d, X(0) + 8, y + 28, t, INK, 34); [d.ellipse([X(q) - 13, y + 43, X(q) + 13, y + 69], fill=c, outline=BG, width=2) for q in v]
    words(d, 40, 578, "Share of BREADTH's edges in the calculated order", DIM, 34); save(im, "order.png")

def hue():
    keep = sys.argv; sys.argv = [keep[0], "."]; from holds import table; sys.argv = keep; fr, O, Q, *_ = table(W + "/bm"); H = np.load(W + "/bm/rule.npz")["H"]; r = np.ptp(Q, axis=1); mid = np.sort(Q, 1)[:, 1]; miss = np.abs(np.sort(O, 1)[:, [0, 2]] - np.sort(Q, 1)[:, [0, 2]]).max(1); im, d = sheet(690)
    for x, t in ((20, "Corner"), (360, "New hue"), (640, "As sent")): words(d, x, 46, t, INK, 38)
    for i, (h, n, c) in enumerate(((0, "red", "#e13c37"), (3, "cyan", "#46c8d7"), (2, "green", "#3cb950"), (6, "none", "#969696"))):
        fair = np.where((H == h) & (miss < 2) & (np.minimum(mid - Q.min(1), Q.max(1) - mid) > 25), r, 0); k = np.flatnonzero(fair > .85 * fair.max())[i]; y = 70 + i * 155; print(n, "frame", fr[k], Q[k].round(1), O[k])
        d.rectangle([20, y, 310, y + 90], fill=tuple(int(v) for v in Q[k].round())); d.ellipse([400, y + 5, 480, y + 85], fill=c); d.rectangle([640, y, 930, y + 90], fill=tuple(int(v) for v in O[k])); words(d, 165, y + 120, dots(Q[k].round()), DIM, 36, "mm"); words(d, 500, y + 58, n, INK, 36); words(d, 785, y + 120, dots(O[k]), DIM, 36, "mm")
    save(im, "hue.png")

C7 = np.array([[225, 60, 55], [225, 205, 60], [60, 185, 80], [70, 200, 215], [75, 105, 235], [205, 80, 205], [150, 150, 150], [12, 12, 12]], np.uint8)
def halves(a, n, title, notes):
    im, d = sheet(90 + 2 * 290 + 50 * len(notes) + 20); words(d, 10, 44, title, INK, 36)
    for i in range(2): put(im, a[:, 512 * i:512 * i + 512], 0, 105 + 295 * i, 1000, 250); words(d, 10, 98 + 295 * i, ("Left half", "Right half")[i], DIM, 30)
    for i, line in enumerate(notes):
        x = 10
        for t, c in line: d.rectangle([x, 668 + 50 * i, x + 30, 698 + 50 * i], fill=c); words(d, x + 40, 695 + 50 * i, t, INK, 32); x += 60 + d.textlength(t, font=font(32))
    save(im, n)
def hidden():
    H = np.load("analysis/breadth-hidden/source-hues.npz")["H"].astype(int); print("read", (H >= 0).mean(), "unchanged", (H == 6).mean()); halves(C7[H], "hidden.png", "Hues of the second picture, 1,024 × 128 pixels", [[("the hue itself", "#46c8d7"), ("color left unchanged", "#969696"), ("not read", "#333333")]])
def red():
    L = np.load("analysis/breadth-dither/red-levels.npy"); print("labels", np.bincount(L.ravel()) / L.size); halves(np.array([[38, 84, 124], [70, 70, 70], [240, 160, 90]], np.uint8)[L], "red.png", "Red in the second picture", [[("0", "#26547c"), ("about 1 of 255", "#f0a05a"), ("not known", "#464646")]])
def rows():      # the two smoothed pictures of analysis/breadth-hidden, one above the other
    im, d = sheet(760)
    for i, w in enumerate((1376, 1300)): h = 293088 // w * 2; im.paste(Image.open(f"analysis/breadth-hidden/first-look-{w}.png").convert("RGB").crop((0, 0, w, h)).resize((1000, 310), Image.LANCZOS), (0, 60 + 380 * i)); words(d, 10, 44 + 380 * i, f"{w:,} entries in a row", INK, 36)
    save(im, "rows.png")
def cut(): im = Image.open(W + "/breadth-slice.pgm").crop((45, 153, 615, 723)).resize((1000, 1000), Image.NEAREST).point(lambda v: v or 12); save(im, "slice.png")
for f in (face, order, hue, hidden, red, rows, cut):
    if not NAMES or f.__name__ in NAMES: f()
