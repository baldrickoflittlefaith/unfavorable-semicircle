"""S14: turn, middle and three sides together.   nice PYTHON -B analysis/blender-steps/treefit.py WORK > analysis/blender-steps/treefit.txt"""
import sys; sys.path.insert(0, "analysis/blender-steps"); from tree import *
def total(q, L, lev=6): v, e = path(q, SG); a, b = halves(q, L, lev); n = [e[k:8:2].sum() for k in (0, 1)]; return v, a, b, e
def climb(m, R, c, L, it, r, use=lambda t: t[0] + t[1]):
    f = lambda R, c, L: use(total((m - c) @ R, L)) if (L > 3.5).all() and (L < 200).all() else -9; v = f(R, c, L); w = 1.
    for k in range(it):
        x = R @ Ro.from_rotvec(r.normal(0, .04 * w, 3)).as_matrix(), c + r.normal(0, .08 * w, 3), L * np.exp(r.normal(0, .15 * w, 3) * (r.random(3) < .6)); u = f(*x)
        if u > v: v = u; R, c, L = x; w = min(w * 1.25, 2)
        else: w = max(w * .97, .05)
    return v, R, c, L
def whole(m, r, starts=4000, keep=6, it=250, more=600):
    v, e, R, c, _ = fit(m, starts, int(r.integers(1e6))); o = []
    for L in ((6, 6, 6), (6, 24, 24), (24, 6, 24), (24, 24, 6), (6, 6, 24), (24, 6, 6))[:keep]: o.append(climb(m, R, c, np.array(L, float), it, r))
    b = max(o, key=lambda x: x[0]); return climb(m, *b[1:], more, r)
def say(t, m, x): v, a, b, e = total((m - x[2]) @ x[1], x[3]); print(f"{t}: first cut {v:.2f}, below it even (fitted) {a:.2f}, odd (test) {b:.2f}; sides {x[3].round(1)}; middle {x[2].round(2)}; stretches {e.tolist()}", flush=True); return b
if __name__ == "__main__":
    S = sys.argv[1]; Z = np.load(S + "/parts.npz"); r = np.random.default_rng(5); np.set_printoptions(precision=2, suppress=True, linewidth=170); out = {}
    for nm in ("rest", "lump"):
        m = Z[nm].mean((0, 2)); x = whole(m, r); say({"rest": "ball"}.get(nm, nm), m, x); out |= {nm + "R": x[1], nm + "c": x[2], nm + "L": x[3]}; np.savez(S + "/treefit.npz", **out); t = np.sqrt(m.var(0).mean() - .34 ** 2)
        for k in range(5): y = np.cumsum(r.normal(size=(len(m), 3)), 0); y = y / y.std(0) * t; y *= np.minimum(1, 2.2 * t / np.linalg.norm(y - y.mean(0), axis=1))[:, None]; y += r.normal(0, .34, y.shape); say(f"   walk {k}, OURS", y, whole(y, r, 1500, 6, 120, 200))
