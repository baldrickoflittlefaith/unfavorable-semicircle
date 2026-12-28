"""STEM's page: the parts as one model for the 3D viewer (stem-parts.model.json) and four drawings, 1,000 pixels wide.
nice PYTHON -B analysis/stem-page/draw.py WORK      from the project folder. Then viewer/clouds.py and wiki/build.py
WORK holds parts.npz (avg.py), gain.npz (gain.py) and cubes.npz (cube_version.py) of analysis/blender-steps/run.sh, and model8.npy and ball8.npy of analysis/stem-ball/run.sh."""
import sys; sys.path[:0] = ["tools", "analysis/stem-blender"]; from data import *; from model import points, lines, faces, loop, save
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image, ImageDraw, ImageFont; from matplotlib import font_manager
W = sys.argv[1] + "/"; O = "analysis/stem-page/"; Z = np.load(W + "parts.npz"); M = {k: Z[k].mean((0, 2)) for k in Z.files}; C4 = {k: Z[k].mean(0) for k in Z.files}
BG, INK, DIM = "#0c0c0c", "#f3f3f1", "#a5a5a2"; font = lambda n: ImageFont.truetype(font_manager.findfont("Noto Sans"), n); hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
mid = np.median(np.concatenate([M["half"], M["rest"]]), 0); big7 = corners(groups())[:7]; print("middle of the ball", mid.round(1))
ROUND = dict(d0="#7fd4ff", d1="#338ced", d2="#e76624", d4="#a78bfa", d5="#f06a8a", d6="#ffffff", d7="#e0b13c"); GREEN, ORANGE, YELLOW, GREY, RED = "#2fbf8a", "#ff9d3c", "#ffe066", "#8d8d92", "#d0605e"

def view():
    U = lambda X: ((X - mid) * 6 + 127.5).clip(0, 255); A = lambda X: X - mid + 127.5; rd = np.concatenate([M[k] for k in ROUND]); tint = np.concatenate([np.tile(hx(h), (len(M[k]), 1)) for k, h in ROUND.items()]); B = C4["big"].reshape(-1, 3)
    save(O + "stem-parts.model.json", "STEM, its parts", [points("Seven round discs", U(rd), tints=tint), points("Disc 4", U(M["d3"]), GREEN), points("Half cube", U(M["half"]), ORANGE, size=1.2), faces("Five rings, 160 faces", U(B), np.arange(640).reshape(-1, 4), YELLOW, hidden=True),
        points("Rest of the ball", U(M["rest"]), GREY, size=.7), points("Lump", U(M["lump"]), RED, size=.8), lines("Seven large squares, 6 times smaller", np.concatenate([loop(A(q)) for q in big7]), INK, hidden=True)], labels=[(A(big7[3])[k], str(k + 1), 6) for k in range(4)], box=False)

normal = lambda k: np.linalg.svd(M[k] - M[k].mean(0), full_matrices=False)[2][2]
def side():      # along the line where discs 5 and 6 cross, so that both are seen edge-on: turn and tilt for the viewer, and the picture's right, up and near
    v = np.cross(normal("d4"), normal("d5")); v /= np.linalg.norm(v); v *= -np.sign(v[2]); p = np.arcsin(-v[1]); y = np.arctan2(v[0], -v[2]); print("discs 5 and 6 edge-on: turn %.3f, tilt %.3f" % (y, p)); return np.array([[np.cos(y), 0, np.sin(y)], [np.sin(p) * np.sin(y), np.cos(p), -np.sin(p) * np.cos(y)], -v])
def row():
    S = 2; Wd, H = 1000, 800; im = Image.new("RGB", (Wd * S, H * S), BG); d = ImageDraw.Draw(im); R = side(); reach = 16.5
    rd = [(M[k], h) for k, h in ROUND.items()]; ball = [(M["half"], ORANGE), (M["rest"], GREY), (M["big"], YELLOW)]
    cells = [("Round discs", "15,232", 1, rd), ("Disc 4", "1,446", 1, [(M["d3"], GREEN)]), ("Half cube", "3,328", 3, [(M["half"], ORANGE)]), ("Five rings", "160", 3, None), ("Rest of ball", "19,824", 3, [(M["rest"], GREY)]), ("Lump", "9,042", 3, [(M["lump"], RED)]), ("Large squares", "7", 0, None), ("Together", "49,032", 1, ball + [(M["lump"], RED), (M["d3"], GREEN)] + rd)]
    for i, (t, n, z, L) in enumerate(cells):
        cx, cy = (i % 4 * 250 + 125) * S, (i // 4 * 400 + 262) * S; half = 118 * S; f = half / reach * z if z else half / 135; c = mid if t in ("Round discs", "Together") else np.median(big7.reshape(-1, 3), 0) if z == 0 else np.median(M["big"] if L is None else L[0][0], 0); to = lambda X: ((X - c) @ R.T)
        if t in ("Round discs", "Together"): c = mid + [1, 1, -1]
        d.text((cx, cy - half - 82 * S), t, font=font(35 * S), fill=INK, anchor="mm"); d.text((cx, cy - half - 42 * S), n + (", ×%d" % z if z > 1 else ""), font=font(31 * S), fill=DIM, anchor="mm")
        if L is None:
            for q, h in ([(q, YELLOW) for q in C4["big"]] if z else [(q, INK) for q in big7]): p = to(q); xy = [(cx + a * f, cy - b * f) for a, b, _ in np.r_[p, p[:1]]]; d.line(xy, fill=h, width=S if z else 2 * S)
            continue
        P = np.concatenate([to(X) for X, _ in L]); K = np.concatenate([np.tile(hx(h), (len(X), 1)) for X, h in L]); dp = P[:, 2]; K = K * (.35 + .65 * ((dp - dp.min()) / np.ptp(dp)))[:, None]; r = (1.1 if z == 1 else 1.6) * S * (.8 if len(P) > 12000 else 1)
        for j in np.argsort(dp): x, y = cx + P[j, 0] * f, cy - P[j, 1] * f; d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(K[j].astype(int)))
    im.resize((Wd, H), Image.LANCZOS).save(O + "stem-parts.png", optimize=True)

plt.rcParams.update({"font.family": "Noto Sans", "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": "#555", "axes.spines.top": False, "axes.spines.right": False, "font.size": 24})   # 72 dots an inch: sizes are pixels
def cube():
    A = np.load(W + "model8.npy").mean(1).reshape(8, 416, 3); X = np.load(W + "ball8.npy").mean((0, 2)).reshape(8, 416, 3); P = A[0]; ax = P[128:192].mean(0) - P[320:384].mean(0); ax /= np.linalg.norm(ax); e = np.cross(ax, [0, 0, 1]); e /= np.linalg.norm(e); c = A.mean((0, 1)); T = np.c_[e, ax]
    f, a = plt.subplots(2, 4, figsize=(1000 / 72, 740 / 72), sharex=True, sharey=True)
    for j, (n, ks) in enumerate((("1", [0]), ("2, 3 and 5", [1, 2, 4]), ("4, 6 and 7", [3, 5, 6]), ("8", [7]))):
        for i, D in enumerate((A, X)): q = (D[ks].mean(0) - c) @ T; a[i, j].plot(*q.T, c="#666", lw=.4, zorder=1); a[i, j].scatter(*q.T, c=np.arange(416), cmap="viridis", vmin=-60, vmax=416, s=15, lw=0, zorder=2); a[i, j].set_aspect("equal"); a[i, j].axis("off")
        f.text(.125 + .25 * j, .895, n, ha="center", va="center", fontsize=34, color=INK)
    f.text(.5, .97, "Blocks of 416 faces, calculated in Blender", ha="center", va="center", fontsize=34); f.text(.5, .455, "The same blocks in STEM, averaged", ha="center", va="center", fontsize=34); plt.subplots_adjust(left=.005, right=.995, top=.87, bottom=.0, wspace=.02, hspace=.18); f.savefig(O + "stem-half-cube.png", dpi=72); plt.close()

def version():
    C = np.load(W + "cubes.npz"); a = M["half"][:192] - M["half"][:192].mean(0); f, ax = plt.subplots(1, 3, figsize=(1000 / 72, 400 / 72)); four = lambda x: x.reshape(48, 4, -1).mean(1)
    def lay(k): b = C[k].mean(1)[:192]; b = b - b.mean(0); u, s, v = np.linalg.svd(b.T @ a); g = np.array([1, 1, np.sign(np.linalg.det(u @ v))]); return b, u * g @ v, (s * g).sum() / (b ** 2).sum()
    b, R, s = lay("2.78|z-")
    for A, x, t in ((ax[0], a @ R.T, "STEM"), (ax[1], b * s, "2.78 and later"), (ax[2], lay("2.77|z-")[0] * s, "2.74 to 2.77a")): x = four(x); A.plot(x[:, 0], x[:, 1], c="#777", lw=1, zorder=0); A.scatter(x[:, 0], x[:, 1], c=np.arange(48), s=150, cmap="viridis"); A.set_aspect("equal"); A.set_title(t, fontsize=34, pad=8); A.set_xlim(-2.9, 2.9); A.set_ylim(-2.9, 2.9); A.axis("off")
    plt.subplots_adjust(left=.0, right=1, top=.86, bottom=.0, wspace=.0); f.savefig(O + "stem-cube-version.png", dpi=72); plt.close()

def remesh():
    F = np.load(W + "gain.npz"); m = (M["rest"] - F["restc"]) @ F["restR"]; t = m[17084:]; BL, OR, GN = "#4ea1ff", "#ff9d3c", "#7bd88f"; f, ax = plt.subplots(2, 1, figsize=(1000 / 72, 1180 / 72), gridspec_kw=dict(height_ratios=(1.15, 1)))
    print("squares on the three cuts, root mean square distance from the own plane:", [float(np.sqrt((t[a:b, k] ** 2).mean()).round(2)) for k, (a, b) in enumerate(((0, 350), (350, 1625), (1625, 2733)))], "from the others:", [[float(np.sqrt((t[a:b, j] ** 2).mean()).round(2)) for j in range(3) if j != k] for k, (a, b) in enumerate(((0, 350), (350, 1625), (1625, 2733)))])
    for k, c in enumerate((BL, OR, GN)): ax[0].plot(np.convolve(t[:, k], np.ones(15) / 15, "same") - 5.2 * k, c=c, lw=2); ax[0].axhline(-5.2 * k, c="#666", lw=1, zorder=0); ax[0].text(-60, -5.2 * k, "Plane %d" % (k + 1), ha="right", va="center", color=c, fontsize=34)
    for x in (350, 1625): ax[0].axvline(x, c=DIM, lw=1.5, ls="--")
    for x, s in ((175, "350"), (987, "1,275"), (2180, "1,108 squares")): ax[0].text(x, 3.7, s, ha="center", va="center", fontsize=34)
    ax[0].set_xlim(0, 2733); ax[0].set_ylim(-13.2, 4.6); ax[0].axis("off"); ax[0].set_title("Distance from each of the three planes", fontsize=36, pad=12)
    lab = ["STEM's\nball", "Control,\nstretched", "Control,\nunstretched", "Smooth\npath"]; a = [.89, .94, 1.18, .56]; b = [.64, .53, 1.18]; x = np.arange(4)
    ax[1].bar(x[:3] - .2, a[:3], .38, color=BL); ax[1].bar(3, a[3], .38, color=DIM); ax[1].bar(x[:3] + .2, b, .38, color=OR); [ax[1].text(i - .2 * (i < 3), a[i] + .03, "%.2f" % a[i], ha="center", fontsize=32) for i in x]; [ax[1].text(i + .2, b[i] + .03, "%.2f" % b[i], ha="center", fontsize=32) for i in range(3)]
    ax[1].set_xticks(x, lab, fontsize=32); ax[1].tick_params(length=0); ax[1].set_yticks([]); ax[1].spines["left"].set_visible(False); ax[1].set_ylim(0, 1.6); ax[1].set_title("Score of the order: unequal boxes, equal boxes", fontsize=36, pad=12)
    ax[1].text(-.42, 1.43, "Blue: unequal", color=BL, fontsize=32, va="center"); ax[1].text(.75, 1.43, "Orange: equal", color=OR, fontsize=32, va="center"); plt.subplots_adjust(left=.03, right=.985, top=.95, bottom=.085, hspace=.2); ax[0].set_position([.16, .56, .825, .385]); f.savefig(O + "stem-ball-remesh.png", dpi=72); plt.close()
view(); row(); cube(); version(); remesh()
