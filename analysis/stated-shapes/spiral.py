"""Do the lines of a flat picture run along a spiral? Search over centers, leads, angles and stretches, for BROAD, 500 controls and other pictures.
Run from the project folder, with numpy, scipy and Pillow:  python3 -B analysis/stated-shapes/spiral.py SCRATCH broad|controls|halves|others"""
import sys, os, numpy as np
from scipy import ndimage as nd
SIZE = 1000; CENTERS = np.arange(-500, 1501, 100); STRETCH = (.6, .77, 1, 1.3, 1.67); LEADS = (40, 60, 90, 135, 200, 300, 450, 680, 1000, 1280); ANGLES = (5, 10, 15, 22, 30, 40, 50, 60, 75)
KINDS = [("circle", 0)] + [("even", s * v) for v in LEADS for s in (1, -1)] + [("log", s * v) for v in ANGLES for s in (1, -1)] + [("ray", 0)]
def broad(): return np.concatenate([np.fromfile(f"viewer/composites/series/broad-{i}.rgb", np.uint8) for i in range(10)]).reshape(1000, 1000, 3).max(2).astype(np.float32)
def empties(a): L = a > 12; return L.mean(1) < .002, L.mean(0) < .002
def fill(a, er, ec):
    """empty rows and columns take the nearest that is not empty, up to 3 away; then gaps of up to 4 pixels are closed"""
    for e, ax in ((er, 0), (ec, 1)):
        a = np.moveaxis(a.copy(), ax, 0); d, i = nd.distance_transform_edt(e, return_indices=True); k = e & (d <= 3); a[k] = a[i[0][k]]; a = np.moveaxis(a, 0, ax)
    return np.maximum(nd.grey_closing(a, (1, 5)), nd.grey_closing(a, (5, 1)))
def field(a, n):
    """main direction of the lines in n x n cells: weight and unit vector of doubled angle"""
    g = nd.gaussian_filter(a, 1.5, order=(0, 1)) + 1j * nd.gaussian_filter(a, 1.5, order=(1, 0)); g2 = -(g ** 2); c = SIZE // n; h, w = (s // c * c for s in a.shape)
    box = lambda v: v[:h, :w].reshape(h // c, c, w // c, c).sum((1, 3)); J, E = box(g2), box(abs(g) ** 2); m = np.median(E[E > 1e-3]) if (E > 1e-3).any() else 1
    k = abs(J) / np.maximum(E, 1e-9) * np.minimum(1, E / m) * (E > 1e-3); return k.ravel().astype(np.float32), (J / np.maximum(abs(J), 1e-9)).ravel().astype(np.complex64)
def places(n, h=SIZE, w=SIZE): c = SIZE // n; y, x = np.mgrid[:h // c, :w // c]; return (x.ravel() * c + c / 2).astype(np.float32), (y.ravel() * c + c / 2).astype(np.float32)
def curve(kind, v, cx, cy, s, x, y):
    """direction of the curve at every place, as a unit vector of doubled angle. v, cx, cy, s may be columns of values"""
    X, Y = x - cx, (y - cy) * s; r = np.hypot(X, Y) + 1e-3
    dr = {"circle": 0 * r, "even": v / (2 * np.pi), "log": r * np.tan(np.radians(v)), "ray": 1}[kind]; dp = 0 if kind == "ray" else r
    t = (dr * X - dp * Y) / r + 1j * (dr * Y + dp * X) / r / s; t = t * t; return (t / np.maximum(abs(t), 1e-9)).astype(np.complex64)
def agree(M, W, U):
    """weighted correlation of each curve (rows of M) with each picture (rows of W and U)"""
    s = W.sum(1); u = (W * U).sum(1) / s; A = M.conj() @ (W * U).T; B = M.conj() @ W.T.astype(np.complex64); vm = 1 - abs(B / s) ** 2; vu = 1 - abs(u) ** 2
    q = (A / s - B / s * u).real / np.sqrt(np.maximum(vm, .05) * vu); q[vm < .05] = -1; return q
def coarse(W, U, n=50, h=SIZE, w=SIZE):
    """all curves of the first search. For each picture the five best spirals, circles and rays"""
    x, y = places(n, h, w); keep = {}; P = [(cx, cy, s) for cx in CENTERS for cy in CENTERS for s in STRETCH]; p = np.array(P, np.float32)[:, :, None]
    for kind, v in KINDS:
        q = np.concatenate([agree(curve(kind, v, b[:, 0], b[:, 1], b[:, 2], x, y), W, U) for b in np.array_split(p, 4)]); g = "spiral" if kind in ("even", "log") else kind
        for j in range(len(W)):
            for i in np.argpartition(-q[:, j], 5)[:5]: keep.setdefault((j, g), []).append((float(q[i, j]), kind, float(v)) + P[i])
    return keep
def refine(cand, W, U, x, y):
    """the five best (centers over 150 pixels apart, or another kind) made finer; returns the best"""
    pick = []
    for c in sorted(cand, reverse=True):
        if all(np.hypot(c[3] - d[3], c[4] - d[4]) > 150 or c[1] != d[1] for d in pick): pick.append(c)
        if len(pick) == 5: break
    k = W > 0; W, U, x, y = W[None, k], U[None, k], x[k], y[k]; best = None
    for _, kind, v, cx, cy, s in pick:
        now = None
        for dc, f in ((50, 1.2), (30, 1.12), (20, 1.08), (12, 1.05), (8, 1.03), (5, 1.02), (5, 1.02), (5, 1.02)):
            fv = (1 / f, 1, f) if kind in ("even", "log") else (1,); G = np.array([(v * a, cx + b, cy + c, np.clip(s * d, .5, 2)) for a in fv for b in (-dc, 0, dc) for c in (-dc, 0, dc) for d in (1 / f, 1, f)], np.float32)
            if kind == "even": G[:, 0] = np.sign(v) * np.clip(abs(G[:, 0]), 30, 1500)
            if kind == "log": G[:, 0] = np.sign(v) * np.clip(abs(G[:, 0]), 4, 80)
            G[:, 1:3] = np.clip(G[:, 1:3], -500, 1500); g = G[:, :, None]; q = agree(curve(kind, g[:, 0], g[:, 1], g[:, 2], g[:, 3], x, y), W, U)[:, 0]; i = q.argmax(); v, cx, cy, s = map(float, G[i]); now = (float(q[i]), kind, v, cx, cy, s)
        if best is None or now > best: best = now
    return best
def search(pics):
    """pictures of one size -> for each the best spiral, circle and ray, each as (score, kind, lead or angle, center x, center y, stretch)"""
    h, w = pics[0].shape; f = [field(a, 50) for a in pics]; F = [field(a, 100) for a in pics]; return search_fields(f, F, h, w)
def search_fields(f, F, h=SIZE, w=SIZE):
    K = coarse(np.array([a for a, _ in f]), np.array([b for _, b in f]), 50, h, w); x, y = places(100, h, w)
    return [{g: refine(K[j, g], *F[j], x, y) for g in ("spiral", "circle", "ray")} for j in range(len(f))]
def exchanged(a, er, ec, rng, b=100):
    """the filled picture with its blocks exchanged"""
    n = SIZE // b; t = a.reshape(n, b, n, b).swapaxes(1, 2).reshape(-1, b, b); return t[rng.permutation(len(t))].reshape(n, n, b, b).swapaxes(1, 2).reshape(SIZE, SIZE)
def sparse(a, er, ec): a = a.copy(); a[er] = 0; a[:, ec] = 0; return fill(a, er, ec)
def show(r): return " | ".join("%s %.3f %s %.1f at %.0f,%.0f stretch %.2f" % ((g,) + r[g]) for g in r)
if __name__ == "__main__":
    S, what = sys.argv[1:3]; a = broad(); er, ec = empties(a); b = fill(a, er, ec)
    if what == "broad": print("empty rows", er.sum(), "empty columns", ec.sum(), "lit after filling %.3f" % (b > 12).mean()); print("BROAD", show(search([b])[0]))
    if what == "controls":
        for k in range(0, 500, 50):
            if os.path.exists(f"{S}/c{k}.txt"): continue
            rng = np.random.default_rng(1000 + k); R = search([sparse(exchanged(b, er, ec, rng), er, ec) for _ in range(50)]); open(f"{S}/c{k}.txt", "w").write("".join(show(r) + "\n" for r in R)); print(k, flush=True)
    if what == "halves":
        W, U = field(b, 50); W2, U2 = field(b, 100)
        for nm, ax in (("left", 0), ("right", 0), ("top", 1), ("bottom", 1)):
            m, m2 = ((places(n)[ax] < 500) == (nm in ("left", "top")) for n in (50, 100)); print(nm, show(search_fields([(W * m, U)], [(W2 * m2, U2)])[0]), flush=True)
    if what == "others":
        from PIL import Image
        Z = np.load("analysis/shared-sources/set.npz")
        for n in Z.files:
            z = np.clip(Z[n], 0, 255).max(2).astype(np.float32)
            if min(z.shape) < 200 or n.startswith(("Season", "BROAD")): continue
            f = SIZE / max(z.shape); z = np.asarray(Image.fromarray(z).resize((round(z.shape[1] * f), round(z.shape[0] * f)), Image.BICUBIC)); h, w = (s // 100 * 100 for s in z.shape); z = z[:h, :w]; rng = np.random.default_rng(7)
            t = z.reshape(h // 100, 100, w // 100, 100).swapaxes(1, 2).reshape(-1, 100, 100); C = [t[rng.permutation(len(t))].reshape(h // 100, w // 100, 100, 100).swapaxes(1, 2).reshape(h, w) for _ in range(100)]
            R = search([z] + C); q = np.array([[r[g][0] for g in ("spiral", "circle", "ray")] for r in R]); print(n, show(R[0]), "| controls, highest: spiral %.3f circle %.3f ray %.3f" % tuple(q[1:].max(0)), "| as high: %d of 100" % (q[1:, 0] >= q[0, 0]).sum(), flush=True)
