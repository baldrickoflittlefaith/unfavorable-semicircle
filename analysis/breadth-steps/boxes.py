"""C15: boxes in the view along z that hold the missing corners.   PYTHON -B analysis/breadth-steps/boxes.py BS > analysis/breadth-steps/boxes.txt   (BS/state.npz)   Leaves BS/boxes.npy"""
import numpy as np, sys; BS = sys.argv[1]; a = np.load(BS + "/state.npz"); seen, miss, sz, p = [a[x] for x in ("seen", "miss", "sz", "pos3")]; U = 10.3; p = p * U; i = np.arange(len(seen)); j = i // 354 // 16; far = i % 354 >= 177; g = (seen | miss) & (j > 0); tr = g & (j % 2 == 1); te = g & (j % 2 == 0)
B = np.array([[-1.6, 8.7, -11, 95], [-95, 95, 2.5, 5], [38, 49, -78, 78], [-95, 95, -22.6, -21.8]]); ins = lambda B, q: np.any([(q[:, 0] > b[0]) & (q[:, 0] < b[1]) & (q[:, 1] > b[2]) & (q[:, 1] < b[3]) for b in B], 0)
w8 = np.where(far, 10., 1.)      # a far corner is certain, a near one is wrong in 4% of cases
def cost(B, w): q = ins(B, p[w]); return (w8[w] * (q != miss[w])).sum()
best = cost(B, tr)
for d in (8, 4, 2, 1, .5, .2, .1, .05, .02) * 2:
    go = True
    while go:
        go = False
        for m in range(len(B)):
            for s in range(4):
                for h in (-d, d):
                    C = B.copy(); C[m, s] += h; c = cost(C, tr)
                    if c < best: best, B, go = c, C, True
np.save(BS + "/boxes.npy", B); print("boxes, x from to, y from to, in levels:", np.round(B, 2).tolist())
def rep(nm, w, q): print(f"{nm:34s} seen {(seen & w).sum():5d}, outside {1 - q[seen[w]].mean():.4f}; missing {(miss & w).sum():5d}, inside {q[miss[w]].mean():.4f}")
rep("fitted, odd steps", tr, ins(B, p[tr])); rep("TEST, even steps", te, ins(B, p[te])); rep("  TEST, far copies only", te & far, ins(B, p[te & far]))
for nm, o in (("x and y exchanged", (1, 0)), ("x and z", (0, 2)), ("z and y", (2, 1)), ("x mirrored", None)): q = p[te][:, list(o)] if o else p[te][:, :2] * [-1, 1]; rep("  rival " + nm, te, ins(B, q))
for m in range(len(B)): rep(f"  without box {m + 1}", te, ins(np.delete(B, m, 0), p[te]))
for m in range(len(B)):                                                                 # how far could each side move? nearest certain corners
    for s in range(4):
        ax = s // 2; o = 2 - 2 * ax; q = seen & far | seen; q = q & (p[:, 1 - ax] > B[m, o]) & (p[:, 1 - ax] < B[m, o + 1]); x = p[q, ax]; y = p[miss & ins(B[m:m + 1], p) & far, ax]; out = x[x < B[m, s]].max(initial=-99) if s % 2 == 0 else x[x > B[m, s]].min(initial=99); print(f"   box {m + 1} side {'x0 x1 y0 y1'.split()[s]}: {B[m, s]:.2f}, nearest corner seen beyond it {out:.2f}")
