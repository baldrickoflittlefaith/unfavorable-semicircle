"""S15: Remesh's boxes along the half cube's own axes.   nice PYTHON -B analysis/blender-steps/world.py WORK > analysis/blender-steps/world.txt"""
import sys; sys.path.insert(0, "analysis/blender-steps"); from treefit import *
S = sys.argv[1]; Z = np.load(S + "/parts.npz"); T = np.load(S + "/treefit.npz"); np.set_printoptions(precision=2, suppress=True, linewidth=170); r = np.random.default_rng(8)
H = Z["half"].mean((0, 2)); M = np.load(S + "/gen.npz")["H1.41"].mean(1); u, s, v = np.linalg.svd((M - M.mean(0)).T @ (H - H.mean(0))); RH = (u @ v).T
W = [P for P in (np.eye(3)[:, list(p)] * np.array(g) for p in itertools.permutations(range(3)) for g in itertools.product((1, -1), repeat=3)) if np.linalg.det(P) > 0]; al = lambda t: t[0] + (t[1] + t[2]) / 2
def fixed(m, R, c0, r, it=250):
    b = (-9,)
    for L0 in ((6, 6, 6), (6, 6, 24), (6, 24, 6), (24, 6, 6), (6, 20, 20)):
        c, L = c0 + r.normal(0, .2, 3), np.array(L0, float); f = lambda c, L: al(total((m - c) @ R, L)) if (L > 3.5).all() and (L < 200).all() else -9; v = f(c, L); w = 1.
        for k in range(it):
            x = c + r.normal(0, .15 * w, 3), L * np.exp(r.normal(0, .2 * w, 3) * (r.random(3) < .6)); q = f(*x)
            if q > v: v = q; c, L = x; w = min(w * 1.25, 2)
            else: w = max(w * .97, .05)
        if v > b[0]: b = (v, c, L)
    return b
if __name__ == "__main__":
    out = {}
    for nm in ("lump", "rest"):
        m = Z[nm].mean((0, 2)); R, c, L = (T[nm + k] for k in "RcL"); free = al(total((m - c) @ R, L)); b = climb(m, R, c, L, 500, r, al); print(f"{nm}: free turn, whole gain {free:.2f}, after 500 more steps {b[0]:.2f}, sides {b[3].round(1)}, angles to the half cube's axes {np.degrees(np.arccos(np.clip((RH * b[1]).sum(0), -1, 1))).round(1)}", flush=True); out |= {nm + k: x for k, x in zip("RcL", b[1:])}
        if nm == "lump":
            o = [(fixed(m, RH @ P, m.mean(0), r), i) for i, P in enumerate(W)]; o.sort(key=lambda x: -x[0][0]); print("   24 ways:", [(round(x[0][0], 2), "PLAIN" if np.allclose(W[x[1]], np.eye(3)) else "") for x in o], "best: middle", o[0][0][1], "sides", o[0][0][2], flush=True); p = next(x[0] for x in o if np.allclose(W[x[1]], np.eye(3))); print("   plain: middle", p[1], "sides", p[2]); out |= {"lumpWc": p[1], "lumpWL": p[2]}
        else:
            for i, P in enumerate(W): 
                g = [(al(total((m - b[2]) @ RH @ Ro.from_rotvec([np.radians(a), 0, 0]).as_matrix() @ P, b[3])), a) for a in range(-45, 45, 5)]; x = max(g); print("   way", i, "PLAIN" if np.allclose(P, np.eye(3)) else "", "best angle about x", x[1], "gain", round(x[0], 2)) if x[0] > .8 else 0
    np.savez(S + "/world.npz", RH=RH, **out)
