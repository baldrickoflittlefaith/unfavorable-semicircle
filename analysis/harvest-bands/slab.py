"""Lists of a flat slab as Remesh writes them. PYTHON -B analysis/harvest-bands/slab.py WORK [halvings]"""
import sys; sys.path.insert(0, "analysis/blender-remesh")
import numpy as np, remesh as R
O, SIDE = np.array([10.3 - 69 + .01, -10.5, -11.]), 138.      # Remesh's X, Y, Z = blue, red, green
def make(D, inside, name):
    f = lambda p: inside(p.reshape(-1, 3)[:, [1, 2, 0]]).reshape(p.shape[:-1]); V, F, E = R.remesh(f, D, "blocks", scale=1., box=(O, O + SIDE)); np.savez(name, centre=(V[F].mean(1) * SIDE + O)[:, [1, 2, 0]].astype(np.float32), corners=(V[F] * SIDE + O)[..., [1, 2, 0]].astype(np.float32), edge=E.astype(np.int16)); print(D, len(F), "squares", flush=True)
def flat(p): return np.maximum(np.maximum(np.abs(p[:, 0] - 60), np.abs(p[:, 1] - 60)) - 57, np.maximum(9.2 - p[:, 2], p[:, 2] - 11.3))
if __name__ == "__main__":
    for D in map(int, sys.argv[2:]): make(D, flat, "%s/slab%d.npz" % (sys.argv[1], D))
