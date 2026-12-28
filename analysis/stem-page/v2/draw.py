"""Three pictures for STEM's page, 1,000 pixels wide.
nice PYTHON -B analysis/stem-page/v2/draw.py WORK      from the project folder. PYTHON has numpy, scipy, matplotlib. WORK holds parts.npz, which this makes without Blender:
nice PYTHON -B analysis/blender-steps/avg.py WORK
stem-turned.png: all squares as sent, and one round with the turns undone. stem-agreement.png: how well the distances between points agree with those a number of squares later (the test of
analysis/stem-size/lead_check.py, drawn). stem-parts.png, stem-half-cube.png: the pictures of analysis/stem-page/ with fewer colours, so that they load faster."""
import sys; sys.path[:0] = ["analysis/stem-blender"]; from data import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image, ImageDraw, ImageFont; from matplotlib import font_manager
O = "analysis/stem-page/v2/"; Z = np.load(sys.argv[1] + "/parts.npz"); M = {k: Z[k].mean((0, 2)) for k in Z.files}; BG, INK, DIM = "#0c0c0c", "#f3f3f1", "#a5a5a2"; hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
mid = np.median(np.concatenate([M["half"], M["rest"]]), 0); normal = lambda k: np.linalg.svd(M[k] - M[k].mean(0), full_matrices=False)[2][2]
v = np.cross(normal("d4"), normal("d5")); v /= np.linalg.norm(v); v *= -np.sign(v[2]); p, y = np.arcsin(-v[1]), np.arctan2(v[0], -v[2]); V = np.array([[np.cos(y), 0, np.sin(y)], [np.sin(p) * np.sin(y), np.cos(p), -np.sin(p) * np.cos(y)], -v])   # discs 5 and 6 edge-on, as in ../draw.py
TINT = dict(d0="#7fd4ff", d1="#338ced", d2="#e76624", d4="#a78bfa", d5="#f06a8a", d6="#ffffff", d7="#e0b13c", d3="#2fbf8a", half="#ff9d3c", big="#ffe066", rest="#8d8d92", lump="#d0605e"); ROUNDS = ["#4ea1ff", "#ff9d3c", "#7bd88f", "#d0a0ff"]
few = lambda im, n: im.convert("RGB").quantize(256, method=Image.Quantize.MAXCOVERAGE, kmeans=2, dither=0).save(O + n + ".png", optimize=True)   # fewer colours, a smaller file
def turned():
    S = 2; W, H = 1000, 590; im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im); f = ImageFont.truetype(font_manager.findfont("Noto Sans"), 34 * S); m = corners(groups())[7:].mean(1)
    left = m, np.array([hx(c) for c in ROUNDS])[np.arange(len(m)) // R]; right = np.concatenate([M[k] for k in TINT]), np.concatenate([np.tile(hx(c), (len(M[k]), 1)) for k, c in TINT.items()])
    for i, ((X, K), t, c, reach) in enumerate(((left, "As sent, all rounds", (np.percentile(m @ V.T, 1, 0) + np.percentile(m @ V.T, 99, 0)) @ V / 2, 25), (right, "Turns undone, one round", mid + [1, 1, -1], 17.5))):
        P = (X - c) @ V.T; dp = P[:, 2]; K = K * (.35 + .65 * ((dp - np.percentile(dp, 1)) / np.ptp(np.percentile(dp, [1, 99]))).clip(0, 1))[:, None]; r = 1.1 * S; cx, cy = (250 + 500 * i) * S, 330 * S; k = 245 * S / reach
        d.text((cx, 34 * S), t, font=f, fill=INK, anchor="mm")
        for j in np.argsort(dp):
            x, y_ = cx + P[j, 0] * k, cy - P[j, 1] * k
            if abs(x - cx) < 246 * S and abs(y_ - cy) < 256 * S: d.ellipse([x - r, y_ - r, x + r, y_ + r], fill=tuple(K[j].astype(int)))
    few(im.resize((W, H), Image.LANCZOS), "stem-turned")
def agreement():
    P = raw("one-offs/stem"); n = len(P) // 6; Q = np.median(P[:6 * n].reshape(n, 6, 3), 1); g = np.random.default_rng(0); full = min(n - 3 * R, R) - 700; i, j = g.integers(700, full, (2, 200000)); D = lambda s: np.linalg.norm(Q[i + s] - Q[j + s], axis=1); a = D(0); f = lambda s: np.corrcoef(a, D(s))[0, 1]
    s = [x for x in range(20000, n - full - 1, 211) if min(abs(x - r * R) for r in (1, 2, 3)) > 1000]; v = [f(x) for x in s]; b = [f(r * R) for r in (1, 2, 3)]; print(len(s), "other distances: best %.3f, middle %.3f; one, two and three rounds:" % (max(v), np.median(v)), np.round(b, 3))
    plt.rcParams.update({"font.family": "Noto Sans", "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#555", "axes.spines.top": False, "axes.spines.right": False, "font.size": 32})
    fig, ax = plt.subplots(figsize=(1000 / 72, 620 / 72)); ax.scatter(np.array(s) / 1000, v, s=22, c="#8d8d92", lw=0); ax.scatter(R * np.arange(1, 4) / 1000, b, s=230, c="#ff9d3c", lw=0)
    for r in (1, 2, 3): ax.text(R * r / 1000, 1.05, "%.3f" % b[r - 1], ha="center", color="#ff9d3c", fontsize=34)
    ax.set_ylim(-.52, 1.2); ax.set_xlim(15, 160); ax.set_title("Agreement of the distances", fontsize=34, pad=12); ax.set_yticks([0, .5, 1]); ax.set_xticks([R * r / 1000 for r in (1, 2, 3)], ["49,032", "98,064", "147,096"]); ax.set_xlabel("Squares later"); ax.axhline(0, c="#444", lw=1, zorder=0); fig.subplots_adjust(left=.085, right=.985, top=.89, bottom=.19); fig.savefig(O + "stem-agreement.png", dpi=72); plt.close()
    few(Image.open(O + "stem-agreement.png"), "stem-agreement")
turned(); agreement()
for n in ("stem-parts", "stem-half-cube"): few(Image.open(f"analysis/stem-page/{n}.png"), n)
