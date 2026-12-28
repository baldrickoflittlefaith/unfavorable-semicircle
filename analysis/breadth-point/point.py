"""POINT against a library of shapes in the list order of Blender 2.79b; known answers first; twist of BREADTH's edges.   nice PYTHON -B analysis/breadth-point/point.py WORK > analysis/breadth-point/point.txt   (WORK/bl/library.npz from primitives.py)"""
import numpy as np, sys, re; from PIL import Image
W = sys.argv[1]; Z = np.load(W + "/bl/library.npz"); names = sorted({k.split("|")[0] for k in Z}); rng = np.random.default_rng(0); L = lambda x: np.linalg.norm(x, axis=-1)
def lists():
    for nm in names:
        V, F = Z[nm + "|V"].astype(np.float32), Z[nm + "|F"]; yield nm, "corners", V
        if not len(F): continue
        q = np.where(F < 0, F[:, :1], F); w = (F >= 0)[..., None]; yield nm, "face middles", ((V[q] * w).sum(1) / w.sum(1)).astype(np.float32)
        t = (F[:, 3] < 0); flat = F.ravel(); yield nm, "corners of each face", V[flat[flat >= 0]]
        if not t.all(): six = np.where(t[:, None], np.c_[F[:, :3], np.full((len(F), 3), -1)], F[:, [0, 1, 2, 2, 3, 0]]).ravel(); yield nm, "two triangles a face", V[six[six >= 0]]
ALL = list(lists()); KIND = lambda nm: re.match(r"(cube|square|grid|UV sphere|icosphere|cylinder|cone|torus)", nm)[1].replace("square", "grid")
def library(n, idx=None):
    """every list cut or held to n entries, centred, length 1 -> matrix, labels"""
    X, lab = [], []; idx = np.arange(n) if idx is None else idx
    for nm, kind, V in ALL:
        for h in range(1, 13):
            if len(V) * h < idx[-1] + 1: continue
            y = V[idx // h]; y = y - y.mean(0); s = np.sqrt((y ** 2).sum())
            if s > 1e-6 and np.linalg.matrix_rank(y[:: max(1, len(y) // 500)], 1e-4) >= 2: X.append(y / s); lab.append((nm, kind, h, len(V) * h))
    return np.array(X, np.float32), lab
def score(X, p):
    a = (p - p.mean(0)).astype(np.float32); C = np.einsum("mni,nj->mij", X, a, optimize=True) if False else (X.transpose(0, 2, 1).reshape(-1, X.shape[1]) @ a).reshape(-1, 3, 3); s = np.linalg.svd(C, compute_uv=False).sum(1); return s ** 2 / (a ** 2).sum()
def show(nm, X, lab, p, noise=None, k=5):
    s = score(X, p); o = np.argsort(-s); sd = np.sqrt(((p - p.mean(0)) ** 2).sum(1).mean()); print(f"{nm}: {len(p)} entries, {len(X)} lists tried, spread {sd:.1f} levels")
    for i in o[:k]: print(f"    explained {s[i]:.3f}, miss {sd * np.sqrt(1 - s[i]):.2f}{f' = {sd * np.sqrt(1 - s[i]) / noise:.1f} x noise' if noise else ''} | {lab[i][0]}; {lab[i][1]}; each held {lab[i][2]}; list {lab[i][3]}")
    b = KIND(lab[o[0]][0]); j = next(i for i in o if KIND(lab[i][0]) != b); print(f"    next kind of shape: {s[j]:.3f} ({lab[j][0]}; {lab[j][1]}; held {lab[j][2]}), miss {np.sqrt((1 - s[j]) / (1 - s[o[0]])):.2f} x the best", flush=True); return float(s[o[0]])
if __name__ == "__main__":
    raw = lambda n: np.fromfile("viewer/composites/one-offs/" + n + ".rgb", np.uint8).reshape(-1, 3).astype(float)
    g = raw("stem"); g = g[:len(g) // 6 * 6].reshape(-1, 6, 3); print("KNOWN ANSWERS"); X, lab = library(1024); show("STEM, disc F, first side", X, lab, g[23551:24575].mean(1)); show("   the same, shuffled", X, lab, rng.permutation(g[23551:24575].mean(1)), k=1)
    X, lab = library(384); q = raw("cullet"); q = q[:len(q) // 6 * 6].reshape(-1, 6, 3).mean(1); i = next(i for i, l in enumerate(lab) if l[:3] == ("cube, subdivided 3", "face middles", 1)); s = [score(X[i:i + 1], q[a:a + 384])[0] for a in range(len(q) - 384)]; a = int(np.argmax(s)); print("CULLET: the cube subdivided three times, slid along the list: best start", a, round(float(s[a]), 3)); show("CULLET, 384 faces from there", X, lab, q[a:a + 384])
    X, lab = library(192); show("STEM's ball, first 192 groups (half a cube, subdivided 3, from 25,727)", X, lab, g[25727:25919].mean(1))
    T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].reshape(-1, 44, 4); ok = (T[..., 3] > 0).mean(1) > .5; F = np.median(T[..., :3], 1).astype(float); P = F[ok]; no = np.flatnonzero(ok)
    print("\nP1. LENGTHS"); tot = [(l, nm, kind, h) for nm, kind, V in ALL for h in range(1, 13) for l in [len(V) * h]]
    for n in (5804, 5819): e = [t for t in tot if t[0] == n]; near = np.mean([sum(t[0] == m for t in tot) for m in range(n - 200, n + 201)]); print(f"   lists of exactly {n}: {len(e)} {e[:6]}; mean over the lengths around it {near:.2f}; lists longer {sum(t[0] > n for t in tot)} of {len(tot)}")
    print("\nP2. FIT")
    for nm, idx in (("POINT, 5,804 in a row", None), ("POINT, by number, 15 left out", no)):
        X, lab = library(5804, idx); best = show(nm, X, lab, P, 3.)
        if idx is None:
            for d in ("backwards",): show("   " + d, X, lab, P[::-1], k=1)
            sl = [score(X, np.roll(P, -k, 0)).max() for k in range(100, 2001, 100)]; print("   begun 100 to 2,000 later (carried round):", round(float(min(sl)), 3), "to", round(float(max(sl)), 3)); b = np.arange(5804) // 50; print("   shuffled in blocks of 50:", round(float(score(X, P[np.lexsort((rng.random(5804), b))]).max()), 3)); print("   shuffled:", round(float(score(X, rng.permutation(P)).max()), 3))
            st = L(np.diff(P, axis=0)) / 89; r = []
            for t in range(300):
                w = np.zeros((5804, 3)); w[0] = (0, 0, 1); q_ = rng.permutation(st); z = rng.normal(size=(5804, 3))
                for i in range(1, 5804):
                    v = w[i - 1]; u = z[i] - (z[i] @ v) * v; v = v + u / np.sqrt(u @ u) * q_[i - 1]; v = v / np.sqrt(v @ v); v[2] = abs(v[2]); w[i] = v
                r.append(score(X, w * 89).max())
            r = np.array(r); print(f"   300 walks on half a ball made by us: best list middle {np.median(r):.3f}, 95% {np.quantile(r, .95):.3f}, highest {r.max():.3f}; at or over POINT's {np.mean(r >= best):.3f}", flush=True)
    print("\nP3. ORDER WITHOUT A SHAPE"); f = np.full((5819, 3), np.nan); f[no] = P
    e = np.array([np.nanmean(np.where(np.isnan(f[k:, 0] + f[:-k, 0]), np.nan, L(f[k:] - f[:-k]) <= 3)) for k in range(1, 601)]); d = np.array([np.nanmedian(L(f[k:] - f[:-k])) for k in range(1, 601)]); print("   share within 3 levels, 1 to 24 later:", e[:24].round(3).tolist()); print("   middle distance, 1 to 24 later:", d[:24].round(1).tolist())
    m = np.array([np.median(e[max(0, i - 10):i + 11]) for i in range(600)]); s = e - m; mad = np.array([1.48 * np.median(np.abs(s[max(0, i - 50):i + 51])) for i in range(600)]); hit = np.flatnonzero((s > 5 * mad) & (np.arange(600) > 10)); print("   lags over 10 that stand out by 5 spreads:", [(int(i) + 1, round(float(e[i]), 4), round(float(s[i] / mad[i]), 1)) for i in hit])
    for n in (3, 4, 6):
        for a in range(n):
            y = L(np.diff(f, axis=0)); print(f"   groups of {n} from {a}: middle step by place", [round(float(np.nanmedian(y[a + i::n])), 2) for i in range(n)], end=";"); 
        print()
    q = lambda n, a: f[a:a + (5819 - a) // n * n].reshape(-1, n, 3)
    for n in (3, 4, 6):
        for a in range(n):
            G = q(n, a)[:, [0, 1, 2, 4]] if n == 6 else q(n, a); m = G.shape[1]; o_ = s_ = 0
            for k in range(1, 17):
                A, B = G[:-k], G[k:]; A2, B2 = np.roll(A, -1, 1), np.roll(B, -1, 1); D = lambda x, y: L(x[:, :, None] - y[:, None]); lg = (L(A - A2) >= 12)[:, :, None]; op, sa = np.maximum(D(A, B2), D(A2, B)), np.maximum(D(A, B), D(A2, B2)); wd = (np.nanmin(np.stack([L(A[:, i] - A[:, j]) for i in range(m) for j in range(i)], 1), 1) > 4) & (np.nanmin(np.stack([L(B[:, i] - B[:, j]) for i in range(m) for j in range(i)], 1), 1) > 4)
                op, sa = np.nan_to_num(np.where(lg, op, 99), nan=99).reshape(len(A), -1).min(1), np.nan_to_num(np.where(lg, sa, 99), nan=99).reshape(len(A), -1).min(1); o_ += int((wd & (op <= 3) & (sa >= 2 * op)).sum()); s_ += int((wd & (sa <= 3) & (op >= 2 * sa)).sum())
            print(f"   faces of {n} from {a}: edges over 12 levels shared within 16 faces: opposite {o_}, same way {s_}")
    E = np.concatenate([np.load(W + "/edges-0.npy"), np.load(W + "/edges-1.npy")]); r = np.hypot(E[..., 0], E[..., 1]); big = (r > 8).all(1); az = np.degrees(np.arctan2(E[..., 1], E[..., 0])); tw = np.abs((az[:, 0] - az[:, 1] + 180) % 360 - 180)[big]; print(f"\nBREADTH, twist between the two ends of an edge about the axis: {big.sum()} edges, over 10 degrees {np.mean(tw > 10):.3f}, middle {np.median(tw):.1f}; middle distance of the ends {np.median(L(E[big, 0] - E[big, 1])):.1f} levels")
