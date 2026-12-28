"""E: patterns of 3 x 3 pixels.   nice PY -B analysis/sharpened/patterns.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/patterns.txt"""
from lib import *
def hist(b): h, w = b.shape; c = sum(b[y:h - 2 + y, x:w - 2 + x].astype(int) << (3 * y + x) for y in range(3) for x in range(3)); return np.bincount(c.ravel(), minlength=512) / c.size
def one(c, K, n):
    for _ in range(n): c = q8(correlate(c, K, mode="nearest"))
    return c
def un(c, s, m, n):
    for _ in range(n): c = q8(c + m * (c - gf(c, s)))
    return c
def sources(size):
    r = np.random.default_rng(5); out = []
    for (n, s), a in photos(sys.argv[1:]).items():
        if s == 1 and min(a.shape[:2]) >= size: y, x = (a.shape[0] - size) // 2, (a.shape[1] - size) // 2; out.append((n, a[y:y + size, x:x + size, 1]))
    for k in range(6): z = gf(r.normal(size=(size, size)), 2 + 3 * k); out.append((f"random {k}", 128 + 60 * (z - z.mean()) / z.std()))
    return [(n, np.rint(np.clip(c.mean() + (c - c.mean()) * f, 0, 255))) for n, c in out for f in (1, .3, .1)]
def tests(size):
    r = np.random.default_rng(6); T = []
    for n, c in sources(size):
        L = [("9/-1", k, one(c, I3 + o8, k)) for k in (3, 4, 6, 8, 10, 15, 20, 30)] + [("5/-1", k, one(c, I3 + o4, k)) for k in (3, 4, 6, 8, 10, 15, 20, 30)] + [("unsharp", (s, m, k), un(c, s, m, k)) for s in (1, 2) for m in (1, 3) for k in (3, 6, 10)]
        L += [("edges", 8, one(c, o8, 1)), ("edges", 4, one(c, o4, 1)), ("cut", 0, c), ("noise", 0, c + r.normal(0, 60, c.shape)), ("dithered", "FS", dither(np.repeat(c[..., None], 3, 2))[..., 0]), ("dithered", "Bayer", np.where(c > (np.tile(B4, (99, 99))[:size, :size] + .5) * 16, 255, 0)), ("random", 0, np.where(r.random(c.shape) < c / 255, 255, 0))]
        for g, k, a in L:
            b = (a[3:-3, 3:-3] >= 128)
            if .1 <= b.mean() <= .9: T.append((n, g, k, hist(b)))
    return T
class J:
    def __init__(s, T): s.n = np.array([t[0] for t in T]); s.g = np.array([t[1] for t in T]); s.k = [t[2] for t in T]; s.X = np.array([t[3] for t in T]); s.G = list(dict.fromkeys(s.g)); s.r = {g: np.array([s.d(s.X[i], s.n[i])[g] for i in np.flatnonzero(s.g == g)]) for g in s.G}
    def d(s, x, leave=None): e = np.abs(s.X - x).sum(1) / 2; e = np.where(s.n == leave, 9, e) if leave else e; s.e = e; return {g: np.sort(e[s.g == g])[:3].mean() for g in s.G}
    def p(s, x, leave=None): d = s.d(x, leave); return d, {g: (s.r[g] >= d[g]).mean() for g in s.G}
yes = lambda p: p["9/-1"] >= .1 and all(v < .03 for g, v in p.items() if g != "9/-1")
def test(j, title):
    print(title, "| test pictures", len(j.n), "| family | number | right family nearest | 9/-1 fits | 9/-1 fits and all others excluded"); o = {}; ok = []
    for i in range(len(j.n)): d, p = j.p(j.X[i], j.n[i]); near = min(d, key=d.get) == j.g[i]; ok.append(near); o.setdefault(j.g[i], []).append((near, p["9/-1"] >= .1, yes(p)))
    for g, v in o.items(): print("  ", g, "|", len(v), "|", " | ".join("%.3f" % z for z in np.mean(v, 0)))
    v = np.concatenate([o[g] for g in o if g != "9/-1"]); print("   all right %.3f; all other families: 9/-1 fits %.3f, passes the rule %.3f" % (np.mean(ok), *v.mean(0)[1:]), flush=True); return o
if __name__ == "__main__":
    j = J(tests(128)); test(j, "128 x 128"); A, _ = real()["LOYAL"]; rng = np.random.default_rng(1); v = A.reshape(-1, 3); v = np.r_[v[2:], v[:2]].reshape(256, 256, 3)
    for q, (y, x) in dict(zip(("top left", "top right", "bottom left", "bottom right"), ((0, 0), (0, 128), (128, 0), (128, 128)))).items():
        Q = v[y:y + 128, x:x + 128]; mid = ((Q > 25) & (Q < 230)).any(2); L = lambda z: "%.2f" % z.mean()
        print(f"LOYAL {q} | E3 middle values: left column {L(mid[:, 0])}, right {L(mid[:, -1])}, top row {L(mid[0])}, bottom {L(mid[-1])}, next to them {L(mid[1:-1, 1])} {L(mid[1:-1, -2])} {L(mid[1, 1:-1])} {L(mid[-2, 1:-1])}, inside {L(mid[3:-3, 3:-3])}")
        for t, U in (("", Q[3:-3, 3:-3]), (", rows shuffled", rng.permutation(Q[3:-3, 3:-3], axis=0)), (", columns shuffled", rng.permutation(Q[3:-3, 3:-3], axis=1))):
            for c in range(3):
                b = U[..., c] >= 128; d, p = j.p(hist(b)); e = np.where(j.g == "9/-1", j.e, 9); near = [j.k[i] for i in np.argsort(e)[:5]]
                print(f"   {'red green blue'.split()[c]}{t} | white {b.mean():.2f} | " + ", ".join(f"{g} {d[g]:.2f}/{p[g]:.2f}" for g in j.G) + f" | nearest passes {near} | {'SHARPENED' if yes(p) else 'no'}", flush=True)
    k = J(tests(70)); test(k, "64 x 64")
    for n, (a, m) in real().items():
        if m.mean() < .999: print(n, "| lost pixels"); continue
        if n == "LOYAL": a = v
        w = f = i9 = 0
        for y in range(0, a.shape[0] - 63, 64):
            for x in range(0, a.shape[1] - 63, 64):
                Q = a[y:y + 64, x:x + 64]
                for c in range(3):
                    z = Q[..., c]; b = z >= 128
                    if ((z <= 25) | (z >= 230)).mean() < .8 or not .1 <= b.mean() <= .9: continue
                    p = k.p(hist(b))[1]; w += 1; f += yes(p); i9 += p["9/-1"] >= .1
        print(f"{n} | windows x channels measured {w} | 9/-1 fits {i9} | and all others excluded {f} | {'REPORTED' if f >= max(2, w / 4) else 'no'}", flush=True)
