"""Triangle lists from the bodies, in colors, before the video.   PYTHON -B lists.py WORK SCALE NAME...     from the project folder
NAME-cut.npz (Blender) -> made-NAME.npy (triangles x 3 corners x R, G, B) and NAME-true.npy (face of each triangle of the second pass). G0 is checked here. S = P and Q = R, made smaller. Second test: N, H, X with K (rival) and C (pieces of a walk) from H; UNEVEN in the environment = the uneven stretch. A name with R, Q or K is the rival: the triangles of P in one walk, some sent first, no faces."""
import sys, numpy as np; sys.path.insert(0, "analysis/diagonal-faces"); from body import walk
def color(P, scale=1., uneven=.75):                                                                   # as size() in analysis/diagonal-mesh/known.py: an uneven stretch and a turn; then DIAGONAL's mean color
    g = P - P.mean(0); w, v = np.linalg.eigh(np.cov(g.T)); g = g @ v[:, ::-1]; g /= g.std(0)[0]
    g = g + uneven * np.stack([np.sin(3.1 * g[:, 0] + 1), np.sin(2.3 * g[:, 0] + 2.2 * g[:, 1]), np.sin(2.7 * g[:, 0] + .4)], 1); q, _ = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3))); g = g @ q; return g * scale * np.linalg.norm([31.6, 29.9, 14.2]) / np.sqrt(g.var(0).sum()) + [109, 74, 49]
def compact(T, P):
    """a walk to the unvisited neighbor that comes first on the curve of join.py"""
    M = P[T].mean(1); q = ((M - M.min(0)) / (M.max(0) - M.min(0)).max() * 1023).astype(int); k = sum((((q[:, c] >> b) & 1).astype(np.int64) << (3 * b + c)) for b in range(10) for c in range(3)); r = np.empty(len(T), int); r[np.argsort(k, kind="mergesort")] = np.arange(len(T)); N = neighbors(T); seen = np.zeros(len(T), bool); st = [int(np.argmin(r))]; o = []
    while st:
        x = st.pop()
        if seen[x]: continue
        seen[x] = True; o.append(x); st += sorted([y for y in N[x] if not seen[y]], key=lambda y: -r[y])
    return np.array(o)
def neighbors(T):
    d = {}; [d.__setitem__((t[i], t[(i + 1) % 3]), k) for k, t in enumerate(T.tolist()) for i in range(3)]; return [[d[(t[(i + 1) % 3], t[i])] for i in range(3)] for t in T.tolist()]
if __name__ == "__main__":
  W, scale = sys.argv[1], float(sys.argv[2])
  uneven = float(__import__("os").environ.get("UNEVEN", ".75"))
  for name in sys.argv[3:]:
    base = {"K": "H", "C": "H", "N": "N", "H": "H", "X": "X"}.get(name[0], "P") + name[1] if name[1:].isdigit() else name; z = np.load(f"{W}/{base}-cut.npz"); T, L, C = z["T"], z["L"], z["C"]; X = color(z["P"], scale, uneven); F = len(L)
    if name[0] == "C":                                                          # second test: a walk cut into pieces as long as the faces, no flat faces
        r = np.random.default_rng(70); T = T[compact(T, z["P"])]; c = np.concatenate([[0], np.cumsum(r.permutation(L - 2))]); u = np.array([r.integers(c[i], c[i + 1]) for i in range(F)]); k = np.zeros(len(T), bool); k[u] = True; true = np.repeat(np.arange(F), np.diff(c) - 1); T = np.concatenate([T[k], T[~k]]); what = "pieces of a walk, no flat faces"
    elif name[0] in "RQK":
        r = np.random.default_rng(50 + int(name[1])); T = T[compact(T, z["P"]) if name[0] == "K" else walk(neighbors(T), r)]; k = np.zeros(len(T), bool); k[r.permutation(len(T))[:F]] = True; T = np.concatenate([T[k], T[~k]]); w = np.where(k)[0]; true = np.searchsorted(w, np.where(~k)[0]).clip(0, F - 1); what = "rival, no faces"
    else:
        s = np.concatenate([[0], np.cumsum(L)]); S = [set(C[s[f]:s[f + 1]].tolist()) for f in range(F)]; true = np.repeat(np.arange(F), L - 3); bad = sum(not set(T[f].tolist()) <= S[f] for f in range(F)) + sum(not set(T[F + j].tolist()) <= S[f] for j, f in enumerate(true)); n = [set(T[f].tolist()) for f in range(F)]
        [n[f].update(T[F + j].tolist()) for j, f in enumerate(true)]; what = f"G0: triangles not on their own face {bad}, faces not covered by their own triangles {sum(a != b for a, b in zip(n, S))}"
    Y = X[T]; np.save(f"{W}/made-{name}.npy", Y); np.save(f"{W}/{name}-true.npy", true); np.save(f"{W}/{name}-F.npy", F); e = np.sort(np.linalg.norm(Y - np.roll(Y, -1, 1), axis=2), 1); print(name, "| faces", F, "| triangles", len(T), "|", what, "| sides before the video, short, middle, long", np.median(e, 0).round(2), "| colors outside 0 to 255: %.4f" % ((Y < 0) | (Y > 255)).mean(), flush=True)
