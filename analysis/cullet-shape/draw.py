"""The models for the viewer, the mesh as a file, and the figure. nice python -B analysis/cullet-shape/draw.py WORKDIR   (after calm.py)"""
import sys; sys.path[:0] = ["tools", "analysis/cullet-shape"]; import pickle, numpy as np; from render import *; from model import points, lines, save; from PIL import ImageFont
import matplotlib; TT = matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf"
W = sys.argv[1]; M = pickle.load(open(W + "/cage.pkl", "rb")); D = pickle.load(open(W + "/calm.pkl", "rb")); X, F, part, P, own = M["X"], M["F"], M["part"], D["P"], D["own"]; O = "analysis/cullet-shape/"
G = [("Open sleeve", [0], "#d9705f"), ("Closed body", [1, 2, 3], "#5fc48a"), ("20 rounded blocks", range(6, 26), "#6d9fe0"), ("Large drum of 32 sides", [28], "#a78bfa"), ("Two small drums of 32 sides", [4, 5], "#e58fc4"), ("Small six-faced block", [29], "#e6924c"), ("Three long rods", [30, 31, 32], "#e0c14a"), ("Two open boxes", [33, 34], "#5cc3cf"), ("Plate with openings", [35], "#a9c85a"), ("Two loose faces", [26, 27], "#f3f3f1")]
hexes = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]; col = np.zeros((len(F), 3)); vc = np.zeros((len(X), 3))
for _, ps, h in G: col[np.isin(part, list(ps))] = hexes(h); vc[np.isin(own, list(ps))] = hexes(h)
def shade(Q): q = Q[F]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); v = np.zeros_like(Q); [np.add.at(v, F[:, k], n) for k in range(4)]; v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-9; l = np.array([-.35, .72, .6]); return .3 + .7 * np.abs(v @ l / np.linalg.norm(l))
L = []                                       # lines of the coarse mesh, along the smooth surface: the two outer sides of every corner grid
seen = set()
for ids in M["grids"]:
    for g in ids:
        for s in ([g[:, 4]] if g.shape[1] == 5 else []) + ([g[4]] if g.shape[0] == 5 else []):
            for a, b in zip(s[:-1:2], s[2::2]):
                k = (min(a, b), max(a, b))
                if k not in seen: seen.add(k); L += [a, b]
for name, title, Q, extra in (("cullet-parts", "CULLET, its parts as sent", X, []), ("cullet-parts-smooth", "CULLET, its parts smoothed by this project", P.clip(0, 255), [lines("Coarse mesh", P[L].clip(0, 255), "#f3f3f1", hidden=True)])):
    t = vc * shade(Q)[:, None]; save(O + name + ".model.json", title, [points(n, Q[np.isin(own, list(ps))], h, tints=t[np.isin(own, list(ps))], size=.7) for n, ps, h in G] + extra)
with open(O + "cullet.obj", "w") as f:
    f.write("# CULLET: the faces sent in the video, corners joined. x y z = red green blue, 0 to 255; green is up. %d corners, %d faces. No smoothing.\n" % (len(X), len(F))); f.write("".join("v %g %g %g\n" % tuple(v) for v in X))
    for n, ps, _ in G:
        for k, p in enumerate(ps): f.write("g %s_%d\n" % (n.replace(" ", "_"), k + 1)); f.write("".join("f %d %d %d %d\n" % tuple(v + 1) for v in F[part == p]))
mid = (X.max(0) + X.min(0)) / 2; w, h = 1000, 610; ims = []
for yaw, pitch, sc in ((.55, .5, 4.1), (np.pi + .55, .45, 4.1), (0, np.pi / 2, 3.45)):
    for Q in (X, P): ims.append(view(Q, F, yaw, pitch, (w, h), sc, mid, col))
fig = Image.new("RGB", (2 * w, 3 * h + 70), (11, 11, 12)); fig.paste(sheet(ims, 2), (0, 70)); d = ImageDraw.Draw(fig); ft = ImageFont.truetype(TT, 30); fs = ImageFont.truetype(TT, 20)
d.text((30, 20), "As sent in the video", font=ft, fill=(236, 236, 234)); d.text((w + 30, 20), "Smoothed by this project", font=ft, fill=(236, 236, 234))
for i, t in enumerate(("From one side", "From the other side", "From above")): d.text((30, 70 + i * h + 14), t, font=fs, fill=(170, 170, 172))
fig.save(O + "cullet-shape.png", optimize=True)
