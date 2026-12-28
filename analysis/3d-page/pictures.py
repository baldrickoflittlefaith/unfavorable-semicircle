"""Pictures and two turnable drawings for the page on composites in 3D. From the project folder:
nice python3 -B analysis/3d-page/pictures.py
Writes thumbs/*.png, four-clouds.png, near.txt and the two .model.json files. The colours show the order of sending, purple first and yellow last, and are ours.
Every place is the mean colour of a frame as saved in viewer/composites (POINT's small picture is made by frames_and_point.py, from its faces)."""
import base64, json, sys; sys.path[:0] = ["analysis/shorter-pages", "tools"]
import matplotlib; from kit import *; import model
V, D = "viewer/composites/", "analysis/3d-page/"
rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(float); g = np.random.default_rng(0); cm = matplotlib.colormaps["plasma"]
def held(P, m, k=0): n = (len(P) - k) // m; return np.median(P[k:k + n * m].reshape(n, m, 3), 1)
def lit(P, t=25): return P[P.max(1) >= t]
def turn(b, a): u, _, vt = np.linalg.svd((b - b.mean(0)).T @ (a - a.mean(0))); s = np.diag([1, 1, np.linalg.det(u @ vt)]); return u @ s @ vt        # the turn that lays b on a, without mirroring
def seen(y, p): cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); return np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]])   # as in viewer/web/cloud.js
def cloud(P, C, view, n=60000, tints=None, dot=2, half=None):
    """one square picture, C pixels wide; at most n points, nearest drawn last and brightest"""
    X = P @ seen(*view).T; X = X - (np.percentile(X, .3, 0) + np.percentile(X, 99.7, 0)) / 2; r = half or np.percentile(np.abs(X[:, :2]).max(1), 99.6) * 1.06
    k = g.permutation(len(X))[:n]; k = k[np.argsort(X[k, 2])]; ink = np.array(cm(.12 + .85 * k / len(X)))[:, :3] * 255 if tints is None else tints[k] * .7 + 76
    ink = ink * (.55 + .45 * np.clip(X[k, 2] / r * .5 + .5, 0, 1))[:, None]; px = np.full((C, C, 3), 12, np.uint8); u, w = (C / 2 + X[k, 0] / r * C / 2).astype(int), (C / 2 - X[k, 1] / r * C / 2).astype(int); ok = (u >= 0) & (w >= 0) & (u < C - dot) & (w < C - dot)
    for a in range(dot):
        for b in range(dot): px[w[ok] + a, u[ok] + b] = ink[ok]
    return Image.fromarray(px)

br = np.concatenate([rd("series/breadth-0"), rd("series/breadth-1")]); one = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100
cu = rd("one-offs/cullet"); q = cu[:len(cu) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; fe = np.concatenate([rd(f"series/fend-{i}")[:50000] for i in range(20)])[88211:]; fe = fe[:len(fe) // 3 * 3].reshape(-1, 3, 3).mean(1)
du = np.concatenate([rd(f"series/dual-{i}") for i in range(10)])[::2]; lo = np.concatenate([held(rd(f"series/locus-{i}"), 6, 1) for i in (0, 1)]); A, B = rd("series/slim-0"), rd("series/slim-3")[5850:]; A = A[:len(B)]; sl = (A - A.mean(0) + (B - B.mean(0)) @ turn(B, A)) / 2 + A.mean(0)
go = rd("one-offs/golden")[:769 * 769].reshape(769, 769, 3)[:384, :384].reshape(-1, 3); lock = rd("one-offs/lock"); s = (-.62, .42)
thumbs = dict(breadth=(br, s), stem=(one[7:], (-.62, .42)), cullet=(q.mean(1), s), fend=(fe, (-.2, .12)), dual=(du, (3.14, 0)), locus=(lit(lo), s), root=(lit(held(rd("one-offs/root"), 6, 1)), s), slim=(sl, s), diagonal=(rd("one-offs/diagonal"), s), moth=(rd("series/moth-0")[::7], s), jalvinsach=(rd("one-offs/jalvinsach"), s), golden=(lit(go), s))
for n, (P, v) in thumbs.items(): cloud(P, 300, v, dot=3 if len(P) < 9000 else 2).quantize(64, dither=0).save(D + f"thumbs/{n}.png", optimize=True); print(n, len(P))

# a shape, the same numbers shuffled, a picture, and a shape under noise: all in their own colours
sh = np.stack([br[g.permutation(len(br)), k] for k in range(3)], 1); im, d = sheet(2 * 600); far = lambda P, k=100000: np.median(np.linalg.norm(P[g.integers(0, len(P), k)] - P[g.integers(0, len(P), k)], axis=1))
for i, (nm, what, P) in enumerate((("BREADTH", "a shape", br), ("BREADTH, shuffled", "its reds, greens, blues", sh), ("LOCK", "an ordinary picture", lit(lock)), ("SLIM 0", "a shape under noise", rd("series/slim-0")))):
    x, y = 5 + i % 2 * 500, i // 2 * 600; words(d, x, y + 40, nm, INK, 38); words(d, x, y + 80, what, DIM, 34); im.paste(cloud(P, 490, s, 90000, P), (x, y + 96)); d.rectangle([x, y + 96, x + 489, y + 585], outline="#3a3a38")
im.save(D + "four-clouds.png", optimize=True)
with open(D + "near.txt", "w") as f:
    print("Typical (middle) distance from one entry of the list to the next, as a share of that between two entries picked at random. A shuffled list gives 1.", file=f)
    for n, P in (("BREADTH", br), ("CULLET, faces", q.mean(1)), ("DUAL", du), ("SLIM 0", rd("series/slim-0")), ("BREADTH, shuffled", sh), ("LOCK, a picture", lit(lock)), ("HARVEST, a picture", rd("one-offs/harvest"))): print(f"  {n:22s} {np.median(np.linalg.norm(np.diff(P, axis=0), axis=1)):6.2f} of {far(P):6.2f} levels = {np.median(np.linalg.norm(np.diff(P, axis=0), axis=1)) / far(P):.3f}", file=f)
print(open(D + "near.txt").read())

# the large drum of CULLET: its corners as points, its first 64 faces, and all of its faces
def part(f): p = next(p for p in json.load(open(f"analysis/shape-tools/{f}.model.json"))["parts"] if p["name"].startswith("Large drum")); b = lambda k, t: np.frombuffer(base64.b64decode(p[k]), t); return b("points", "<u2").reshape(-1, 3) / 257, b("faces", "<u2").reshape(-1, 4), b("number", "<u4")
P0, F, N = part("cullet-surface"); P1, F1, _ = part("cullet-surface-smooth"); a = q[N[0]:N[0] + len(N)]; assert np.abs(P0[F] - a).max() < 3; c = (P0.max(0) + P0.min(0)) / 2; z = 225 / np.ptp(P0, 0).max(); T = lambda X: (X - c) * z + 127.5
L = np.concatenate([np.stack([a[i], np.roll(a[i], -1, 0)], 1).reshape(-1, 3) for i in range(64)])
model.save(D + "cullet-drum.model.json", "One part of CULLET, from points to faces", [model.points("Corners as points", T(a.reshape(-1, 3)), "#e8d9ff", size=.8), model.lines("First 64 faces, joined", T(L), "#ff8a3d"), model.faces("All faces, as sent", T(P0), F, "#a78bfa", number=N, hidden=True), model.faces("Smoothed", T(P1).clip(0, 255), F1, "#a78bfa", number=N, hidden=True)])

# STEM: two rounds as sent, the second turned back, and the average of three
R = 49032; Q = rd("one-offs/stem"); m = Q[:len(Q) // 6 * 6].reshape(-1, 6, 3).mean(1); r = [m[i * R + 7:(i + 1) * R] for i in range(3)]; back = [r[0]] + [(X - X.mean(0)) @ turn(X, r[0]) + r[0].mean(0) for X in r[1:]]
for i, X in enumerate(back[1:]): t = turn(r[i + 1], r[0]); print("round", i + 2, "turned by %.1f degrees; typical miss %.2f levels, before turning back %.2f" % (np.degrees(np.arccos((np.trace(t) - 1) / 2)), np.median(np.linalg.norm(X - r[0], axis=1)), np.median(np.linalg.norm(r[i + 1] - r[0], axis=1))))
c = np.median(r[0], 0); U = lambda X: ((X - c) * 5.2 + 127.5).clip(0, 255); k = np.sort(g.permutation(R - 7)[:9000]); mean = np.mean(back, 0); hx = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]; tint = np.full((R, 3), 125.)
for (a0, b0), h in zip(((11225, 13401), (13401, 15577), (15577, 17023), (17023, 19199), (19199, 21375), (23551, 25727)), ("#338ced", "#e76624", "#2fbf8a", "#a78bfa", "#f06a8a", "#e0b13c")): tint[a0:b0] = hx(h)
w = np.sort(g.permutation(R - 7)[:26000])
model.save(D + "stem-turned-back.model.json", "STEM, its rounds as sent and turned back", [model.points("Round 1, as sent", U(r[0][k]), "#ff8a3d", size=1.3), model.points("Round 2, as sent", U(r[1][k]), "#5aa9ff", size=1.3), model.points("Round 2, turned back", U(back[1][k]), "#5aa9ff", size=1.3, hidden=True), model.points("Average of three rounds", U(mean[w]), tints=tint[7:][w], size=1.2, hidden=True)])
