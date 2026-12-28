"""P9, P10, S16.   nice PYTHON -B analysis/blender-steps/last_checks.py WORK > analysis/blender-steps/last_checks.txt"""
import sys; sys.path[:0] = ["analysis/blender-steps", "analysis/remesh-order"]; import point_grid as pg, rule, numpy as np
S = sys.argv[1]; r = np.random.default_rng(6); G = np.load(S + "/pointgrid.npz"); T = rule.rule("remesh", 6); L = float(G["L6"]); q = pg.put(G["R6"], G["c6"], L, 6); e, v = rule.chain(q, T, 1., 0, 0); k = T.ravel()[e[e >= 0]] / T.max(); print("P9: ranks of the first five clips", k[:5].round(4), "last five", k[-5:].round(4), "; ranks rise", bool((np.diff(k) > 0).all()))
b = np.load(S + "/ball.npz")["q"]; x = b[(b - 32)[:, 2] > 0]
for s in (1.7, 2.2, 2.6): y = x + r.normal(0, s / (L / 64), x.shape); print("P10, 2.79b's list, noise", s, {nm: round(rule.chain(y, rule.rule(nm, 6), 1., 0, 0)[1] / len(y), 3) for nm in ("remesh", "planes 021", "planes 210", "morton", "sweep")}, flush=True)
print("P10, POINT        ", {nm: round(rule.chain(q, rule.rule(nm, 6), 1., 0, 0)[1] / len(q), 3) for nm in ("remesh", "planes 021", "planes 210", "morton", "sweep")}, flush=True)
import importlib, gain; gain.SG = .37; importlib.reload(gain); import tree; importlib.reload(tree); Z = np.load(S + "/squeezed.npz")
for nm in Z.files: x = Z[nm]; x = x[np.sort(r.choice(len(x), min(len(x), 19824), False))]; x = (x - (x.min(0) + x.max(0)) / 2); x = x / x.std(0).mean() * 1.18 + r.normal(0, .35, x.shape); tree.run(x, "S16, " + nm)
