"""Two views of POINT for the 3D viewer.   nice PYTHON -B analysis/point-page/walk/models.py > analysis/point-page/walk/models.txt      then viewer/clouds.py and wiki/build.py
point-parts: the small faces, calculated from the larger ones without the rounding of the colours, in three parts that do not overlap: sent, lost with the 15 missing numbers, and never sent.
point-boxes: the larger faces, coloured by the eighth of Remesh's cube in which they lie, those on the first three cuts apart. Everything about the model is calculated by analysis/point-page/surface.py, the first part of which is run here."""
import contextlib, io, sys, warnings, numpy as np; warnings.simplefilter("ignore"); O = "analysis/point-page/walk/"
code = open("analysis/point-page/surface.py").read().split("big, small = level(V), level(use)")[0]; sys.argv = ["surface.py"]
with contextlib.redirect_stdout(io.StringIO()): exec(code)
O = "analysis/point-page/walk/"
S, big = level(S), level(V); far = np.linalg.norm(level(val) - S[idx], axis=1); print("distance from a sent corner to the calculated one, levels: median %.2f, 95%% %.2f, 99%% %.2f" % tuple(np.percentile(far, [50, 95, 99])))
print("larger faces laid on a sent group:", (at >= 0).sum(), "of 2667, each in the order of the list:", bool((at[:2667] == np.arange(2667)).all()))
sent = np.isfinite(X[:len(X) // 6 * 6, 0]).reshape(-1, 6).all(1).reshape(-1, 16); kind = np.full((len(f), 16), 2); kind[:2667] = np.where(sent[at[:2667]], 0, 1); print("small faces sent whole, with colours lost, never sent:", np.bincount(kind.ravel()).tolist())
got = n > 0; lost = I[kind == 1]; print("corners of the surface", len(S), "; never sent", (~got).sum(), ", of them used by the last five larger faces", len(set(I[2667:].ravel()) - set(np.flatnonzero(got)))); print("lost small faces with 4, 3, 2, 1, 0 corners known from their neighbours:", np.bincount(got[lost].sum(1), minlength=5)[::-1].tolist())
q = [S[order(f2[2667], t)[0]] for t in range(4)]; e = [np.linalg.norm(p[:3] - X[-4:-1], axis=1) for p in q]; t = int(np.argmin([v.max() for v in e])); print("the last three corners sent", X[-4:-1].astype(int).tolist(), "; calculated", q[t][:3].round(1).tolist(), "; apart", e[t].round(1).tolist(), "; the face begun at its other corners, furthest", [float(v.max().round(1)) for k, v in enumerate(e) if k != t])
middle = (big.min(0) + big.max(0)) / 2; W = 236; place = lambda P: P - middle + W / 2
def part(name, P, a, *r, **k): u, i = np.unique(a, return_inverse=True); return model.faces(name, place(P[u]), i.reshape(-1, 4), *r, **k)
model.save(O + "point-parts.model.json", "POINT, the model", [part("Sent", S, I[kind == 0], "#6fb4ff"), part("Lost clips, filled in", S, I[kind == 1], "#ff9a3d"), part("Never sent, calculated", S, I[kind == 2], "#ff4f7b")], box=False, span=W)
d, o = F[:, 0], F[:, 1:4]; cut = np.array([any(o[i, b] == 16 for b in range(3) if b != d[i]) for i in range(len(F))]); eighth = (o >= 16) @ [4, 2, 1]
print("larger faces on the first cuts", cut.sum(), ", the last ones of the list:", bool(cut[-cut.sum():].all()), "; in each eighth", np.bincount(eighth[~cut], minlength=8).tolist(), "; the eighths follow each other:", bool((np.diff(eighth[~cut]) >= 0).all()))
C = ["#8f5ad6", "#5a6be0", "#3f97dc", "#2fb5b5", "#37bf7a", "#9acb3f", "#e0c23c", "#f08a3c"]; out = [part(f"{k + 1}", big, f[~cut & (eighth == k)], C[k]) for k in range(8)] + [part("On the cuts, last", big, f[cut], "#ffffff")]
model.save(O + "point-boxes.model.json", "POINT, the larger faces in their eight boxes", out, box=False, span=W)
