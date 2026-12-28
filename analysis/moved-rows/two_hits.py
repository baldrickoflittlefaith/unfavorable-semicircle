"Change 6: GOLDEN's strip and HARVEST's bottom panel.   PY -B analysis/moved-rows/two_hits.py WORK > .../two_hits.txt"
import sys, pickle; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
D = pickle.load(open(sys.argv[1] + "/all.pkl", "rb")); P = load()
def steep(a, k, seed=1):
    "found shifts against the smooth rival at the best slant; all on parts not used"
    z, m = prepare(a) if k[:4] != "dots" else onoff(a); dots = k[:4] == "dots"; sd, al = SET[k.split()[-1]]; al = max(al, 1.) if dots else al; R, W = m.shape; S = min(60, W // 4); S = min(S, 30) if dots else S; p = parts(W, np.random.default_rng(seed)); G = {x: 0 for x in "0fs"}; L = {x: [] for x in "0fs"}; K = []
    for i in range(4):
        A = Side(z, m, (p != i).astype(np.float32), sd, al, S, dots); B = Side(z, m, (p == i).astype(np.float32), sd, al, S, dots, p * 0 + 1); f = A.find(seed + 10 * i, 20); b = None
        for sl in np.arange(-8, 8.01, .25):
            e = np.round(sl * (np.arange(R) - R // 2)).astype(np.int64); fit(A.Z, A.M, A.Zs, A.Ms, A.wt, A.S, A.P, e, 12, .5, 1, 0, A.bg, 1, A.dens); q = gain(A.judge(e), dots).sum()
            if b is None or q > b[0]: b = (q, float(sl), e)
        K.append(b[1])
        for x, w in (("0", f * 0), ("f", f), ("s", b[2])): j = B.judge(w); G[x] = G[x] + gain(j, dots); L[x].append(j)
    L = {x: like(np.concatenate(y), dots) for x, y in L.items()}; return f"likeness unmoved {L['0']:.3f}, found {L['f']:.3f}, smooth at slants {K} {L['s']:.3f}; z found over smooth {zed(G['f'], G['s'], R):.1f}, smooth over unmoved {zed(G['s'], G['0'], R):.1f}"
a = P["GOLDEN strip, first"]; g = np.random.default_rng(3); h, w = a.shape[:2]; y, x = np.mgrid[:h, :w]
made = np.zeros((h, w, 3), np.int16); made[g.random((h, w)) < .05 + .35 * (((x - 1.5 * y) % 70) < 20)] = 255; made[a[..., 0] < 0] = -1
for n, b in (("GOLDEN strip", a), ("made strip, not moved", made)):
    for q, c in (("all rows", b), ("even rows", b[::2]), ("odd rows", b[1::2])):
        for k in ("middle", "coarse"): print(f"{n}, {q}, {k}: {steep(c, k)}", flush=True)
a = P["HARVEST bottom"]; print("HARVEST bottom, shapes alone"); z, m = onoff(a); p = parts(a.shape[1], np.random.default_rng(1))
for M in (1, 2, 5): d = g.integers(-M, M + 1, len(a)); o = test(move(a, d), settings={"fine": SET["fine"]}, folds=(0, 1), orders=40)["dots fine"]; print(f"  moved by up to {M}: {line({'dots fine': o})}; shifts right within 0: {np.mean(abs((o['d'][0] - slow(o['d'][0])) - (d - slow(d))) <= 0):.2f}", flush=True)
A = Side(z, m, m[0] * 0 + 1, 1.5, 1., 30, True); j0 = gain(A.judge(np.zeros(len(a), int)), True)
for i, f in enumerate(D["HARVEST bottom", "rows"]["real"]["fine"]["d"]): q = f - slow(f); s = gain(A.judge(q), True); print(f"  the colours' quick shifts ({i + 1}) used on the shapes: z against no shift {zed(s, j0, len(a)):.1f}; the same turned round {zed(gain(A.judge(-q), True), j0, len(a)):.1f}; in another order {zed(gain(A.judge(g.permutation(q)), True), j0, len(a)):.1f}")
zc, mc = prepare(a); C = Side(zc, mc, mc[0] * 0 + 1, 1.5, 0., 60); y = zc[0]
for dy in (1, 2): print(f"  colours, {dy} down, inside lit places:", " ".join("%+d: %.3f" % (v, np.mean([np.corrcoef(zc[c][dy:, 8 + v:692 + v][w], zc[c][:-dy, 8:692][w])[0, 1] for c in range(3) for w in [(z[0][dy:, 8 + v:692 + v] > 0) & (z[0][:-dy, 8:692] > 0)]])) for v in range(-6, 7)))
