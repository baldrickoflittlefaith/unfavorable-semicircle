"""Turnable views for the wiki pages that showed 3D things as flat pictures. Then run viewer/clouds.py and wiki/build.py.
nice python3 -B analysis/turnable/models.py [NAME...]      from the project folder; names as in ALL below, all if none is given
Every shape is thinned evenly (at random) where it has too many points. The light and shade are ours; so are the colours, except where a part says "own"."""
import sys, io, contextlib, tempfile, numpy as np; sys.path[:0] = ["tools", "analysis/shape-views", "analysis/point-order"]
from model import *; from scipy.spatial import cKDTree
O = "analysis/turnable/"; V = "viewer/composites/"; rng = np.random.default_rng(0)
rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(float); different = lambda P: np.unique(P, axis=0)
hexes = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); thin = lambda n, k: np.sort(rng.permutation(n)[:k])
own = lambda P: P * .8 + 51      # a point's own colour, lightened so that dark ones show on the dark ground
def shade(P, light, k=14):
    """brightness of each point: the flat direction of its nearest neighbours, against the light. Both sides of a sheet are lit alike"""
    N = P[cKDTree(P).query(P, k)[1]]; N = N - N.mean(1, keepdims=True); n = np.linalg.eigh(np.einsum("nki,nkj->nij", N, N))[1][:, :, 0]; L = np.array(light, float); return .28 + .8 * np.abs(n @ (L / np.linalg.norm(L))) ** 1.3

def dual_parts():
    """the 18 pieces of analysis/dual-raw/pieces.py: a point belongs to the piece in whose outline it lies, from the piece's front to its back; if the back is hidden, down to 8 levels below the front"""
    sys.path.insert(0, "analysis/dual-raw"); keep = sys.argv; tmp = tempfile.mkdtemp(); sys.argv = ["pieces.py", "raw", tmp]; space = {"__name__": "pieces"}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("analysis/dual-raw/pieces.py").read(), "pieces.py", "exec"), space)
    sys.argv = keep; P, W, rows, cx, cy = (space[k] for k in ("U", "V", "rows", "cx", "cy")); P = P.astype(float); left = np.ones(len(P), bool); parts = []; sh = shade(P, (.5, .65, -.6))
    COL = [(30, ("#e2604f", "#e98a5c", "#d64a6a", "#ee7f7a", "#c9584a")), (48, ("#ecd2a8", "#d9b98a", "#f2e2c4")), (75, ("#cdb748", "#a9a03a", "#e0cf6a", "#b7c257", "#d9a93c")), (999, ("#6f9fd0", "#5bb4c4", "#8fb0e6", "#7d8fd8"))]; used = {}
    for r in sorted(rows, key=lambda r: r[3]):
        inside = W[r[0]][cy, cx] & left & (P[:, 2] >= r[2] - 6) & (P[:, 2] <= (r[7] + 4 if r[10] == "yes" else r[4] + 8)); left &= ~inside; i = next(j for j, (top, _) in enumerate(COL) if r[3] < top); c = COL[i][1]; c = c[used.setdefault(i, 0) % len(c)]; used[i] += 1
        w = np.flatnonzero(inside); print("  %-24s front %3d, points %d" % (r[0], r[3], len(w))); w = w[thin(len(w), max(700, int(len(w) * (.85 if r[0] == "face" else .3))))]; parts.append(points("Piece %d" % (len(parts) + 1), P[w], tints=hexes(c) * sh[w][:, None], size=1.5))
    w = np.flatnonzero(left); print("  the rest", len(w)); w = w[thin(len(w), 30000)]; parts.append(points("Sides and backs", P[w], tints=hexes("#9a9aa0") * sh[w][:, None], size=1.1, hidden=True))
    save(O + "dual-parts.model.json", "DUAL, its 18 pieces", parts, box=False)

def dual_order():
    from faces import load, frame, orient, CUBE, WAY
    c, s = CUBE["dual"]; U = orient((load("dual") @ frame("dual").T - (np.array(c) - s / 2)) / s, *WAY["dual"]).clip(0, .99999); n = len(U); t0 = 585900; t = np.arange(n); b = (U >= .5) @ np.array([4, 2, 1]); X = U * 215 + 20
    ramp = np.array([hexes(h) for h in ("#8f5ad6", "#6a78e0", "#3f97dc", "#2fb5b5", "#37bf7a", "#8fc93f", "#d9c132", "#f0952e")]); col = np.stack([np.interp(t / t0, np.linspace(0, 1, 8), ramp[:, i]) for i in range(3)], 1)
    P = different(X); print("  points", n, "different places", len(P), "| the last", n - t0, "within 1.5 levels of a middle cut: %.2f, the others %.2f" % tuple((np.abs(U[w] - .5).min(1) * s < 1.5).mean() for w in (t >= t0, t < t0)))
    e = np.linspace(20, 235, 3); L = np.array([np.insert([x, y], a, z) for a in range(3) for x in e for y in e for z in (20, 235)]); parts = []
    for k in range(8): w = np.flatnonzero((b == k) & (t < t0)); w = w[thin(len(w), int(len(w) * .115))]; parts.append(points(f"Box {k + 1}", X[w], tints=col[w] * shade(X[w], (.5, .65, .6))[:, None], size=1.5))
    save(O + "dual-order.model.json", "DUAL, the order of its points", parts + [points("The last 1%", X[t0:], "#ffffff", size=1.8, hidden=True), lines("The cuts", L, "#8d8d92")], box=False)

def breadth():
    P = np.concatenate([rd(f"series/breadth-{i}") for i in (0, 1)]); first = P[:3000]; m = np.median(P, 0); Q = different(P); r = np.linalg.norm(Q - m, axis=1); d = np.abs(np.stack([Q[:, 0] - Q[:, 1], Q[:, 1] - Q[:, 2], Q[:, 0] - Q[:, 2]], 1) - (m[[0, 1, 0]] - m[[1, 2, 2]])) / 2 ** .5; near = d.min(1); which = d.argmin(1); disc = (near < 2) & (r > 32)
    print("  centre", m, "frames", len(P), "different", len(Q)); parts = []; mid = lambda X: X - m + 127.5
    for name, a, b, c, k, size in (("Inner ball", 0, 32, "#e76624", 14000, 1.3), ("Middle ball", 32, 68, "#e0b13c", 18000, 1.3), ("Outer ball", 68, 95, "#338ced", 26000, 1.3)): w = np.flatnonzero((r >= a) & (r < b) & ~disc); print("  ", name, len(w)); w = w[thin(len(w), k)]; X = mid(Q[w]); parts.append(points(name, X, tints=hexes(c) * (.45 + .55 * ((X - 127.5) @ np.array([-.45, .65, .6]) / np.linalg.norm(X - 127.5, axis=1).clip(1) * .5 + .5))[:, None], size=size))
    for i, (name, c) in enumerate((("Disc, red = green", "#2fbf8a"), ("Disc, green = blue", "#a78bfa"), ("Disc, red = blue", "#f06a8a"))): w = np.flatnonzero(disc & (which == i)); print("  ", name, len(w)); parts.append(points(name, mid(Q[w]), c, size=1.7))
    save(O + "breadth-parts.model.json", "BREADTH, its balls and discs", parts + [points("First 3,000 frames", mid(first), "#ffffff", size=2.2, hidden=True)])

def fend():
    P = np.load("analysis/ramps/work/fend.npy")[29404:]; P = P[P.max(1) > 6]; P = different(P.round(2)); X = np.stack([P[:, 0], 255 - P[:, 1], 255 - P[:, 2]], 1); X = (X - (X.min(0) + X.max(0)) / 2 + 127.5).clip(0, 255); b = P[:, 2]; sh = shade(X, (-.45, .65, .6)); parts = []
    for name, w, c, k in (("Dark shape", b < 90, "#e76624", 26000), ("Its sides", (b >= 90) & (b < 137), "#e0b13c", 24000), ("Flat plate", b >= 137, "#338ced", 30000)): w = np.flatnonzero(w); print("  ", name, len(w)); w = w[thin(len(w), k)]; parts.append(points(name, X[w], tints=hexes(c) * sh[w][:, None], size=1.5))
    save(O + "fend-parts.model.json", "FEND after its first three charts, as a solid", parts, box=False)

def hull():
    from shapes import hull_points, hull; B, t = hull(); P = hull_points(); f = P[:, 2] / 256 * len(B); print("  frames", len(B), "light is brighter than", t, "| skin points", len(P)); top = np.array([50 - np.flatnonzero(b.any(1)).min() if b.any() else 0 for b in B]); print("  height of each frame's light part, every 10 frames:", top[::10].tolist(), "| first frame above 5:", np.flatnonzero(top > 5)[0] + 1, "| first at the full 50:", np.flatnonzero(top == 50)[0] + 1)
    P = P[(P >= 0).all(1)]; w = thin(len(P), 78000); X = P[w] * 255 / 256; X[:, 2] = 255 - X[:, 2]; X = X.clip(0, 255); f = P[w, 2] / 256 * len(B); sh = shade(X, (-.45, .65, .6)); parts = []
    for name, a, b, c in (("Frames 1 to 350", 0, 350, "#338ced"), ("Frames 351 to 490", 350, 490, "#2fbf8a"), ("Frames 491 to 609", 490, 610, "#e0b13c")): k = (f >= a) & (f < b); parts.append(points(name, X[k], tints=hexes(c) * sh[k][:, None], size=1.6))
    save(O + "hull-parts.model.json", "HULL, its frames stacked", parts)

def golden():
    from shapes import panel; parts = []
    for i, (name, box) in enumerate((("Top left", (0, 384, 0, 384)), ("Top right", (384, 769, 0, 384)), ("Bottom left", (0, 384, 384, 673)), ("Bottom right", (384, 769, 384, 673)), ("Bottom strip", (0, 769, 673, 769)))): P = different(panel("golden", 769, *box)); print("  ", name, "different colours", len(P)); P = P[thin(len(P), 22000)]; parts.append(points(name, P, tints=own(P), size=1.6 if len(P) > 6000 else 2.6, hidden=i > 0))
    save(O + "golden-panels.model.json", "GOLDEN, one panel at a time", parts)

def harvest():
    A = rd("one-offs/harvest"); A = A[:len(A) // 750 * 750].reshape(-1, 750, 3); P = different(A[1:284, 401:750].reshape(-1, 3)); lit = P[P.max(1) > 20]; print("  corner: different colours", len(P), "lit", len(lit), "| least red among them", lit[:, 0].min(), "| green and blue differ by at most", np.abs(lit[:, 1] - lit[:, 2]).max()); M = np.ones(A.shape[:2], bool); M[1:284, 401:750] = False; R = different(A[M]); print("   rest", len(R)); R = R[thin(len(R), 45000)]
    save(O + "harvest-corner.model.json", "HARVEST, its top right corner", [points("Top right corner", P, tints=own(P), size=3.2), points("The rest of the picture", R, tints=own(R), size=1.2, hidden=True)])

def newing():
    from PIL import Image; D = "analysis/sn-bars/pictures/"; pic = lambda f: np.asarray(Image.open(D + f).convert("RGB")).reshape(-1, 3).astype(float); parts = []
    for n, unknown in (("rate", (255, 0, 255)), ("belt", (255, 0, 255)), ("brother", (0, 0, 0))):
        E = pic(n + "-colour-exact-only.png"); k = (E != unknown).any(1); F = pic(n + "-colour-filled.png"); print("  ", n, "certain", k.sum(), "of", len(k))
        for word, P in (("certain", E[k]), ("with estimates", F)): U = different(P); a = len(U); U = U[thin(len(U), 25000)]; print("     ", word, a, "different"); parts.append(points(f"⊕{n.upper()}, {word}", U, tints=own(U), size=2.4 if len(U) > 3000 else 4, hidden=not (n == "rate")))
    save(O + "newing-colours.model.json", "The colours of ⊕RATE, ⊕BELT and ⊕BROTHER", parts)

def arrows():
    """four clouds, each turned as the viewer does for @2.356,0.955: the black corner points straight down"""
    y, p = 2.356, .955; cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); R = np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]]); parts = []; labels = []
    for i, (name, k, size) in enumerate((("lock", 14000, 1.7), ("relock", 14000, 1.7), ("574016", 14000, 3), ("run", 30000, 1.3))):
        P = different(rd("one-offs/" + name)); a = len(P); P = P[thin(a, k)]; print("  ", name, a, "different, drawn", len(P)); X = (P - 127.5) @ R.T * .235; print("     half width", np.abs(X[:, 0]).max().round()); c = np.array([(44, 122, 176, 222)[i], 122, 127.5]); parts.append(points(name.upper(), X + c, tints=own(P), size=size)); labels.append((c + [-8, 62, 0], name.upper(), i))
    save(O + "arrows.model.json", "Four videos that resemble an arrow", parts, labels=labels, box=False)

def box_order():
    """the two flat charts of analysis/diagrams-sound/box-order.png, without the drawing above them, which models/dual-boxes replaces"""
    from PIL import Image; im = Image.open("analysis/diagrams-sound/box-order.png"); w, h = im.size; im.crop((0, int(h * .53) + 2, w, h)).save(O + "box-order-charts.png")

ALL = dict(box_order=box_order, dual_parts=dual_parts, dual_order=dual_order, breadth=breadth, fend=fend, hull=hull, golden=golden, harvest=harvest, newing=newing, arrows=arrows)
for n in sys.argv[1:] or list(ALL): print(n); ALL[n]()
