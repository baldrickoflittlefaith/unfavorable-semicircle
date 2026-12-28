"""Later addition: why REDLOC and CFO do not pass, and the Stabilitory Newing pictures from bar heights alone.   nice PY -B analysis/edges-join/after.py FOLDER > analysis/edges-join/after.txt"""
import sys, numpy as np
Z = np.load(sys.argv[1] + "/pictures.npz"); cc = lambda a, b: np.corrcoef(a, b)[0, 1]
def show(n, g, label):
    q = len(g); C = np.corrcoef(g); i, j = np.triu_indices(q, 1); k = (j - i >= q / 4) & (j - i <= q - q / 4); f = C[i[k], j[k]]; f = f[np.isfinite(f)]; s = cc(g[-1], g[0]); sh = np.array([cc(g[-1], np.roll(g[0], t)) for t in range(g.shape[1])])
    print("%-22s %-15s seam %5.2f | neighbors inside %5.2f | shifts as good %3d of %d | distant pairs: middle %5.2f, as good %.4f of %d" % (n, label, s, np.nanmedian(np.diagonal(C, 1)), (sh >= s - 1e-9).sum(), len(sh), np.median(f), (1 + (f >= s).sum()) / (1 + len(f)), len(f)))
for n in ("REDLOC", "CFO", "BROTHER"): g = Z[n].mean(2).astype(float); show(n, g.T, "left-right"); show(n, g, "top-bottom")
for n, w in (("brother", 100), ("rate", 128), ("belt", 365)):
    c = np.fromfile(f"viewer/composites/columns/{n}.col", np.uint8).reshape(50, -1)[2]; print(n, "bar heights:", len(c), "for", w * w); g = c[:len(c) // w * w].reshape(-1, w)[:w].astype(float); show("SN " + n.upper() + " heights", g.T, "left-right"); show("SN " + n.upper() + " heights", g, "top-bottom")
g = Z["REDLOC"].mean(2); print("REDLOC: rows with more than half of their pixels over 40:", [(int(i), round(float(v), 2)) for i, v in enumerate((g > 40).mean(1)) if v > .5], "| the same for columns:", [(int(i), round(float(v), 2)) for i, v in enumerate((g > 40).mean(0)) if v > .5])
