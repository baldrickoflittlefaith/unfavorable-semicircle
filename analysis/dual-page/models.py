"""The three views of the page DUAL that can be turned. From the project folder: nice PYTHON -B analysis/dual-page/models.py     then viewer/clouds.py and wiki/build.py
dual-surface: the skin of skin.py, and the points themselves. dual-depths: the same skin cut along blue into four parts. dual-pieces: the 18 pieces of analysis/dual-raw/pieces.py, one colour for each depth of front.
Light, shade and colours are this project's. The depths are raw."""
import sys, io, contextlib, tempfile, numpy as np; sys.path[:0] = ["tools", "analysis/dual-page", "analysis/shape-views", "analysis/point-order"]
from model import save, points as dots, faces; from skin import points, skin; from scipy.spatial import cKDTree
O = "analysis/dual-page/"; rng = np.random.default_rng(0); hexes = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); RAMP = ("#f6e27a", "#7fcf8a", "#3fa3b5", "#7f86d9"); CUT = (0, 24, 46, 70, 256)
P = points(); V, F, _ = skin(P); print(len(V), "corners", len(F), "squares; places", V.min(0).round(1), V.max(0).round(1)); U = np.unique(P, axis=0); U = U[np.sort(rng.permutation(len(U))[:60000])]
save(O + "dual-surface.model.json", "DUAL as a shaded surface", [faces("Surface", V, F, "#dcdcd6"), dots("Points", U, tints=U * .8 + 51, size=1.2, hidden=True)], box=False)
z = V[F][:, :, 2].mean(1); parts = []
for k in range(4): f = F[(z >= CUT[k]) & (z < CUT[k + 1])]; o, i = np.unique(f, return_inverse=True); parts.append(faces(("Blue under 24", "24 to 46", "46 to 70", "Over 70")[k], V[o], i.reshape(-1, 4), RAMP[k]))
save(O + "dual-depths.model.json", "DUAL, cut at three depths", parts, box=False)
sys.path.insert(0, "analysis/dual-raw"); keep = sys.argv; sys.argv = ["pieces.py", "raw", tempfile.mkdtemp()]; space = {"__name__": "pieces"}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("analysis/dual-raw/pieces.py").read(), "pieces.py", "exec"), space)
sys.argv = keep; Q, W, rows, cx, cy = (space[k] for k in ("U", "V", "rows", "cx", "cy")); Q = Q.astype(float); left = np.ones(len(Q), bool); parts = []; N = Q[cKDTree(Q).query(Q, 14)[1]]; N -= N.mean(1, keepdims=True); n = np.linalg.eigh(np.einsum("nki,nkj->nij", N, N))[1][:, :, 0]; L = np.array((.5, .65, -.6)); sh = .28 + .8 * np.abs(n @ (L / np.linalg.norm(L))) ** 1.3
for m, r in enumerate(sorted(rows, key=lambda r: r[3])):
    inside = W[r[0]][cy, cx] & left & (Q[:, 2] >= r[2] - 6) & (Q[:, 2] <= (r[7] + 4 if r[10] == "yes" else r[4] + 8)); left &= ~inside; w = np.flatnonzero(inside); w = w[np.sort(rng.permutation(len(w))[:max(700, int(len(w) * .4))])]; k = np.searchsorted(CUT, r[3], "right") - 1; c = hexes(RAMP[k]) * (1, .8, .62)[m % 3]; parts.append(dots(str(m + 1), Q[w], tints=c * sh[w][:, None], size=1.7)); print(m + 1, "front", r[3], len(w))
w = np.flatnonzero(left); w = w[np.sort(rng.permutation(len(w))[:30000])]; parts.append(dots("Sides and backs", Q[w], tints=hexes("#9a9aa0") * sh[w][:, None], size=1.1, hidden=True)); save(O + "dual-pieces.model.json", "DUAL, 18 pieces told apart by this project", parts, box=False)
