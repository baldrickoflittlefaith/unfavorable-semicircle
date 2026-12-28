"""BROTHER: which of the two equal squares is the original? python -B brother.py WORK ; after brother_data.py. marks: CHECKS.txt, test 3."""
import sys, io; from lib import *; from PIL import Image; from sklearn.ensemble import HistGradientBoostingRegressor as HG
W = sys.argv[1]; Y, X = np.mgrid[:512, :512]; dist = np.abs(Y - 255.5) + np.abs(X - 255.5); IN = dist <= 146; rng = np.random.default_rng(5)
B = {k: np.load(f"{W}/brother_{k}.npy")[:262144].reshape(512, 512, 3) for k in ("WebM", "MP4")}; sq = lambda I: {"middle": I, "corner": np.roll(I, (256, 256), (0, 1))}; Q = {k: sq(v) for k, v in B.items()}; br = lambda I: I.max(2) if I.ndim == 3 else I


def runs(g, least=40, over=30, n=10):
    "straight runs of n or more pixels, brighter than both neighbours beside them; list of pixel lists"
    out = []
    for dy, dx, py, px_ in ((0, 1, 1, 0), (1, 0, 0, 1), (1, 1, 1, -1), (1, -1, 1, 1)):
        side = [np.roll(g, (s * a, s * b), (0, 1)) for a, b in {(py, px_)} for s in (1, -1)]; ok = (g >= least) & (g - side[0] >= over) & (g - side[1] >= over) & IN; st = ok & ~np.roll(ok, (dy, dx), (0, 1))
        for y, x in zip(*np.where(st)):
            l = []
            while ok[y % 512, x % 512]: l.append((y % 512, x % 512)); y += dy; x += dx
            if len(l) >= n: out.append(l)
    return out


from scipy.ndimage import maximum_filter
def orphans(g, o): m = maximum_filter(o, 3); L = runs(g); return [l for l in L if np.mean([m[p] < 10 for p in l]) >= .7], L


def feats(g): p = np.log1p(np.pad(g, 3, mode="wrap")); return np.stack([p[3 + i:515 + i, 3 + j:515 + j][IN] for i in range(-3, 4) for j in range(-3, 4)], 1)
grp = ((Y // 32) * 5 + (X // 32) * 3)[IN] % 4


def predicts(a, b):
    "share of b (log brightness) explained from the 7 x 7 round the place in a, blocks left out"
    F = feats(a); y = np.log1p(b[IN]); o = np.zeros(len(y))
    for k in range(4): t = grp != k; o[~t] = HG(max_iter=60, max_leaf_nodes=15, learning_rate=.12, random_state=0).fit(F[t], y[t]).predict(F[~t])
    return 1 - ((y - o) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def pil(g): return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))
def back(g, z): i = pil(g); s = int(512 * z); return np.asarray(i.resize((s, s), Image.BICUBIC).resize((512, 512), Image.BICUBIC), float)
def turn(g): i = pil(np.tile(g, (2, 2))); r = i.rotate(45, Image.BILINEAR).rotate(-45, Image.BILINEAR); r = np.asarray(r, float)[256:768, 256:768]; return np.roll(r, (256, 256), (0, 1))
def jpg(g, q): b = io.BytesIO(); pil(g).save(b, "JPEG", quality=q); return np.asarray(Image.open(b), float)
T = {"smaller 1/2 and back": lambda g: back(g, .5), "smaller 0.8 and back": lambda g: back(g, .8), "turned 45 and back": turn, "blur": lambda g: gaussian_filter(g, .8), "sharpened": lambda g: np.clip(g + 1.5 * (g - gaussian_filter(g, 1)), 0, 255), "JPEG 50": lambda g: jpg(g, 50), "JPEG 80": lambda g: jpg(g, 80), "noise": lambda g: np.clip(g + rng.normal(0, 25, g.shape), 0, 255), "8 levels": lambda g: np.round(g / 36.4) * 36.4, "half and rounded": lambda g: np.floor(g / 2 / 8) * 8}

if __name__ == "__main__":
    print("STEP 1, middle likeness of blocks of 24 at slides (rows down, columns across), corner against middle")
    for k in Q:
        a, b = [np.log1p(br(Q[k][s])) for s in ("middle", "corner")]; bl = [(i, j) for i in range(120, 392, 24) for j in range(120, 392, 24) if IN[i:i + 24, j:j + 24].all() and a[i:i + 24, j:j + 24].std() > .3 and b[i:i + 24, j:j + 24].std() > .3]
        M = {(u, v): [co(a[i:i + 24, j:j + 24], np.roll(b, (u, v), (0, 1))[i:i + 24, j:j + 24]) for i, j in bl] for u in range(-2, 3) for v in range(-2, 3)}; m = {q: round(float(np.median(v)), 3) for q, v in M.items()}; best = [max(M, key=lambda q: M[q][n]) for n in range(len(bl))]
        print(f"   {k}: {len(bl)} blocks;", dict(sorted(m.items(), key=lambda q: -q[1])[:4]), "| blocks that prefer no slide:", sum(b_ == (0, 0) for b_ in best))
    print("STEP 2, orphans"); keepo = {}
    for k in Q:
        o = "MP4" if k == "WebM" else "WebM"
        for s, t in (("middle", "corner"), ("corner", "middle")):
            g = br(Q[k][s]); O, L = orphans(g, br(Q[k][t])); S, _ = orphans(g, br(Q[o][s])); keepo[k, s] = O; print(f"   {k}, runs in the {s}: {len(L)}, orphans in the {t} square: {len(O)} (pixels {sum(map(len, O))}); not in the other compression of the same square: {len(S)}")
    for s in ("middle", "corner"): c = {p for l in keepo["MP4", s] for p in l}; w = [l for l in keepo["WebM", s] if np.mean([p in c for p in l]) > .5]; print(f"   orphans of the {s} in both compressions: {len(w)}; the longest:", [(l[0], l[-1], len(l)) for l in sorted(w, key=len, reverse=True)[:8]])
    print("STEP 4, colours")
    for k in Q:
        for s in Q[k]:
            c = np.round(Q[k][s][IN]); g = c.max(1); lit = g > 20; grey = np.ptp(c, 1) <= 6; h = np.bincount(g[lit & grey].astype(int), minlength=256); t = np.argsort(-h)[:8]; print(f"   {k} {s}: lit {lit.mean():.3f}, of these coloured {(~grey[lit]).mean():.3f}, middle brightness {np.median(g[lit]):.0f}, commonest greys {[(int(i), int(h[i])) for i in t]}, share on them {h[t].sum() / h.sum():.3f}")
    print("STEP 3, direction: share explained of the second from the first", flush=True); res = {}
    for k in Q: a, b = br(Q[k]["middle"]), br(Q[k]["corner"]); x, y = predicts(a, b), predicts(b, a); res[k] = x - y; print(f"   {k}: corner from middle {x:.3f}, middle from corner {y:.3f}, difference {x - y:+.3f}", flush=True)
    ok = []
    for n, f in T.items():
        for s in ("middle", "corner"): o = br(Q["WebM"][s]); c = f(o); x, y = predicts(o, c), predicts(c, o); ok.append(x - y); print(f"   control, {n}, original = {s}: copy from original {x:.3f}, original from copy {y:.3f}, difference {x - y:+.3f}", flush=True)
    ok = np.array(ok); print(f"   the rule names the original in {(ok > 0).sum()} of {len(ok)}; smallest right difference {ok[ok > 0].min():.3f}")
