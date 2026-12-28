"""Do rings of 32 faces lie on an edge of the half cube? Functions, and "python rings.py gate": known and planted cases only.
"python rings.py known" gives the first look at the known cases from which the marks in CHECKS.txt were set. import does nothing."""
import sys; sys.path[:0] = ["analysis/stem-rings"]
from half import *
from joins import rigid
from scipy.optimize import linear_sum_assignment as lsa
A1, NAMES = 29055, ["first side", "second side"]
class Frame:
    """the pose of the half cube, from its own 3,328 squares and nothing else"""
    def __init__(s, c=None):
        s.c = corners(groups()) if c is None else c
        s.X, s.M, s.f, s.d, s.P, s.F = pose(s.c); s.Q = s.f(s.P); s.g = [rigid(s.X[k].reshape(-1, 3), s.c[k * R + A0:k * R + A0 + 3328].reshape(-1, 3)) for k in range(3)]
        e = open_edges(half()[1]); s.loops = {}; seen = []
        for k in range(16):                              # sixteen copies of the open edge, eight different ones
            v = s.Q[e + 209 * k]
            if not any(np.abs(v - w).max() < 1e-6 for w in seen): seen.append(v); s.loops[k] = v
    def take(s, a, n=32):
        """squares of three rounds, turned back with the pose of the half cube only -> (round, square, corner, 3)"""
        return np.array([s.g[k](s.c[k * R + a:k * R + a + n].reshape(-1, 3)).reshape(n, 4, 3) for k in range(3)])
def side(Y, w): return (Y[:, :, w] + Y[:, :, (w + 1) % 4]) / 2              # middles of one of the four sides
def noise(S): return float(np.sqrt(S.var(0, ddof=1).sum(1).mean() / len(S)))
def free(S, E):
    """best one-to-one laying of 32 middles on 32 edge middles -> typical miss in levels, partner of each"""
    C = ((S[:, None] - E[None]) ** 2).sum(2); i, j = lsa(C); return float(np.sqrt(C[i, j].mean())), j
def table(Y, loops):
    """for each side of the squares and each loop: miss / noise of that side"""
    T = np.zeros((4, len(loops)))
    for w in range(4):
        S = side(Y, w); s = noise(S)
        for l, E in enumerate(loops.values()): T[w, l] = free(S.mean(0), E.mean(1))[0] / s
    return T
def moved(E, rng, kind):
    """a loop pushed one radius away in a random direction, or turned by 90 degrees about a random axis in its plane"""
    m = E.mean((0, 1)); r = np.sqrt(((E.mean(1) - m) ** 2).sum(1).mean()); v = np.linalg.svd(E.mean(1) - m)[2]
    if kind == "pushed": u = rng.normal(size=3); return E + r * u / np.linalg.norm(u)
    a = rng.uniform(0, 2 * np.pi); u = np.cos(a) * v[0] + np.sin(a) * v[1]; K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return (E - m) @ (np.eye(3) + K + K @ K).T + m
def film(Z, rng, sd, lag=0.8):
    """what the video does to squares Z (n, 4, 3): each round turned, short of every jump by up to 0.8 levels, noisy, rounded, and turned back"""
    out = []; m = Z.mean(1); D = np.diff(m, axis=0, prepend=m[:1]); L = np.linalg.norm(D, axis=1); back = np.where(L > 0, np.minimum(lag, L / 2) / np.maximum(L, 1e-9), 0)[:, None] * D
    for _ in range(3):
        q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; W = Z - back[:, None] + rng.normal(0, sd / 3 ** .5, Z.shape)
        out.append((np.round((W - 125) @ q + 125.) - 125) @ q.T + 125)
    return np.array(out)
def strip(E, rng, kind, step, rings=5, shuffle=False):
    """rings of 32 faces pulled out of loop E one after the other -> squares (rings, 32, 4, 3)"""
    m = E.mean((0, 1)); r = E - m; o = rng.permutation(32) if shuffle else np.arange(32)
    if kind == "move": u = rng.normal(size=3); s = np.broadcast_to(step * u / np.linalg.norm(u), E.shape)
    else: s = step * r / np.sqrt((r ** 2).sum(2).mean())                  # outward from the middle
    return np.array([np.stack([E[:, 0] + j * s[:, 0], E[:, 1] + j * s[:, 1], E[:, 1] + (j + 1) * s[:, 1], E[:, 0] + (j + 1) * s[:, 0]], 1)[o] for j in range(rings)])
if __name__ == "__main__" and sys.argv[1:] == ["known"]:
    np.set_printoptions(precision=2, suppress=True, linewidth=170); fr = Frame(); rng = np.random.default_rng(1); ks = list(fr.loops); print("different loops:", ks)
    print("KNOWN: the rims of the eight blocks (32 faces each); miss / noise by side (rows) and loop")
    for u in range(8):
        Y = fr.take(A0 + 416 * u + 384); T = table(Y, fr.loops); S = side(Y, 0); true = [next(k for k in ks if np.abs(fr.Q[open_edges(half()[1]) + 209 * j] - fr.loops[k]).max() < 1e-6) for j in (2 * u, 2 * u + 1)]
        P_ = [min(table(Y, {0: moved(fr.loops[true[0]], rng, kd)})[0, 0] for _ in range(20)) for kd in ("pushed", "turned")]
        print(f"rim {u + 1}: true loops {true}; noise of a side {[round(noise(side(Y, w)), 2) for w in range(4)]}; moved loops, least of 20, pushed and turned: {np.round(P_, 2)}\n{T}")

def score(Y, loops): return float(table(Y, loops).min())
def turned(loops, rng, push):
    """all loops together, turned at random about their common middle and pushed"""
    m = np.mean([E.mean((0, 1)) for E in loops.values()], 0); q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; q *= np.sign(np.linalg.det(q)); u = rng.normal(size=3); u *= push / np.linalg.norm(u)
    return {k: (E - m) @ q + m + u for k, E in loops.items()}
def chance(rs, loops, rng, n=1000):
    """share of moves of the half cube that score as low as in place; rs: list of rings, all may be used -> score in place, share, quantiles"""
    pre = [(side(Y, w).mean(0), noise(side(Y, w))) for Y in rs for w in range(4)]
    def low(L): return min(free(S, E.mean(1))[0] / s for S, s in pre for E in L.values())
    a = low(loops); b = np.array([low(turned(loops, rng, 2.0)) for _ in range(n)]); return a, float((b <= a).mean()), np.percentile(b, [1, 50])
def joins5(Y):
    """five rings (round, ring, square, corner, 3): mean ratio of side w+2 of ring a on side w of ring b -> (w, a, b)"""
    J = np.zeros((4, 5, 5))
    for w in range(4):
        out, inn = [side(Y[:, a], (w + 2) % 4) for a in range(5)], [side(Y[:, a], w) for a in range(5)]
        for a in range(5):
            for b in range(5): J[w, a, b] = free(out[a].mean(0), inn[b].mean(0))[0] / np.hypot(noise(out[a]), noise(inn[b]))
    return J
def m3(J):
    n = [np.mean([J[w, a, a + 1] for a in range(4)]) for w in range(4)]; w = int(np.argmin(n)); far = np.mean([J[w, a, b] for a in range(5) for b in range(5) if a != b and b != a + 1]); return w, float(n[w]), float(far)
def m4(Y, w):
    I, O = [side(Y[:, a], w).mean((0, 1)) for a in range(5)], [side(Y[:, a], (w + 2) % 4).mean((0, 1)) for a in range(5)]; B = np.array([I[0]] + [(O[a] + I[a + 1]) / 2 for a in range(4)] + [O[4]]); t = np.c_[np.arange(6), np.ones(6)]; z = np.linalg.lstsq(t, B, rcond=None)[0]
    return float(np.sqrt(((B - t @ z) ** 2).sum(1).mean())), z[0], B
def judge(Y, loops, rng, n):
    a, p, _ = chance([Y[:, 0]], loops, rng, n); w, j, far = m3(joins5(Y)); return dict(score=a, p=p, join=j, far=far, side=w, step=m4(Y, w)[0], yes=a <= 2 and p <= .01 and j <= 2 and j < far)
def plant(loops, rng, away=False):
    L = turned(loops, rng, rng.uniform(2, 6)) if away else loops; k = list(L)[rng.integers(len(L))]; kind = ["move", "out"][rng.integers(2)]; st = rng.uniform(1.5, 8)
    Z = strip(L[k], rng, kind, st, shuffle=bool(rng.integers(2))); return film(Z.reshape(160, 4, 3), rng, 1.81).reshape(3, 5, 32, 4, 3), f"loop {k}, {kind}, step {st:.1f}"
if __name__ == "__main__" and sys.argv[1:] == ["gate"]:
    fr = Frame(); L = fr.loops; res = {}
    for name, away in (("G1 planted on a loop", False), ("G3 planted elsewhere", True)):
        rng = np.random.default_rng(3 if away else 2); n = 0; print(name)
        for i in range(20):
            Y, t = plant(L, rng, away); d = judge(Y, L, rng, 1000); n += d["yes"]; print(f"  {i + 1:2d} {t}: score {d['score']:.2f}, moved as low {d['p']:.1%}, joins {d['join']:.2f} (others {d['far']:.2f}), off equal steps {d['step']:.2f}: {'YES' if d['yes'] else 'no'}")
        res[name] = n; print(f"  called YES: {n} of 20", flush=True)
    rng = np.random.default_rng(4); n = 0; print("G2 known rims")
    for u in range(8): a, p, q = chance([fr.take(A0 + 416 * u + 384)], L, rng); n += a <= 2 and p <= .01; print(f"  rim {u + 1}: score {a:.2f}, moved as low {p:.1%}; moved, 1st in 100 and middle: {q.round(2)}")
    print(f"  met: {n} of 8", flush=True); g2 = n; n = 0; m = 0; v = []
    pool = np.r_[7:A0 - 32, 29300:R - 32]
    for a in rng.choice(pool, 200, replace=False):
        Y = fr.take(a); s = score(Y, L); v.append(s)
        if s <= 2: m += 1; n += chance([Y], L, rng)[1] <= .01
    print(f"G4 other stretches of STEM: score least {min(v):.2f}, middle {np.median(v):.2f}; at most 2.0: {m} of 200; M1 and M2 met: {n} of 200")
    ok = [res["G1 planted on a loop"] >= 19, g2 == 8, res["G3 planted elsewhere"] <= 1, n <= 10]; print("GATE", dict(zip(("G1", "G2", "G3", "G4"), ok)), "PASSED" if all(ok) else "FAILED")
