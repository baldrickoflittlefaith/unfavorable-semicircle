"""Shared: planted solids, DUAL's sampling, the video errors, the measure.  The marks are in CHECKS.txt.  Run from the project folder."""
import csv, os, sys
import numpy as np
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", d) for d in ("dual-solid", "dual-faces")]
_argv, sys.argv = sys.argv, ["x", "."]      # decode.py wants an argument when it is loaded
import solid as field_program
from decode import rgb
from ourvideo import send
from work import SIDE, box, unit
sys.argv = _argv

H = field_program.h = SIDE / 256            # Remesh at depth 8
DENSITY = 197120 / 109330                   # DUAL's triangles on a square level (dual-solid/solid-d.txt)
SIZES, EDGE, LEAST = (3, 4, 5), 6, 36
ORG = np.array([-8.0, -8.0, -8.0]) + np.array([.21, .37, .13]) * H
SHAPE = (277, 277, 146)
X, Y = [ORG[a] + H * np.arange(SHAPE[a]) for a in (0, 1)]
Z = ORG[2] + H * np.arange(SHAPE[2])


# ---------------------------------------------------------------- the measure
def solid(points, c):
    """as in dual-raw/depths.py"""
    g = np.zeros((256 // c + 8,) * 3, bool)
    q = points // c + 4
    g[q[:, 0], q[:, 1], q[:, 2]] = 1
    return nd.binary_fill_holes(nd.binary_closing(g, nd.generate_binary_structure(3, 3), iterations=1))


def pieces_met(s, axis):
    s = np.moveaxis(s, axis, 2)
    return (np.diff(np.pad(s, ((0, 0), (0, 0), (1, 1))).astype(np.int8), axis=2) == 1).sum(2)


def lasting(counts):
    """counts: for each cube size the number of pieces met. Gives the kept squares, their area, the largest area, the silhouette"""
    p = np.arange(256)
    big = [n[np.ix_(p // c + 4, p // c + 4)] for c, n in zip(SIZES, counts)]
    whole = np.all([b >= 1 for b in big], 0)
    away = nd.distance_transform_edt(np.pad(whole, 1))[1:-1, 1:-1] > EDGE
    lab, n = nd.label(np.all([b >= 2 for b in big], 0) & away)
    size = np.bincount(lab.ravel(), minlength=n + 1)
    size[0] = 0
    keep = size >= LEAST
    return keep[lab], int(size[keep].sum()), int(size.max()), whole


def measure(points, axes=(2, 0, 1)):
    u = np.unique(points, axis=0)
    s = [solid(u, c) for c in SIZES]
    return {a: lasting([pieces_met(x, a) for x in s]) for a in axes}


def held_out(points):
    """even triangles make the two reliefs, odd ones are scored: share more than 6 levels inside"""
    t = points[:len(points) // 3 * 3].reshape(-1, 3, 3)
    s = solid(np.unique(t[::2].reshape(-1, 3), axis=0), 3)
    hull = np.maximum.accumulate(s, 2) & np.maximum.accumulate(s[:, :, ::-1], 2)[:, :, ::-1]
    deep = nd.distance_transform_edt(np.pad(hull, 1))[1:-1, 1:-1, 1:-1] > 2.5     # 2.5 cubes from the first empty middle: over 6 levels from the skin
    q = t[1::2].reshape(-1, 3) // 3 + 4
    return float(deep[tuple(q.T)].mean())


# ---------------------------------------------------------------- planted solids
def thicknesses():
    rows = list(csv.DictReader(open(os.path.join(HERE, "..", "dual-raw", "dual-pieces-raw.tsv")), delimiter="\t"))
    layer = lambda f: 0 if f < 25 else 1 if f < 47 else 2 if f < 75 else 3
    out = [[], [], [], []]
    for r in rows:
        out[layer(int(r["front"]))].append(max(5, int(r["thickness"])))
    return out


def pieces(seed):
    """each piece: distance inside its outline, front, back (all over the X, Y grid)"""
    r = np.random.default_rng(seed)
    T = thicknesses()
    x, y = np.meshgrid(X, Y, indexing="ij")
    out = []

    def blob(cx, cy, radius, flat=1.0, wave=.12):
        a = r.uniform(0, np.pi)
        u, v = (x - cx) * np.cos(a) + (y - cy) * np.sin(a), (-(x - cx) * np.sin(a) + (y - cy) * np.cos(a)) / flat
        w = np.arctan2(v, u)
        return np.hypot(u, v) < radius * (1 + wave * np.sin(3 * w + r.uniform(0, 6)) + wave * np.sin(5 * w + r.uniform(0, 6)))

    def spike(angle, start, end, width):
        dx, dy = x - 124, y - 132
        u, v = dx * np.cos(angle) + dy * np.sin(angle), -dx * np.sin(angle) + dy * np.cos(angle)
        return (u > start) & (u < end) & (np.abs(v) < width * (end - u) / (end - start))

    def add(mask, layer):
        front = (12, 34, 55, 81)[layer] + r.uniform(-2, 2)
        thick = r.choice(T[layer])
        d = nd.distance_transform_edt(mask) * H - nd.distance_transform_edt(~mask) * H
        curve = 5 * np.clip(1 - d / 8, 0, 1) ** 2
        cx, cy = x[mask].mean(), y[mask].mean()
        s = r.uniform(-.15, .15, 2)
        back = np.clip(front + thick + s[0] * (x - cx) + s[1] * (y - cy), front + 5, 121)
        out.append((d, front + np.minimum(curve, thick / 3), back))

    for _ in range(4):
        add(blob(124 + r.uniform(-45, 45), 132 + r.uniform(-45, 45), r.uniform(15, 27), r.uniform(.6, 1)), 0)
    add(blob(124, 128, r.uniform(68, 80)), 1)
    for _ in range(2):
        a = r.uniform(0, 6.28)
        add(blob(124 + 70 * np.cos(a), 128 + 70 * np.sin(a), r.uniform(24, 34), r.uniform(.6, 1)), 1)
    for _ in range(5):
        a = r.uniform(0, 6.28)
        add(blob(124 + 72 * np.cos(a), 130 + 72 * np.sin(a), r.uniform(18, 38), r.uniform(.4, .9)), 2)
    n = int(r.integers(5, 7))
    for i in range(n):
        add(spike(6.283 * (i + r.uniform(-.3, .3)) / n, r.uniform(35, 60), r.uniform(100, 112), r.uniform(18, 32)), 3)
    return out


def stack_field(ps):
    f = np.full(SHAPE, -50.0, np.float32)
    for d, a, b in ps:
        np.maximum(f, np.minimum(np.minimum(Z - a[..., None], b[..., None] - Z), d[..., None]), out=f)
    return f


def relief_field(front, back, inside):
    return np.minimum(np.minimum(Z - front[..., None], back[..., None] - Z), inside[..., None]).astype(np.float32)


def hull_field(ps):
    front = np.min([np.where(d > 0, a, 999) for d, a, b in ps], 0)
    back = np.max([np.where(d > 0, b, -999) for d, a, b in ps], 0)
    m = front < 900
    inside = nd.distance_transform_edt(m) * H - nd.distance_transform_edt(~m) * H
    i = nd.distance_transform_edt(~m, return_distances=False, return_indices=True)
    return relief_field(front[tuple(i)], back[tuple(i)], inside)


def true_double(f):
    """by the model alone: square levels with a gap over 6 levels, away from the outline"""
    s = f > 0
    m = s.any(2)
    away = nd.distance_transform_edt(m) * H > EDGE
    before = np.maximum.accumulate(s, 2)
    after = np.maximum.accumulate(s[:, :, ::-1], 2)[:, :, ::-1]
    gap = before & after & ~s
    run = np.zeros(m.shape, int)
    best = run.copy()
    for k in range(s.shape[2]):
        run = np.where(gap[:, :, k], run + 1, 0)
        best = np.maximum(best, run)
    return int((away & (best * H > 6)).sum() * H * H)


# ---------------------------------------------------------------- DUAL's sampling
def sample(f, seed):
    """the corners in the order sent, three a triangle, and the area of the surface"""
    r = np.random.default_rng(1000 + seed)
    V, Q = field_program.nets(f, ORG)
    area = field_program.area(V, Q).sum()
    Q = Q[np.argsort(box(unit(V[Q].mean(1)), 8), kind="stable")]
    drop = r.random(len(V)) < 1 - DENSITY * area / (2 * len(Q))
    # each dropped corner goes to a neighbor that stays
    e = np.concatenate([Q[:, [i, (i + 1) % 4]] for i in range(4)])
    e = np.concatenate([e, e[:, ::-1]])
    e = e[drop[e[:, 0]] & ~drop[e[:, 1]]]
    e = e[r.permutation(len(e))]
    to = np.arange(len(V))
    to[e[:, 0]] = e[:, 1]
    T = to[Q][:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3)
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 2] != T[:, 0])]
    return V[T].reshape(-1, 3).astype(float), float(area)


# ---------------------------------------------------------------- the video
def film(points, scratch, seed):
    q, kb = send(os.path.join(scratch, f"v{os.getpid()}.webm"), np.repeat(points, 2, 0), 13.4, seed=seed)
    return rgb(q).reshape(-1, 2, 3).mean(1), kb


def steps(p):
    a = np.zeros((len(p), 7))
    a[1:, :3] = p[:-1] - p[1:]
    a[:-1, 3:6] = p[1:] - p[:-1]
    a[:, 6] = 1
    return a


def errors(points, scratch, seed, parts=8, length=2500, block=60):
    """errors of the whole list, learned from stretches that were really sent"""
    r = np.random.default_rng(2000 + seed)
    start = (np.linspace(0, len(points) - length, parts)).astype(int)
    p = np.concatenate([points[s:s + length] for s in start])
    got, kb = film(p, scratch, seed)
    e, a = got - p, steps(p)
    fit = np.linalg.lstsq(a, e, rcond=None)[0]
    rest = e - a @ fit
    n = len(points) // block + 1
    b = (r.integers(0, len(rest) - block, n)[:, None] + np.arange(block)).ravel()[:len(points)]
    new = steps(points) @ fit + rest[b]
    rms = lambda v: float(np.sqrt((v ** 2).sum(1).mean()))
    return new, dict(kbit=kb, sent=rms(e), made=rms(new))


whole = lambda p: np.clip(np.rint(p), 0, 255).astype(int)
