"""Second check of FOND's closed body, own program: nothing is imported from the project. Marks in CHECKS.txt. Run: python3 own.py [cost of leaving a square out, 3 if not given]      needs numpy, scipy, numba"""
import sys, pathlib, itertools, numpy as np, numba as nb
from scipy.ndimage import distance_transform_edt, map_coordinates
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]; N = 64; BLACK = np.array([1.25, 1.5, 1.4])
# ---- the order: edges (axis, grid corner at the low end) as Remesh visits them, written as geometry
def order(depth=6):
    out = []; ax3 = (0, 1, 2)
    def step(p, a, h): q = list(p); q[a] += h; return tuple(q)
    def edge(p, a, s):                                    # line of length s from corner p along a: its low half first
        if s == 1: out.append((a,) + p); return
        edge(p, a, s // 2); edge(step(p, a, s // 2), a, s // 2)
    def face(p, a, s):                                    # square of side s at corner p, across a: four quarters, then the four lines inside
        if s == 1: return
        h = s // 2; fast = (a + 2) % 3; slow = (a + 1) % 3
        for i in (0, 1):
            for j in (0, 1): face(step(step(p, slow, i * h), fast, j * h), a, h)
        for d in FACE_LINES[a]:                           # direction of the line, the other direction, first or second half
            along, other, k = d; edge(step(step(p, other, h), along, k * h), along, h)
    def cell(p, s):
        if s == 1: return
        h = s // 2
        for x in (0, 1):
            for y in (0, 1):
                for z in (0, 1): cell((p[0] + x * h, p[1] + y * h, p[2] + z * h), h)
        for a in ax3:                                     # the four inner squares across each axis
            fast = (a + 2) % 3; slow = (a + 1) % 3
            for i in (0, 1):
                for j in (0, 1): face(step(step(step(p, a, h), slow, i * h), fast, j * h), a, h)
        for a in ax3:                                     # the two inner lines along each axis
            o = [x for x in ax3 if x != a]; q = step(step(p, o[0], h), o[1], h); edge(q, a, h); edge(step(q, a, h), a, h)
    cell((0, 0, 0), 2 ** depth); return np.array(out, np.int32)
FACE_LINES = {a: [(d, [x for x in range(3) if x not in (a, d)][0], k) for d in [x for x in range(3) if x != a] for k in (0, 1)] for a in range(3)}
# ---- FOND's colors: each is held 7 or 8 frames; color k begins after frame 7.5 k
def colors():
    out = []
    for v in range(8):
        f = np.fromfile(ROOT / f"viewer/composites/series/fond-{v}.rgb", np.uint8).reshape(-1, 3)
        for k in range(5700): a = int(7.5 * k) + 1; out.append(np.median(f[a + 1:min(int(7.5 * (k + 1)) + 1, len(f))], 0))
    return np.array(out)
# ---- the body
RINGS = [[np.array([[0 if b == a else (s if b == (a + 1) % 3 else t) for b in range(3)] for s, t in ((0, 0), (1, 0), (1, 1), (0, 1))])] for a in range(3)]
def read_body():
    """the .obj gives points up to 0.75 of a box from the middle of their box; the boxes follow from the rule that every square is a ring of four boxes round one edge"""
    V = []; F = []
    for l in open(HERE.parent / "fond-closed.obj"):
        if l[:2] == "v ": V.append([float(x) for x in l.split()[1:]])
        if l[:2] == "f ": F.append([int(x) - 1 for x in l.split()[1:]])
    V = np.array(V); dom = [{t: sum((v - np.array(t) - .5) ** 2) for t in itertools.product(*[[x for x in range(int(a) - 1, int(a) + 2) if abs(a - x - .5) < .7601] for a in v])} for v in V]
    ring = [Q - Q[0] for a in range(3) for w in (1, -1) for r in range(4) for Q in [np.roll(RINGS[a][0][::w], r, 0)]]; ring = [[tuple(int(x) for x in q) for q in Q] for Q in ring]; at = [[] for _ in V]
    for j, f in enumerate(F): [at[v].append(j) for v in f]
    def tidy(todo):                                       # a box stays possible for a corner only if each of its squares can be completed with it
        todo = set(todo)
        while todo:
            f = F[todo.pop()]; seen = [set() for _ in f]
            for t in dom[f[0]]:
                for Q in ring:
                    q = [tuple(a + b for a, b in zip(t, d)) for d in Q]
                    if all(x in dom[v] for x, v in zip(q, f)): [z.add(x) for z, x in zip(seen, q)]
            for v, z in zip(f, seen):
                if len(z) < len(dom[v]):
                    dom[v] = {x: dom[v][x] for x in z}; todo.update(at[v])
                    if not z: raise ValueError("no box left")
    tidy(range(len(F))); free = sum(len(d) > 1 for d in dom)
    while True:                                           # what is still open: the clearest corner takes its nearest box
        o = [(sorted(d.values())[1] - min(d.values()), v) for v, d in enumerate(dom) if len(d) > 1]
        if not o: break
        v = max(o)[1]; t = min(dom[v], key=dom[v].get); old = list(dom)
        dom[v] = {t: 0.}
        try: tidy(at[v])
        except ValueError: dom[:] = old; del dom[v][t]; tidy(at[v])
    box = np.array([next(iter(d)) for d in dom]); E = []
    for f in F: B = box[f]; E.append((int(np.argmin(np.ptp(B, axis=0))), *B.max(0)))
    return np.array(E), free
def inside_of(E):                                         # grid corners inside, by counting crossings along each of the three axes
    r = []
    for a in range(3):
        X = np.zeros((65, 65, 65), int); q = E[E[:, 0] == a, 1:].copy(); q[:, a] += 1; np.add.at(X, tuple(q.T), 1); r.append(np.cumsum(X, a) % 2 == 1)
    return r
def edges_of(I):
    out = []
    for a in range(3): d = np.diff(I.astype(np.int8), axis=a); q = np.argwhere(d != 0); out.append(np.column_stack([np.full(len(q), a), q, d[tuple(q.T)]]))
    return np.concatenate(out)
OR = order(); RANK = np.full((3, 65, 65, 65), -1, np.int32); RANK[tuple(OR.T)] = np.arange(len(OR))
def body_list(I):                                         # squares of a body in Remesh's order: middles of their four boxes in a ring, and kind = axis and side
    E = edges_of(I); r = RANK[tuple(E[:, :4].T)]; assert (r >= 0).all(); E = E[np.argsort(r)]; P = np.empty((len(E), 4, 3))
    for a in range(3): m = E[:, 0] == a; P[m] = E[m, 1:4][:, None] + RINGS[a][0] - np.array([0 if b == a else 1 for b in range(3)]) + .5
    return E, P, E[:, 0] * 2 + (E[:, 4] > 0)
WAYS = np.array([np.roll(np.arange(4)[::w], r) for w in (1, -1) for r in range(4)]); SIX = np.array([0, 1, 2, 2, 3, 0])
@nb.njit(cache=False)
def costs(P, kind, way, U, ok, WAYS, SIX, band, cap):
    K = len(P); T = len(U); C = np.zeros((K, 2 * band + 1)); D = P.copy()
    for k in range(K):
        for j in range(4): D[k, j] /= np.sqrt((P[k, j] ** 2).sum())
    for k in range(K):
        for b in range(2 * band + 1):
            i = k * T // K + b - band
            if i < 0 or i >= T: C[k, b] = 1e9; continue
            best = 1e9
            for w in range(8):
                if way[kind[k]] >= 0 and way[kind[k]] != w: continue
                t = 0.
                for q in range(6):
                    if ok[i, q]: d = D[k, WAYS[w, SIX[q]]] - U[i, q]; t += min((d ** 2).sum() / 1.2e-4, cap)
                best = min(best, t)
            C[k, b] = best
    return C
@nb.njit(cache=False)
def align(C, T, band, sk, si):                            # C[k,b]: cost of square k of the body with number i = kT/K + b - band
    K = len(C); W = 2 * band + 1; A = np.full((K + 1, T + 1), np.float32(1e9)); M = np.zeros((K + 1, T + 1), np.int8); A[0, 0] = 0
    for i in range(1, T + 1):
        if i < band: A[0, i] = i * si; M[0, i] = 2
    for k in range(1, K + 1):
        c0 = (k - 1) * T // K
        for i in range(max(0, c0 - band), min(T, c0 + band) + 1):
            b = A[k - 1, i] + sk; m = 1
            if i > 0:
                x = A[k, i - 1] + si
                if x < b: b = x; m = 2
                j = i - 1 - c0 + band
                if 0 <= j < W:
                    x = A[k - 1, i - 1] + C[k - 1, j]
                    if x < b: b = x; m = 3
            A[k, i] = b; M[k, i] = m
    who = np.full(T, -1); k = K; i = T
    while k > 0 or i > 0:
        m = M[k, i] if k > 0 or i > 0 else 0
        if m == 3: k -= 1; i -= 1; who[i] = k
        elif m == 1: k -= 1
        elif m == 2: i -= 1
        else: break
    return who, A[K, T]
def errors(who, P, kind, way, U, ok):                     # angle in degrees of every usable color whose square has a partner
    i = np.where(who >= 0)[0]; k = who[i]; Q = P[k][np.arange(len(k))[:, None], WAYS[way[kind[k]]][:, SIX]]; Q = Q / np.linalg.norm(Q, axis=2, keepdims=True)
    return np.degrees(2 * np.arcsin(np.linalg.norm(Q - U[i], axis=2) / 2))[ok[i]], i
SKIP = 3.
def match(I, U, ok, band=100):
    E, P, kind = body_list(I); P = P - BLACK; way = np.full(6, -1)
    who, _ = align(costs(P, kind, way, U, ok, WAYS, SIX, band, 6.), len(U), band, SKIP, SKIP)
    i = np.where(who >= 0)[0]; k = who[i]; D = P / np.linalg.norm(P, axis=2, keepdims=True)
    for t in range(6):
        m = kind[k] == t; s = [np.minimum(((D[k[m]][:, WAYS[w][SIX]] - U[i[m]]) ** 2).sum(2), 1e-3)[ok[i[m]]].sum() for w in range(8)]; way[t] = int(np.argmin(s)) if m.any() else 0
    who, tot = align(costs(P, kind, way, U, ok, WAYS, SIX, band, 6.), len(U), band, SKIP, SKIP); e, i = errors(who, P, kind, way, U, ok); lit = ok.any(1)
    return dict(E=E, P=P, kind=kind, way=way, who=who, e=e, cost=tot, share=(who >= 0)[lit].mean(), n=len(E))
def usable(c): ok = (c >= 12).all(1); return (c / np.linalg.norm(c, axis=1, keepdims=True).clip(1e-9)).reshape(-1, 6, 3), ok.reshape(-1, 6)
def body():
    E, split = read_body(); r = inside_of(E); assert (r[0] == r[1]).all() and (r[0] == r[2]).all(); return r[0], split
def say(t, r): print(f"{t:44s} {r['n']:6d} {r['share']:7.3f} {np.median(r['e']):8.2f} {np.mean(r['e'] < 1.1):8.3f} {r['cost']:10.0f}", flush=True)
if __name__ == "__main__":
    if len(sys.argv) > 1: SKIP = float(sys.argv[1])
    c = colors(); U, ok = usable(c); print("usable colors", ok.sum(), "| edges in the order", len(OR), "| all different", len(np.unique(OR, axis=0)) == len(OR))
    I, split = body(); print("body from the .obj: grid corners inside", I.sum(), "| corners with more than one possible box, settled by the nearest", split)
    print("\n1. error in degrees between colors and the middles of their boxes\n" + " " * 44 + "squares matched   median  <1.1 deg  total cost"); R = match(I, U, ok); say("published body", R); print("   way round, by axis and side:", R["way"], "| list squares left out", int((R["who"] < 0).sum()))
    print("   mean error %.2f, nine tenths under %.2f; median by video" % (R["e"].mean(), np.percentile(R["e"], 90)), [round(float(np.median(errors(np.where((np.arange(7600) // 950) == v, R["who"], -1), R["P"], R["kind"], R["way"], U, ok)[0])), 2) for v in range(8)])
    print(" alignment kept, list moved")
    for s in (1, 2, 5, 50):
        for z in (s, -s): w = np.full(7600, -1); a = np.arange(max(0, z), min(7600, 7600 + z)); w[a] = R["who"][a - z]; e, _ = errors(w, R["P"], R["kind"], R["way"], U, ok); print(f"   by {z:+d}: median {np.median(e):.2f}, under 1.1 degrees {np.mean(e < 1.1):.3f}", flush=True)
    print(" aligned anew"); say("list backward", match(I, U[::-1], ok[::-1])); turns = []
    for p in itertools.permutations(range(3)):
        for f in itertools.product((0, 1), repeat=3):
            if p == (0, 1, 2) and f == (0, 0, 0): continue
            J = np.transpose(I, p); J = np.flip(J, [a for a in range(3) if f[a]]) if any(f) else J; r = match(J, U, ok); det = round(np.linalg.det(np.eye(3)[list(p)])) * (-1) ** sum(f); turns.append((np.median(r["e"]), "turned" if det > 0 else "mirrored", p, f, r))
    for kind_ in ("turned", "mirrored"): t = [x for x in turns if x[1] == kind_]; b = max(t, key=lambda x: x[4]["share"]); m = min(t, key=lambda x: x[0]); say(f"{kind_}, {len(t)} ways: smallest median", m[4]); say(f"{kind_}: most squares matched", b[4])
    S = distance_transform_edt(I) - distance_transform_edt(~I); S = S - np.sign(S) * .5; G = np.stack(np.meshgrid(*[np.arange(65.)] * 3, indexing="ij")); B = BLACK.reshape(3, 1, 1, 1)
    for s in (1, .99, 1.01, .97, 1.03, .9, 1.1): J = map_coordinates(S, (G - B) / s + B, order=1, mode="nearest") > 0; J[[0, -1]] = J[:, [0, -1]] = J[:, :, [0, -1]] = False; say(f"same rays, distances times {s}", match(J, U, ok))
    for s in (1, 2): J = np.roll(I, (s,) * 3, (0, 1, 2)); say(f"moved {s} box(es) away from black in all three", match(J, U, ok))
    # 1d: corners shared by squares far apart in the list
    who, P, kind, way = R["who"], R["P"], R["kind"], R["way"]; at = {}
    for i in np.where(who >= 0)[0]:
        k = who[i]
        for q in range(4):
            z = [j for j in range(6) if SIX[j] == q and ok[i, j]]
            if z: v = U[i, z].mean(0); at.setdefault(tuple(P[k, WAYS[way[kind[k]], q]] + BLACK), []).append((i, v / np.linalg.norm(v)))
    d = []; q0 = []; rng = np.random.default_rng(0)
    for b, l in at.items():
        for (i, u), (j, v) in itertools.combinations(l, 2):
            if abs(i - j) > 50: d.append(np.degrees(np.linalg.norm(u - v))); x, y = np.array(b) - BLACK + rng.uniform(-.5, .5, (2, 3)); q0.append(np.degrees(np.linalg.norm(x / np.linalg.norm(x) - y / np.linalg.norm(y))))
    print(f"\n1d. pairs of squares more than 50 numbers apart that share a corner: {len(d)}; their two directions differ by {np.median(d):.2f} degrees (median); two random points of the same boxes {np.median(q0):.2f}")
