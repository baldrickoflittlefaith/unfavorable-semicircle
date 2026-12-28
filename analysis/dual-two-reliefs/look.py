"""Looks added after the result (CHECKS.txt, end).  PYTHON -B look.py SCRATCH"""
import sys
from common import *
from PIL import Image

W = sys.argv[1]
DUAL = np.array(Image.open(os.path.join(HERE, "..", "dual-layers", "dual-raw-769x769.png")).convert("RGB")).reshape(-1, 3).astype(int)
load = lambda n: (lambda z: whole(z["P"] + z["e"].astype(float)))(np.load(f"{W}/{n}.npz"))
sets = {"DUAL": DUAL, "guard": load("guard")} | {f"{t} {k}": load(f"{t}-{k}") for t in ("two-relief", "stack") for k in range(1, 11)}

if "L3" not in sys.argv:
    r = np.random.default_rng(0)
    shifts = r.integers(0, 5, (12, 3))
    print("L1. Double area along blue with the cubes begun at 12 other places")
    got = {}
    for n, p in sets.items():
        if n.startswith("stack"):
            continue
        u = np.unique(p, axis=0)
        got[n] = [measure(u + s, axes=(2,))[2][1] for s in shifts]
        print("  %-14s" % n, got[n], flush=True)
    top = np.max([v for n, v in got.items() if n.startswith("two")], 0)
    print("  DUAL above the largest two-relief solid in %d of 12, middle value %g" % ((np.array(got["DUAL"]) > top).sum(), np.median(got["DUAL"])))

    print("\nL2. Square levels with two or more pieces, more than 6 levels from the outline, at each cube size by itself (3, 4, 5), and their share of the outline area")
    p256 = np.arange(256)
    for n, p in sets.items():
        u = np.unique(p, axis=0)
        out = []
        for c in SIZES:
            m = pieces_met(solid(u, c), 2)[np.ix_(p256 // c + 4, p256 // c + 4)]
            away = nd.distance_transform_edt(np.pad(m > 0, 1))[1:-1, 1:-1] > EDGE
            out.append((int(((m > 1) & away).sum()), round(float(((m > 1) & away).sum() / (m > 0).sum()), 4)))
        print("  %-14s" % n, out, flush=True)

print("\nL3. The two areas in DUAL")
z = np.load(W + "/dual-map.npz")
lab, k = nd.label(z["keep"])
U = np.unique(DUAL, axis=0)
for i in range(1, k + 1):
    q = U[lab[U[:, 0], U[:, 1]] == i]
    h = np.bincount(q[:, 2] // 5, minlength=25)
    print("  area %d, %d square levels: different points in steps of 5 levels of blue:" % (i, (lab == i).sum()), {int(5 * j): int(v) for j, v in enumerate(h) if v})
    b = np.sort(q[:, 2])
    g = np.diff(b)
    j = np.nonzero(g > 10)[0].max()          # the last wide stretch: before it the back, after it the rear part
    rear = b[j + 1]
    print("    last empty stretch over 10 levels: blue %d to %d" % (b[j], rear))
    # the rear part: points joined to it by steps of at most 3 levels, not nearer than the middle of the empty stretch
    far = U[U[:, 2] > (b[j] + rear) / 2]
    v = np.zeros((260, 260, 130), bool)
    v[tuple(far.T)] = 1
    L, _ = nd.label(nd.binary_dilation(v, np.ones((3, 3, 3))), np.ones((3, 3, 3)))
    own = np.bincount(L[tuple(q[q[:, 2] >= rear].T)]).argmax()
    part = far[L[tuple(far.T)] == own]
    print("    the rear part: %d different points, red %d to %d, green %d to %d, blue %d to %d" % (len(part), *np.c_[part.min(0), part.max(0)].ravel()))
    code = lambda a: a[:, 0] * 65536 + a[:, 1] * 256 + a[:, 2]
    here = np.nonzero(np.isin(code(DUAL), code(part)) & (lab[DUAL[:, 0], DUAL[:, 1]] == i))[0]
    print("    its corners within the area: %d, sent in videos" % len(here), {int(a): int(b) for a, b in zip(*np.unique(here // 60000, return_counts=True))})
