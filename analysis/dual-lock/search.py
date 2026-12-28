"""Look for a picture in every flat view of a 3D shape. The score and pass mark are in plan.txt.
python3 analysis/dual-lock/search.py OUT.tsv MODE [THREADS]      MODE: main (all pictures on DUAL, LOCK on all shapes) | planted | planted-hard | test"""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from concurrent.futures import ThreadPoolExecutor
D, N, SH = 44, 88, 13                                   # shape's diameter in cells, canvas, largest shift
SIZES = 0.5 * (1.35 / .5) ** (np.arange(8) / 7); TURNS = np.arange(36) * 10.; NV = 400
KINDS = [p + ">" + m for p in ("bright", "red", "green", "blue") for m in ("depth", "density", "relief")] + ["edges>edges"]


def blur(a, s):
    r = int(3 * s + 1); k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * s * s)); k = (k / k.sum()).astype(np.float32); a = np.asarray(a, np.float32)
    for _ in (0, 1):
        n = a.shape[0]; p = np.concatenate([np.repeat(a[:1], r, 0), a, np.repeat(a[-1:], r, 0)]); o = k[r] * a
        for i in range(r): o += k[i] * (p[i:i + n] + p[2 * r - i:2 * r - i + n])
        a = o.T
    return a


def edges(a): gy, gx = np.gradient(a); return np.hypot(gx, gy)


def sphere(n): i = np.arange(n) + .5; z = 1 - 2 * i / n; t = np.pi * (1 + 5 ** .5) * i; r = np.sqrt(1 - z * z); return np.stack([r * np.cos(t), r * np.sin(t), z], 1)


def basis(d):
    d = d / np.linalg.norm(d); a = np.array([0, 1., 0]) if abs(d[1]) < .9 else np.array([1., 0, 0]); x = np.cross(a, d); x /= np.linalg.norm(x); return np.stack([x, np.cross(d, x), d])


class Shape:
    def __init__(s, P, keep=120000):
        c = (P.min(0) + P.max(0)) / 2; r = np.random.default_rng(0); s.P = P - c; s.diam = 2 * np.percentile(np.linalg.norm(s.P, axis=1), 99.9)
        if len(P) > keep: s.P = s.P[r.permutation(len(P))[:keep]]

    def maps(s, d, size=D, n=N, sm=1.):
        """Depth, density, relief and depth edges, seen from direction d. Row 0 is the top."""
        Q = s.P @ basis(d).T * (size / s.diam); f = max(1, size // 88); i, j = (n / 2 - Q[:, 1]).astype(int), (n / 2 + Q[:, 0]).astype(int); ok = (i >= 0) & (i < n) & (j >= 0) & (j < n); k = i[ok] * n + j[ok]; z = Q[ok, 2]
        Z = np.full(n * n, -1e9); np.maximum.at(Z, k, z); Z = Z.reshape(n, n); C = np.bincount(k, minlength=n * n).reshape(n, n)
        for _ in range(f):                                # fill pinholes from the 8 neighbours
            p = np.pad(Z, 1, constant_values=-1e9); st = np.stack([p[1 + a:n + 1 + a, 1 + b:n + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)]); full = (st > -1e8).sum(0); m = (Z < -1e8) & (full >= 5); Z[m] = np.where(st > -1e8, st, 0).sum(0)[m] / full[m]
        on = Z > -1e8; dep = blur(np.where(on, Z, Z[on].min()), sm); rel = blur(np.where(on, Z, Z[on].mean()), sm)
        return np.stack([dep, blur(np.log1p(C), sm), rel, edges(dep)])


class Picture:
    def __init__(s, im):
        s.im = im; g = blur(im.mean(2), 2.5); s.ch = [g] + [blur(im[..., c], 2.5) for c in range(3)] + [edges(g)]; s.ch = np.stack(s.ch)

    def turn(s, side, ang, mir, n, dx=0, dy=0):
        """The 5 channels drawn on an n x n canvas with the given side, turn and mirroring, and the square they cover."""
        y, x = np.mgrid[:n, :n] + .5; x, y = (x - n / 2 - dx) * 250 / side, (y - n / 2 - dy) * 250 / side; a = np.radians(ang); u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
        if mir: u = -u
        u, v = u + 125, v + 125; M = (u >= 0) & (u < 250) & (v >= 0) & (v < 250); w = max(1, int(250 / side)); T = np.zeros((5, n, n)); T[:, M] = s.sm(w)[:, v[M].astype(int), u[M].astype(int)]; return T, M

    def sm(s, w):
        c = s.__dict__.setdefault("cache", {})
        if w not in c: c[w] = s.ch if w < 2 else np.stack([blur(a, w / 2) for a in s.ch])
        return c[w]


def templates(pic):
    """Fourier transforms of every size, turn and mirror image."""
    out = []
    for sc in SIZES:
        T = []; Mf = []
        for m in (0, 1):
            for t in TURNS:
                a, M = pic.turn(sc * D, t, m, N); k = M.sum(); a = np.where(M, a - a[:, M].mean(1)[:, None, None], 0); a /= np.sqrt((a ** 2).sum((1, 2)))[:, None, None] + 1e-9; T.append(np.conj(np.fft.rfft2(a)).astype(np.complex64)); Mf.append((np.conj(np.fft.rfft2(M.astype(float))).astype(np.complex64), k))
        out.append((np.stack(T), np.stack([m[0] for m in Mf[:9]]), np.array([m[1] for m in Mf[:9]])))
    return out


PI = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4]; MI = [0, 1, 2] * 4 + [3]
W = np.r_[0:SH + 1, N - SH:N]


def one_view(V, tem, top):
    """Best poses for one view: for each kind the best (score, size, turn+mirror, dy, dx)."""
    V = V.astype(np.float32); F = np.fft.rfft2(V); F2 = np.fft.rfft2(V * V); best = np.zeros((13, 5))
    for si, (T, M, k) in enumerate(tem):
        win = lambda X: np.fft.irfft(np.fft.ifft(X, axis=-2)[..., W, :], n=N, axis=-1)[..., W]
        m1, m2 = win(F[None] * M[:, None]), win(F2[None] * M[:, None]); var = np.maximum(m2 - m1 ** 2 / k[:, None, None, None], 1e-6); full = (V ** 2).sum((1, 2)) - V.sum((1, 2)) ** 2 / N ** 2
        sd = np.sqrt(np.maximum(var, .15 * full[None, :, None, None]))         # a window that holds little of the shape can't win
        for q in range(13):
            c = win(T[:, PI[q]] * F[MI[q]]) / sd[np.arange(72) % 9, MI[q]]; i = np.abs(c).argmax(); v = c.ravel()[i]
            if abs(v) > abs(best[q, 0]): t, y, x = np.unravel_index(i, c.shape); g = lambda a: W[a] if W[a] <= SH else W[a] - N; best[q] = v, si, t, g(y), g(x)
    return best


def coarse(pic, views, pool):
    tem = templates(pic); return np.stack(list(pool.map(lambda V: one_view(V, tem, 1), views)))         # views x kinds x 5


def ncc(a, b, M): a, b = a[M] - a[M].mean(), b[M] - b[M].mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))


def refine(pic, shape, dirs, B, q, seed=0, top=6, steps=160, big=88, n=176):
    """Climb from the best coarse poses in drawings twice as fine."""
    o = np.argsort(-np.abs(B[:, q, 0]))[:top]; res = []; r = np.random.default_rng(seed)
    def sc(p):
        V = shape.maps(p[:3], big, n, 1.5)[MI[q]]; T, M = pic.turn(p[3] * big, p[4], p[7], n, p[5] * big, p[6] * big); return ncc(T[PI[q]], V, M)
    for v in o:
        _, si, t, dy, dx = B[v, q]; p = np.r_[dirs[v], SIZES[int(si)], TURNS[int(t) % 36], dx / D, dy / D, int(t) // 36]; e = sc(p); sg = np.sign(e) or 1
        for i in range(steps):
            w = .985 ** i; z = p + np.r_[r.normal(0, .08 * w, 3), r.normal(0, .05 * w), r.normal(0, 5 * w), r.normal(0, .02 * w, 2), 0] * (r.random(8) < .6); z[:3] /= np.linalg.norm(z[:3]); z[3] = np.clip(z[3], .5, 1.4)
            if (x := sc(z)) * sg > e * sg: p, e = z, x
        res.append((e, p))
    return max(res, key=lambda a: abs(a[0]))


def run(out, jobs, threads):
    dirs = sphere(NV); pool = ThreadPoolExecutor(threads); fh = open(out, "a"); last = None
    for pn, pic, sn, shape in jobs:
        t0 = time.time()
        if last is not shape: views = list(pool.map(shape.maps, dirs)); last = shape
        B = coarse(pic, views, pool); R = list(pool.map(lambda q: refine(pic, shape, dirs, B, q), range(13)))
        for q in range(13): fh.write(f"{pn}\t{sn}\t{KINDS[q]}\t{np.abs(B[:, q, 0]).max():.4f}\t{R[q][0]:.4f}\t" + ",".join(f"{x:.4f}" for x in R[q][1]) + "\n")
        fh.flush(); b = max(range(13), key=lambda q: abs(R[q][0])); print(f"{pn} on {sn}: {KINDS[b]} {R[b][0]:.3f}   {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    import pics
    out, mode, th = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5
    if os.path.exists(out): os.remove(out)
    open(out, "w").write("picture\tshape\tkind\tcoarse\trefined\tdirection x,y,z / size / turn / shift x,y / mirrored\n"); P = {k: Picture(v) for k, v in pics.short(pics.pictures()).items()}
    if mode == "main":
        S = {k: Shape(v) for k, v in pics.short(pics.shapes()).items()}
        run(out, [(p, P[p], "DUAL", S["DUAL"]) for p in P] + [("LOCK", P["LOCK"], s, S[s]) for s in S if s != "DUAL"], th)
    elif mode == "test": S = Shape(pics.planted(P["LOCK"].im, .3, 0)); run(out, [(p, P[p], "planted .3", S) for p in ("LOCK", "B rings 0", "A golden")], th)
    elif mode == "planted-hard": S = Shape(pics.planted(P["LOCK"].im, .5, 0)); run(out, [(p, P[p], "planted 0.5 0", S) for p in ("LOCK", "A cfo", "A harvest top right", "A brill", "A clean", "A rapid", "A stem")], th)
    else:
        for nz in (0, .3, .5, .7):
            for seed in range(2):
                S = Shape(pics.planted(P["LOCK"].im, nz, seed)); run(out, [(p, P[p], f"planted {nz} {seed}", S) for p in ["LOCK"] + ([f"B rings {i}" for i in range(4)] if nz >= .5 and seed == 0 else [])], th)
