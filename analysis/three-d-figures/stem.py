"""STEM's page: six models for the 3D viewer, each drawn from the same numbers as the picture that it replaces or opens from.
nice PYTHON -B analysis/three-d-figures/stem.py WORK      from the project folder. PYTHON has numpy and matplotlib. Then viewer/clouds.py and wiki/build.py
WORK holds parts.npz (avg.py) and cubes.npz (cube_version.py) of analysis/blender-steps/run.sh, and model8.npy and ball8.npy of analysis/stem-ball/run.sh, as for analysis/stem-page/draw.py.
stem-rounds: one round with the turns undone, and all rounds as sent. stem-spread: the seven parts apart. stem-beside-breadth: both shapes. stem-half-cube, stem-cube-version, stem-disc-order: calculated beside STEM.
stem-squares: the first seven squares. The colours are ours, except in stem-squares, whose corners have the colours of the video. The numbers that are printed are the scales given in the captions."""
import sys; sys.path[:0] = ["tools", "analysis/stem-blender"]; from data import *; from shapes import *; from model import points, lines, faces, loop, save; from matplotlib import colormaps
W = sys.argv[1] + "/"; O = "analysis/three-d-figures/"; Z = np.load(W + "parts.npz"); M = {k: Z[k].mean((0, 2)) for k in Z.files}; big7 = corners(groups())[:7]; mid = np.median(np.concatenate([M["half"], M["rest"]]), 0)
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); order = lambda n, name="viridis", a=.12, b=1.: colormaps[name](np.linspace(a, b, n))[:, :3] * 255; g = np.random.default_rng(0)
ROUND = dict(d0="#7fd4ff", d1="#338ced", d2="#e76624", d4="#a78bfa", d5="#f06a8a", d6="#ffffff", d7="#e0b13c"); GREEN, ORANGE, YELLOW, GREY, RED, INK = "#2fbf8a", "#ff9d3c", "#ffe066", "#8d8d92", "#d0605e", "#f3f3f1"
TINT = ROUND | dict(d3=GREEN, half=ORANGE, big=YELLOW, rest=GREY, lump=RED); ROUNDS = ["#4ea1ff", "#ff9d3c", "#7bd88f", "#d0a0ff"]
def normal(k): return np.linalg.svd(M[k] - M[k].mean(0), full_matrices=False)[2][2]
def along(v, up=(0, 1, 0)):   # right, up and towards the viewer, for a view along v
    v = v / np.linalg.norm(v); r = np.cross(up, v); r /= np.linalg.norm(r); return np.array([r, np.cross(v, r), v])
v = np.cross(normal("d4"), normal("d5")); v *= -np.sign(v[2]); SIDE = along(-v)      # discs 5 and 6 edge-on, as in the picture
print("handedness kept:", round(float(np.linalg.det(SIDE)), 3)); inside = lambda P: (P >= 0).all(1) & (P <= 255).all(1); lines_of = lambda P: np.stack([P[:-1], P[1:]], 1).reshape(-1, 3)

def rounds_():
    k = 5; put = lambda X, c: (X - c) @ SIDE.T * k + 127.5; one = np.concatenate([M[n] for n in TINT]); t = np.concatenate([np.tile(hx(c), (len(M[n]), 1)) for n, c in TINT.items()]); m = corners(groups())[7:].mean(1); r = np.arange(len(m)) // R; c = (np.percentile(m @ SIDE.T, 1, 0) + np.percentile(m @ SIDE.T, 99, 0)) @ SIDE / 2
    P = put(m, c); keep = inside(P); some = keep & (g.random(len(m)) < .2); print("as sent, outside the drawing:", int((~keep).sum()), "of", len(m), "drawn", int(some.sum()))
    save(O + "stem-rounds.model.json", "STEM, one round with the turns undone, and all rounds as sent", [points("One round, turns undone", put(one, mid + [1, 1, -1]), tints=t), points("All rounds, as sent", P[some], tints=np.array([hx(x) for x in ROUNDS])[r[some]], hidden=True)], box=False)

def spread():
    reach = 16.5; place = dict(round=(43, 212), d3=(128, 212), half=(43, 128), rest=(128, 128), lump=(212, 128), big=(85, 44), seven=(170, 44)); f0 = 39 / reach; out, labels = [], []
    def put(X, c, k, f): return (X - c) @ SIDE.T * f + [*place[k], 127.5]
    rd = np.concatenate([M[k] for k in ROUND]); tint = np.concatenate([np.tile(hx(h), (len(M[k]), 1)) for k, h in ROUND.items()]); names = dict(round="Round discs", d3="Disc 4", half="Half cube ×3", rest="Rest of the ball ×3", lump="Lump ×3", big="Five rings ×3", seven="Large squares")
    for i, (k, n) in enumerate(names.items()):
        if k == "round": out.append(points("Seven round discs", put(rd, mid + [1, 1, -1], k, f0), tints=tint))
        elif k == "big": B = Z["big"].mean(0); c = np.median(B.mean(1), 0); out.append(lines("Five rings", np.concatenate([loop(q) for q in put(B.reshape(-1, 3), c, k, 3 * f0).reshape(-1, 4, 3)]), YELLOW))
        elif k == "seven": c = np.median(big7.reshape(-1, 3), 0); f = 39 / 135; print("the large squares are drawn", round(f0 / f, 1), "times smaller than the discs"); out.append(lines("Seven large squares", np.concatenate([loop(q) for q in put(big7.reshape(-1, 3), c, k, f).reshape(-1, 4, 3)]), INK))
        else:
            X = put(M[k], np.median(M[k], 0), k, f0 * (1 if k == "d3" else 3)); X = X[inside(X)][:: 2 if k == "rest" else 1]; out.append(points(dict(d3="Disc 4", half="Half cube", rest="Rest of the ball", lump="Lump")[k], X, TINT[k], size=.8 if k in ("rest", "lump") else 1.2))
        labels.append(((place[k][0], place[k][1] - 41, 127.5), n, i))
    save(O + "stem-spread.model.json", "STEM, its parts apart", out, labels=labels, box=False, titles=True)

def raw_(n): return np.fromfile(V + n + ".rgb", np.uint8).reshape(-1, 3).astype(float)
def beside():
    n5 = normal("d5"); z = np.cross(normal("d4"), n5); z /= np.linalg.norm(z); z *= np.sign(z @ -v); T = np.array([n5, np.cross(z, n5), z]); s = 2.9; b = .44      # both lie with one disc across x, so that turning by a quarter shows a disc of each face on
    S = lambda X: (X - mid - [1, 1, -1]) @ T.T * s + [127.5, 194, 127.5]; other = np.concatenate([M[k] for k in ("d0", "d1", "d2", "d3", "d4", "d6", "d7")]); rest = np.concatenate([M[k] for k in ("half", "big", "rest", "lump")])[::2]; rest = S(rest); rest = rest[inside(rest)]
    P = np.concatenate([raw_(f"series/breadth-{i}") for i in (0, 1)]); q = P - np.median(P, 0); r = np.linalg.norm(q, axis=1); ax = [np.array(a) / 2 ** .5 for a in ((1, -1, 0), (0, 1, -1), (1, 0, -1))]; ring = (r > 95) | (r > 55) & (r < 78); near = np.stack([(np.abs(q @ a) < 3) & ring for a in ax]); on = near.any(0)      # as in analysis/turned-shapes/figure.py
    x = ax[1]; w = np.ones(3) / 3 ** .5; B = np.array([x, np.cross(w, x), w]); put = lambda X: X @ B.T * b + [127.5, 63, 127.5]
    u, i = np.unique(P[~on], axis=0, return_index=True); far = put(q[~on][i][g.permutation(len(i))[:30000]]); one = put(q[near[1]]); two = put(q[on & ~near[1]]); print("BREADTH drawn", round(s / b, 1), "times smaller than STEM;", len(i), "places, discs", len(one), len(two)); mix = lambda *a: (np.concatenate([p for p, _ in a]), np.concatenate([np.tile(hx(c), (len(p), 1)) for p, c in a]))
    parts = [("One disc of each", mix((S(M["d5"]), "#ffc08a"), (one, "#a8d4ff")), 1), ("The other discs", mix((S(other), "#e76624"), (two, "#338ced")), 1), ("The rest", mix((rest, GREY), (far, GREY)), .6)]
    save(O + "stem-beside-breadth.model.json", "STEM above, BREADTH below", [points(n, p, tints=t, size=z) for n, (p, t), z in parts], labels=[((127.5, 250, 127.5), "STEM"), ((127.5, 127, 127.5), "BREADTH")], box=False, titles=True)

COLS = (("1", "Block 1", [0]), ("2, 3, 5", "Blocks 2, 3 and 5", [1, 2, 4]), ("4, 6, 7", "Blocks 4, 6 and 7", [3, 5, 6]), ("8", "Block 8", [7]))
def cube():
    A = np.load(W + "model8.npy").mean(1).reshape(8, 416, 3); X = np.load(W + "ball8.npy").mean((0, 2)).reshape(8, 416, 3); P = A[0]; a = P[128:192].mean(0) - P[320:384].mean(0); a /= np.linalg.norm(a); e = np.cross(a, [0, 0, 1]); e /= np.linalg.norm(e); c = A.mean((0, 1)); T = np.array([e, a, np.cross(e, a)]); k = 60 / max(np.abs((D[ks].mean(0) - c) @ T.T)[:, 0].max() * 2 for D in (A, X) for _, _, ks in COLS)
    out, labels = [], []
    for j, (t, n, ks) in enumerate(COLS):
        Q = [(D[ks].mean(0) - c) @ T.T * k + [32 + 63.7 * j, y, 127.5] for D, y in ((A, 178), (X, 62))]; print(n, "highest", round(max(q[:, 1].max() for q in Q))); out.append(points(n, np.concatenate(Q), tints=np.tile(order(416), (2, 1)), size=.8)); labels.append(((32 + 63.7 * j, 236, 127.5), t, j))
    save(O + "stem-half-cube.model.json", "Half a cube, thickened four times: calculated above, STEM below", out, labels=labels + [((127.5, 252, 127.5), "Calculated"), ((127.5, 122, 127.5), "STEM, averaged")], box=False, titles=True)

def version():
    C = np.load(W + "cubes.npz"); a = M["half"][:192] - M["half"][:192].mean(0); four = lambda x: x.reshape(48, 4, -1).mean(1)
    def lay(k): b = C[k].mean(1)[:192]; b = b - b.mean(0); u, s, w = np.linalg.svd(b.T @ a); d = np.array([1, 1, np.sign(np.linalg.det(u @ w))]); return b, u * d @ w, (s * d).sum() / (b ** 2).sum()
    b, T, s = lay("2.78|z-"); out, labels, L = [], [], []; T = T if np.linalg.det(T) > 0 else T; k = 78 / 5.6; print("the frame of the list is a turn:", round(float(np.linalg.det(T)), 3))
    for i, (x, t) in enumerate(((a @ T.T, "STEM"), (b * s, "2.78 and later"), (lay("2.77|z-")[0] * s, "2.74 to 2.77a"))): P = four(x) * k + [42 + 85.5 * i, 127.5, 127.5]; out.append(points(t, P, tints=order(48, a=0), size=1.3)); labels.append(((42 + 85.5 * i, 176, 127.5), t, i)); L.append(lines_of(P))
    save(O + "stem-cube-version.model.json", "The first 192 squares of the half cube beside two lists of Blender", out + [lines("Lines in the order sent", np.concatenate(L), "#6a6a6e")], labels=labels, box=False, titles=True)

def disc():
    P, F = PLANE; sub = subdivide(P, F, 5).mean(1); X = local(rounds().mean(2)[:3], 23551)[0]; t, _ = turn(X, sub); m = t(sub); c = m.mean(0); w = np.linalg.svd(m - c, full_matrices=False)[2][:2]; T = np.array([*w, np.cross(*w)]); k = 122 / 34.6; A, B = ((Y - c) @ T.T * k + [x, 127.5, 127.5] for Y, x in ((m, 63), (X, 192)))
    f = lambda Y: Y[inside(Y)]; print("points outside the drawing:", sum(int((~inside(Y)).sum()) for Y in (A, B)))
    save(O + "stem-disc-order.model.json", "One side of STEM's largest disc: calculated, and as sent", [points("Calculated", f(A), tints=order(1024, "plasma", .12, .97), size=.6), points("STEM, largest disc", f(B), tints=order(1024, "plasma", .12, .97), size=.6), lines("Lines in the order sent", np.concatenate([lines_of(A), lines_of(B)]).clip(0, 255), "#4a4a4c")], labels=[((63, 194, 127.5), "Calculated", 0), ((192, 194, 127.5), "STEM", 1)], box=False, titles=True)

def squares():
    q = big7.clip(0, 255); pick = lambda n, ks, c, **o: [lines(n, np.concatenate([loop(q[i]) for i in ks]), c, **o)]
    save(O + "stem-squares.model.json", "STEM, its first seven squares", pick("Square 4", [3], INK) + pick("Squares 1 to 3", [0, 1, 2], "#5aa9ff") + pick("Squares 5 to 7", [4, 5, 6], "#ff8a3d") + [points("Corners, in the colors sent", q.reshape(-1, 3), tints=q.reshape(-1, 3), size=2.4)], labels=[(q[3, k], str(k + 1), 0) for k in range(4)])
rounds_(); spread(); beside(); cube(); version(); disc(); squares()
