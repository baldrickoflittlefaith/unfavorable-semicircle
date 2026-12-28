"""Checks 3f, Q and 5."""
import sys, numpy as np; from common import *; from corners import test, turned, wide
sys.path.insert(0, "analysis/slim-order"); from periods import raw, slim
rng = np.random.default_rng(4); c = np.load(f"{W}/colours.npy"); P = rgb(c).reshape(-1, 3, 3)
def same(P): a, b, d = (L(P[:, i] - P[:, j]) < .5 for i, j in ((0, 1), (1, 2), (2, 0))); return "1=2 only %.3f, 2=3 only %.3f, 3=1 only %.3f, all %.3f; last = first of the next %.3f" % ((a & ~b & ~d).mean(), (b & ~a & ~d).mean(), (d & ~a & ~b).mean(), (a & b & d).mean(), (L(P[1:, 0] - P[:-1, 2]) < .5).mean())
q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = q[:len(q) // 6 * 6].reshape(-1, 6, 3)[:, :3]
print("3f. DIAGONAL:", same(P)); print("    DIAGONAL, from frame 1:", same(rgb(c[1:-2]).reshape(-1, 3, 3))); print("    CULLET:", same(q))
x = rgb(c); k = np.ones(50) / 50; x = x - np.stack([np.convolve(x[:, i], k, "same") for i in range(3)], 1); r = np.array([(x[m:] * x[:-m]).sum() / (x * x).sum() for m in range(2, 1001)]); far = r[48:]; print("Q. likeness at 210: %.3f; highest of 50 to 1,000: %.3f at %d; spread %.3f" % (r[208], far.max(), far.argmax() + 50, far.std())); print("   at the sizes named for 14,700 values, in frames:", [(3 * m, round(float(r[3 * m - 2]), 3)) for m in (98, 100, 105, 120, 140, 147, 150)])
def tol(P, t):
    a, b = P, P[:, [1, 2, 0]]; u = L(a - b) >= 4 * t; o = s = 0
    for k in range(1, 17): e = lambda x, y: L(x[k:, :, None] - y[:-k, None]) <= t; w = u[k:, :, None] & u[:-k, None]; o += (e(a, b) & e(b, a) & w).sum(); s += (e(a, a) & e(b, b) & w).sum()
    return int(o), int(s)
def show(nm, X, start=0): Y = X[start:start + (len(X) - start) // 3 * 3].reshape(-1, 3, 3); n, o, s, t, f, _ = test(Y, 1.5); n2, o2, s2, *_ = test(turned(Y, rng), 1.5); print(f"  {nm}: wide {n}; opposite {o} : same-way {s} = {o / max(s, 1):.2f} (half turned {o2} : {s2}); within 2 levels {tol(Y, 2)}, within 4 {tol(Y, 4)}", flush=True)
a, b = slim(); m = (a + b) / 2; print("5. SLIM")
for s in range(3): show(f"average, from frame {s}", m, s)
for v in range(4):
    for s in range(3): show(f"SLIM {v}, from frame {s}", raw(f"series/slim-{v}"), s)
med = lambda X: np.median(wide(X)[1][wide(X)[0] >= 1.5]); S = raw("series/slim-1"); S = S[:len(S) // 3 * 3].reshape(-1, 3, 3); z = med(S) / med(P); print(f"  middle edge of wide threes: SLIM 1 {med(S):.1f}, DIAGONAL {med(P):.1f}")
flat = P.reshape(-1, 3); show("DIAGONAL + noise of 8", flat + rng.normal(0, 8 / 3 ** .5, flat.shape)); show(f"DIAGONAL x {z:.1f} + noise of 8", flat * z + rng.normal(0, 8 / 3 ** .5, flat.shape)); show(f"DIAGONAL x {z:.1f}, no noise", flat * z)
