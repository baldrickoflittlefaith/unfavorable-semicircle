"""FOND's closed surface from the runs of closed.py: fond-closed.model.json for the 3D viewer, fond-closed.obj for 3D programs, fond-closed.png for the page. Run: python3 figure.py WORK
Inside is what at least half of the ten starts call inside. Gray: squares placed by 9 of 10 starts that have a usable color of their own. Orange: all others, which rest on closure (and count) alone."""
from closed import *
from scipy.ndimage import label
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "analysis/shorter-pages")]
from model import save as keep, faces
import kit; from kit import sheet, words, INK, DIM, ORANGE
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).resolve().parent; W = pathlib.Path(sys.argv[1]) / "fond"; z = np.load(W / "agreed.npz"); c = colours(); cor = corners(c); ins = z["inside"] >= .5; own = z["own"]; wd = z["wd"]
MIDDLE = EDGE[:, 1:] + .5 * STEP[AX]; act = np.where(ins[LO] != ins[HI])[0]; dr = ins[HI[act]].astype(int); num = np.full(NK, -1); w = own >= 0; num[own[w]] = np.where(w)[0]; k = num[act]; good = (k >= 0) & (wd[np.maximum(k, 0)] == dr); lit = np.isfinite(cor[:, :, 0]).any(1); gray = good & lit[np.maximum(k, 0)]
lab, m = label(ins.reshape(65, 65, 65)); L0 = lab.ravel(); piece = np.where(ins[LO[act]], L0[LO[act]], L0[HI[act]])
print("separate pieces: grid corners, squares, squares with a color of their own", [(int((L0 == j).sum()), int((piece == j).sum()), int(gray[piece == j].sum())) for j in range(1, m + 1)])
stay = np.isin(piece, [j for j in range(1, m + 1) if gray[piece == j].any()]); print("left out, in pieces without any color of their own:", int((~stay).sum()), "squares")
act, dr, k, gray = act[stay], dr[stay], k[stay], gray[stay]
V, N = known(own, wd, cor); B = BOX[act[:, None], WIND[dr]]; used, F = np.unique(B, return_inverse=True); F = F.reshape(B.shape); C = np.stack([used // n**2, used // n % n, used % n], 1) + .5; v = V[used] / np.linalg.norm(V[used], axis=1, keepdims=True).clip(1e-9)
t = ((C - O) * v).sum(1, keepdims=True); P = np.where(N[used][:, None] > 0, v * t + O, C); P = np.clip(P, C - .75, C + .75); raw = P.copy(); a = F.ravel(); b = np.roll(F, -1, 1).ravel(); a, b = np.r_[a, b], np.r_[b, a]
for lam in (.5, -.53) * 6: s = np.zeros_like(P); np.add.at(s, a, P[b]); P = P + lam * (s / np.bincount(a, minlength=len(P))[:, None] - P)
key = np.sort(np.stack([F, np.roll(F, -1, 1)], 2).reshape(-1, 2), 1) @ [len(P), 1]; ct = np.unique(key, return_counts=True)[1]; hol = label(~ins.reshape(65, 65, 65))[1] - 1
print(f"closed surface: {len(act)} squares, {len(P)} corners; {gray.sum()} squares with a color of their own, {(~gray).sum()} on closure alone; sides used an odd number of times {(ct % 2 == 1).sum()}, four times {(ct == 4).sum()}")
print("size in boxes", np.ptp(raw, 0).round(1), "| grid corners inside", ins.sum(), "| closed hollows", hol)
e = MIDDLE[act]; print("lowest and highest grid line crossed, by axis:", e.min(0), e.max(0), "| middle of the body", ((raw.min(0) + raw.max(0)) / 2).round(2))
q = np.linalg.svd(raw - raw.mean(0), compute_uv=False); print("spread along its three own axes, first = 1:", (q / q[0]).round(3)); print("grid corners on which the ten starts differ:", int(((z['inside'] > 0) & (z['inside'] < 1)).sum()))
f = BOX[own[w][:, None], WIND[wd[w]]]; r = np.linalg.norm(np.stack([f // n**2, f // n % n, f % n], 2) + .5 - O, axis=2)[:, [0, 1, 2, 2, 3, 0]]; bb = c.reshape(-1, 6, 3)[w]; u = (bb >= 12).all(2); bb = np.linalg.norm(bb, axis=2); sh = np.random.default_rng(0).permutation(len(r))
print("brightness, not used, against distance: likeness %.3f over %d colors; squares exchanged at random %.3f" % (np.corrcoef(bb[u], r[u])[0, 1], u.sum(), np.corrcoef(bb[u], r[sh][u])[0, 1]))
sc = lambda X: (X * 255 / 64).clip(0, 255); g = np.where(gray)[0]; g = g[np.argsort(k[g])]; o = np.where(~gray)[0]
parts = [faces("Smoothed, from colors", sc(P), F[g], "#b8b8b4", number=k[g])] + ([faces("Smoothed, closure alone", sc(P), F[o], "#ff8a3d")] if len(o) else []) + [faces("As calculated, from colors", sc(raw), F[g], "#8f8f8c", number=k[g], hidden=True)] + ([faces("As calculated, closure alone", sc(raw), F[o], "#ff8a3d", hidden=True)] if len(o) else [])
keep(HERE / "fond-closed.model.json", "FOND: the closed surface, calculated by this project", parts, about=f"Calculated by this project from FOND's list: {len(act):,} squares without an open edge. Gray: {len(g):,} squares with a color of their own. Orange: {len(o):,} that rest on closure alone. The result assumes the order of Blender's Remesh with six halvings")
with open(HERE / "fond-closed.obj", "w") as f:
    f.write("# FOND, closed surface calculated by this project, in boxes\n")
    for p in raw: f.write("v %.2f %.2f %.2f\n" % tuple(p))
    for name, i in (("from_colors", g), ("closure_alone", o)):
        f.write(f"g {name}\n")
        for s in F[i] + 1: f.write("f %d %d %d %d\n" % tuple(s))
def view(ax, ay, w_, h, s, S=3):
    ca, sa, cb, sb = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay); Q = (P - (P.max(0) + P.min(0)) / 2) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T @ np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]).T; T = Q[F]
    nr = np.cross(T[:, 2] - T[:, 0], T[:, 3] - T[:, 1]); nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9; L = .16 + .84 * (nr @ np.array([.4, .5, .77])).clip(0, 1); im = Image.new("RGB", (w_ * S, h * S), kit.BG); d = ImageDraw.Draw(im); s *= S
    for i in np.argsort(T[..., 2].mean(1)):
        if nr[i, 2] > -.05: d.polygon([(w_ * S / 2 + x * s, h * S / 2 - y * s) for x, y in T[i, :, :2]], fill=tuple(int(u * L[i]) for u in ((215, 215, 210) if gray[i] else (255, 138, 61))))
    return im.resize((w_, h), Image.LANCZOS)
im, d = sheet(1530)
for j, (ax, ay, name) in enumerate(((0, 0, "From the front"), (np.pi, 0, "From behind"), (np.pi / 2, 0, "From one side"), (-np.pi / 2, 0, "From the other side"), (0, np.pi / 2, "From above"), (.62, .42, "At a slant"))):
    x, y = 10 + 495 * (j % 2), 10 + 480 * (j // 2); words(d, x + 10, y + 38, name, n=34); im.paste(view(ax, ay, 485, 425, 6.9), (x, y + 48))
words(d, 20, 1475, "Gray: squares with colors of their own", n=34); words(d, 20, 1515, "Orange: squares that rest on closure alone", ORANGE, 34); im.save(HERE / "fond-closed.png", optimize=True)
