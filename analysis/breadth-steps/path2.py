"""C10, C11: path.py with the added cubes of old_cube.py.   nice PYTHON -B analysis/breadth-steps/path2.py BP BS > analysis/breadth-steps/path2.txt   Leaves BS/path2.npz"""
import numpy as np, sys; BP, BS = sys.argv[1:3]; sys.path[:0] = ["analysis/breadth-steps"]; import path as P
z = np.load(BS + "/old_cube.npz"); nz = lambda v: v / np.linalg.norm(v, axis=1)[:, None]; W = np.flatnonzero(P.inner); X = np.flatnonzero((P.r > 30).all(1))
def run(nm, v, e, sub):
    c = P.cands(P.places(v=v), P.slots(e), sub); p = P.path(*c); on = np.zeros(len(P.F), bool); on[c[0][p]] = True
    print(f"{nm:46s} {len(p)} of {len(sub)} = {len(p) / len(sub):.3f}; middle miss {np.sqrt(np.median(c[2][p])):.2f}; by section", [round(float(on[sub[(sub >= lo) & (sub < hi)]].mean()), 3) for lo, hi, _ in P.SEC if ((sub >= lo) & (sub < hi)).any()], flush=True); return [x[p] for x in c]
out = {}
for k in ("2.78", "2.74", "2.69"): out[k] = run("part 1, cube of " + k, nz(z[k + "v"]), z[k + "e"], W)
for h in (0, 1): [run(f"   edges {'even' if h == 0 else 'odd'}, cube of {k}", nz(z[k + "v"]), z[k + "e"], W[W % 2 == h]) for k in ("2.78", "2.74", "2.69")]
P.CUT, P.SIG = 4.5, 1.2
for k in ("2.78", "2.74", "2.69"): out["far" + k] = run("far edges, mirrored cube of " + k, -nz(z[k + "v"]), z[k + "e"], X); run("far edges, cube as it is, " + k, nz(z[k + "v"]), z[k + "e"], X)
np.savez(BS + "/path2.npz", **{k + n: v for k, t in out.items() for n, v in zip(("i", "s", "m"), t)})
