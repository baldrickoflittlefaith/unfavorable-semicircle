"""Step 7: the first woven picture in the second, only where the first is black   -> woven.txt"""
import sys; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
B, ST, need = int(sys.argv[1]), 8, 20; TOL[0] = float(sys.argv[2]); P = load()
for name in sys.argv[3:]:
    f, ok, _ = P[name + ", first"]; g, og, _ = P[name + ", second"]; h, w = min(f.shape[0] // 2, g.shape[0]), min(f.shape[1] // 2, g.shape[1])
    c = lambda a: a[:2 * h, :2 * w].reshape(h, 2, w, 2).swapaxes(1, 2).reshape(h, w, 4); v, o = c(f), c(ok); a = (v * o).sum(2) / np.maximum(o.sum(2), 1); black = np.where(o, v, 0).max(2) <= 16; g = g[:h, :w]
    A = np.ones((h, w), bool); S, K, fl, out = usable(a, A, True, B, ST); m = torch.tensor(black.astype(np.float32), device=DEV)
    F = lambda b: torch.tensor(feature(b, black, True), device=DEV)
    R = search(S, F(g), K, B, ST, fl, ALL144, False, m); null = []; rng = np.random.default_rng(1)
    for i in range(60): n = search(S, F((cut if i < 30 else stretched)(g, A, rng)[0]), K, B, ST, fl, ALL144, False, m)[0]; null.append(n[0])
    with open(OUT + "woven.txt", "a") as L:
        s = f"{name}, blocks of {B}, moves within {TOL[0]}: {h} x {w}, first black at {black.mean():.2f}, there second lit at {(g[black] > 30).mean():.2f}; blocks {len(K)} {out}; altered: cut {max(null[:30])}, stretched {max(null[30:])}; {'PASS' if R[0][0] > max(null + [need - 1]) else '-'}"; print(s); print(s, file=L)
        for r in R[:6]: s = f"    {r[0]} agree: {'mirrored, ' if r[1][0] else ''}turned {r[1][1]}, move {np.round(r[2], 1) if r[2] is not None else '-'}, likeness {r[3]:.2f}"; print(s); print(s, file=L)
