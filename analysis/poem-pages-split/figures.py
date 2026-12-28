"""figures.py CACHE.npz: draws smear.png and blocks.png for the page "Extracting the poem", after example.py has saved CACHE.npz. From the project folder:
OMP_NUM_THREADS=1 nice python3 -B analysis/poem-pages-split/figures.py CACHE.npz"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle
BG, INK, DIM, FAINT, BLUE, ORANGE, GREEN = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#3a3a40", "#338ced", "#e76624", "#5fc08a"; OUT = "analysis/poem-pages-split/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK})
z = np.load(sys.argv[1]); i = int(z["i"]); H, M, S, line = z["heights"], z["marks"], z["smear"], z["line"]; x = np.arange(-9, 10)
def bars(f, y0, height, top, title, values, named, note=None, low=-14):
    f.text(.02, top, title, fontsize=27); g = f.add_axes([.02, y0, .96, height]); g.set_xlim(-9.6, 9.6); g.set_ylim(low, 226); g.set_xticks([]); g.set_yticks([]); [q.set_visible(False) for q in g.spines.values()]
    g.axhline(0, color=DIM, lw=2)
    for k, v in zip(x, values):
        c = ORANGE if k == 0 else BLUE; g.plot([k, k], [0, v], color=c, lw=17, solid_capstyle="butt")
        if k in named: g.text(k + named[k][1], max(v, 0) + 7, named[k][0], ha="center", va="bottom", fontsize=25, color=c if k == 0 else INK)
    if note: g.text(*note[:2], note[2], fontsize=25, color=DIM, va="top", linespacing=1.25)
f = plt.figure(figsize=(10, 13)); sm = 100 * S / S[100]; num = lambda v: "%.1f" % v
lone = sm[100 + x[0]:100 + x[-1] + 1]
bars(f, .715, .215, .955, "1. One character alone on the page", 2 * lone, {0: ("100%", 0), 1: ("5.6%", .75)}, (-9.4, 200, "Height at 19 places,\none for each character"))
h = H[i - 9:i + 10]; m = M[i - 9:i + 10]
bars(f, .385, .225, .645, "2. As measured, beside a symbol", h, {0: (num(h[9]), .75), -3: (num(h[6]), -.2), -1: (num(h[8]), .35)}, (-9.4, 200, "Blank = 0"))
bars(f, .06, .225, .32, "3. The same places without the smear", m, {0: (num(m[9]), .75), -3: (num(m[6]), -.2), -1: (num(m[8]), .35)}, (2.2, 200, "%.1f belongs to\nbyte %.0f, the letter i" % (m[9], np.polyval(line, m[9]))))
f.text(.02, .012, "Blue: the symbol, in three parts. Orange: the letter", fontsize=25, color=DIM)
f.savefig(OUT + "smear.png", dpi=100); plt.close(f)
# 2. blocks of 235 blanks: part of line 9, "system is w"
pieces = ["s", "ystem ", "i", "s ", "w"]; f = plt.figure(figsize=(10, 9.9)); g = f.add_axes([0, 0, 1, 1]); g.set_xlim(0, 1000); g.set_ylim(990, 0); g.axis("off"); W = 54
def cell(X, Y, c, colour): g.add_patch(Rectangle((X, Y), W - 4, 58, fc="#3b2010" if c != " " else BG, ec=ORANGE, lw=2)); space(X + W / 2 - 2, Y + 38) if c == " " else g.text(X + W / 2 - 2, Y + 29, c, ha="center", va="center", fontsize=27, color=colour)
def space(X, Y): g.plot([X - 13, X - 13, X + 13, X + 13], [Y - 9, Y, Y, Y - 9], color=INK, lw=3)
g.text(20, 45, "1. The stored string, from left to right", fontsize=27, va="center"); X, Y = 20, 90
for k, p in enumerate(pieces):
    for c in p: cell(X, Y, c, INK); X += W
    if k < 4:
        if X + 150 > 1000: X, Y = 20, Y + 84
        g.add_patch(Rectangle((X, Y), 142, 58, fc=FAINT, ec="none")); g.text(X + 71, Y + 29, "235", ha="center", va="center", fontsize=25, color=INK); X += 146
        if X + W * len(pieces[k + 1]) > 1000: X, Y = 20, Y + 84
Y += 105; g.text(20, Y, "Gray: a block of 235 blanks.        : a space of the poem", fontsize=25, color=DIM, va="center"); space(503, Y + 9)
Y += 95; g.text(20, Y, "2. The same string in rows of 236 places", fontsize=27, va="center"); Y += 45; top = Y; X = 130
g.add_patch(Rectangle((20, top), 960, 5 * 80 + 14, fc="#17171b", ec="none"))
for k, p in enumerate(pieces):
    for n, c in enumerate(p): cell(X + n * W, top + 12 + 80 * k, c, INK)
    X += W * (len(p) - 1) 
E2 = top + 5 * 80 + 60
for t, colour in (("One place further in the string: one place right.", INK), ("235 blanks and one place: one place down.", INK)): g.text(20, E2, t, fontsize=25, color=colour, va="center"); E2 += 52
f.savefig(OUT + "blocks.png", dpi=100); print("last y", E2)
