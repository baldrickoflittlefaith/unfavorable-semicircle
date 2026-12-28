"""The recovered surface of POINT for the wiki: the turnable model, the file for 3D programs, and the numbers of the page.
nice PYTHON -B analysis/point-page/surface.py > analysis/point-page/surface.txt      from the project folder. Then viewer/clouds.py and wiki/build.py.
Reads recovered.npz, which holds four results of analysis/point-source (unsmooth.py, parents.py, state.py): V corners of the larger faces in boxes, f the larger faces in order, F the grid edge and
direction of each, R, c, L the turn, middle and size of the cube. First use: surface.py WORK copies them from the work folder of analysis/point-source/run.sh.
Places are colours: red across, green up, blue to the front, 0 to 255 (the model is moved to the middle of its cube). Shades are ours."""
import sys, numpy as np; sys.path[:0] = ["analysis/point-source", "tools"]; O = "analysis/point-page/"
if len(sys.argv) > 1:
    W = sys.argv[1]; u, p = np.load(W + "/un.npz"), np.load(W + "/par5.npz"); np.savez_compressed(O + "recovered.npz", V=u["V"], f=u["f"], F=u["F"], state=np.load(W + "/state.npy"), R=p["R"], c=p["c"], L=p["L"])
sys.argv = [sys.argv[0], "."]; import unsmooth as un, state as st, model; from faces import load
Z = np.load(O + "recovered.npz"); V, f, F, R, c, L = (Z[k] for k in ("V", "f", "F", "R", "c", "L")); X = load(); ok = np.isfinite(X[:, 0]); level = lambda G: (G / 32 - .5) * L @ R.T + c
r = np.random.default_rng(0); far = lambda P, k=200000: np.median(np.linalg.norm(P[r.integers(0, len(P), k)] - P[r.integers(0, len(P), k)], axis=1))
print("1. PLACES", len(X), "known", ok.sum(), "different colours", len(np.unique(X[ok], axis=0)))

print("2. A BALL fitted to the colours (least squares): centre, radius; distances 5, 50, 95%; share on the fuller side of the centre, and its direction in red, green, blue")
def ball(P):
    A = np.c_[2 * P, np.ones(len(P))]; s = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)[0]; m = s[:3]; d = P - m; q = d.mean(0); q /= np.linalg.norm(q); e = np.linalg.norm(d, axis=1); return f"centre {m.round(0).tolist()} radius {np.sqrt(s[3] + m @ m):.0f} ; {np.percentile(e, [5, 50, 95]).round(0).tolist()} ; {100 * ((d @ q) > 0).mean():.0f}% , {q.round(2).tolist()}"
half = 2562 * 44; nr = np.arange(len(X)); mid = np.nanmedian(X.reshape(-1, 44, 3)[ok.reshape(-1, 44).all(1)], 1)
for n, P in (("all known places", X[ok]), ("numbers 0 to 2561", X[ok & (nr < half)]), ("numbers 2562 to 5818", X[ok & (nr >= half)]), ("one middle colour a clip, as before", mid)): print("  ", n, len(P), ball(P))
print("   smallest and largest colour", X[ok].min(0), X[ok].max(0))
b = ok[1:] & ok[:-1]; s = np.linalg.norm(np.diff(X, axis=0), axis=1)[b]; m16 = np.nanmean(X[:len(X) // 96 * 96].reshape(-1, 96, 3), 1); s2 = np.linalg.norm(np.diff(m16, axis=0), axis=1); s3 = np.linalg.norm(np.diff(mid, axis=0), axis=1)
print(f"   step, middle value: place to place {np.median(s):.1f} ; larger face to larger face {np.nanmedian(s2):.1f} ; one colour a clip {np.median(s3):.1f} ; two places at random {far(X[ok]):.0f}")

print("3. THE 16s: middle step from one small face to the next, by its number in the group"); Q = X[:len(X) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; M = Q.mean(1); d = np.linalg.norm(np.diff(M, axis=0), axis=1); print("  ", [round(float(np.nanmedian(d[k::16])), 1) for k in range(16)])
for n in range(8, 33): v = np.array([np.nanmedian(d[k::n]) for k in range(n)]); n in (8, 12, 15, 16, 17, 24, 32) and print(f"   groups of {n}: largest middle step {v.max():.1f}, the next {np.sort(v)[-2]:.1f}")

e = lambda a, b: np.abs(a - b).max(1) == 0; share = [100 * np.mean((e(Q[:-1][k::16][:2666, 3], Q[1:][k::16][:2666, 0]) & e(Q[:-1][k::16][:2666, 2], Q[1:][k::16][:2666, 1]))[(np.isfinite(Q[:-1][k::16][:2666]).all((1, 2)) & np.isfinite(Q[1:][k::16][:2666]).all((1, 2)))]) for k in range(16)]; print("   corners 4 and 3 of a small face are exactly corners 1 and 2 of the next, %, by its number in the group (picture):", [round(float(v), 1) for v in share])
print("4. THE END:", len(X), "places =", len(X) // 6, "small faces and", len(X) % 6, "places more;", len(X) // 96, "larger faces and", len(X) % 96, "places more; to the end of that larger face", -len(X) % 96, "places =", round((-len(X) % 96) / 44, 2), "clips; for", len(f), "larger faces", len(f) * 96, "places =", round(len(f) * 96 / 44, 2), "clips")
def open_sides(a): e = np.sort(np.stack([a, np.roll(a, -1, 1)], 2).reshape(-1, 2), 1); u, k = np.unique(e, axis=0, return_counts=True); return u[k % 2 == 1], np.bincount(k)[1:]
o, k = open_sides(f); print("   sides of the whole surface, by the number of faces on them (1, 2, 3, 4):", k.tolist(), "; with an odd number", len(o)); o, k = open_sides(f[:2667]); print("   without the last five:", k.tolist(), "; with an odd number", len(o))
def bits(a):   # how many separate pieces the faces form
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc; n = a.max() + 1; g = coo_matrix((np.ones(4 * len(a)), (np.repeat(np.arange(len(a)), 4), a.ravel())), (len(a), n)); w, l = cc(g @ g.T, directed=False); return w, np.bincount(l)
w, l = bits(f); print("   pieces:", w, "faces in each", l.tolist(), "; the last five belong to pieces", "with", "neighbours in", len(np.unique(f[2667:])), "corners")

# small faces: the corner of the divided surface that each sent place stands for
mids = np.nanmean(X[:len(X) // 96 * 96].reshape(-1, 96, 3), 1); G = ((Q - c) @ R / L + .5).reshape(-1, 4, 3)[:2667 * 16].reshape(-1, 16, 4, 3) * 32; full = np.isfinite(G).all((1, 2, 3)); w = np.nansum(np.cross(G[:, :, 2] - G[:, :, 0], G[:, :, 3] - G[:, :, 1]), 1); w /= np.linalg.norm(w, axis=1)[:, None]
_, at, _ = st.match(Z["state"], np.nanmean(G, (1, 2)), w, full)
A1, f1 = un.cc(f, len(V)); A2, f2 = un.cc(f1, A1.shape[0]); S = A2 @ (A1 @ V); f2 = f2.reshape(-1, 16, 4); perm = [(2, 0), (1, 1), (3, 3), (0, 2)]      # Blender's order inside a quarter, from unsmooth.txt
def order(a, t): h = np.roll(a.reshape(4, 4, 4), -t, 0); return np.stack([np.roll(h[:, i], -j, 1) for i, j in perm], 1).reshape(16, 4)
if not globals().get("OLD"):      # groups 280 and 281 in the order of the list; the matching had put 280 on face 281 and left 281 out (CHECKS.txt, sixteen_box.txt). The eight corners of their box are fitted again from its six groups
    six = [53, 125, 280, 281, 282, 283]; at[280], at[281] = 280, 281; u8 = np.unique(f[six]); a8 = (A2 @ A1).tocsr()[np.concatenate([order(f2[i], 3 if F[i, 4] > 0 else 1).ravel() for i in six])][:, u8].toarray(); V = V.copy(); V[u8] = np.linalg.lstsq(a8, G[at[six]].reshape(-1, 3), rcond=None)[0]; S = A2 @ (A1 @ V)
I = np.empty((len(f), 16, 4), int); miss = np.full(len(f), np.nan)
for i in range(len(f)):
    g = G[at[i]] if at[i] >= 0 else None; two = [order(f2[i], t) for t in range(4)]; e = [np.nanmean(np.linalg.norm(S[q] - g, axis=2)) if g is not None and np.isfinite(g).any() else 9. for q in two]; t = int(np.argmin(e)) if min(e) < 9 else 1; I[i] = two[t]; miss[i] = e[t]
print("5. SMALL FACES: larger faces laid on a sent group", (at >= 0).sum(), "; without one", np.flatnonzero(at < 0).tolist(), "; miss of the sent corners from the calculated ones, boxes: median %.2f, 99%% %.2f ; worst larger faces" % tuple(np.nanpercentile(miss[miss < 9], [50, 99])), np.argsort(-np.where(miss < 9, miss, 0))[:3].tolist(), "%.2f" % np.nanmax(miss[miss < 9]))
idx, val = [], []
for i in np.flatnonzero(at >= 0): g = G[at[i]].reshape(-1, 3); k = np.isfinite(g[:, 0]); idx.append(I[i].ravel()[k]); val.append(g[k])
idx, val = np.concatenate(idx), np.concatenate(val); n = np.bincount(idx, minlength=len(S)); mean = np.stack([np.bincount(idx, val[:, k], len(S)) for k in range(3)], 1) / np.maximum(n, 1)[:, None]; use = np.where(n[:, None] > 0, mean, S); left = np.linalg.norm(val - mean[idx], axis=1) * L / 32
print("   sendings exactly equal to the mean of their corner: %.2f%%" % (100 * np.mean(left < .01)), "; corners sent more than once", (n > 1).sum(), ", of them always in one colour %.1f%%" % (100 * np.mean(np.bincount(idx, left > .01, len(S))[n > 1] == 0)))
print("   corners of the divided surface", len(S), "; sent at least once", (n > 0).sum(), "; each sent", round(len(idx) / (n > 0).sum(), 2), "times on average; one sending from the mean of all, levels: median %.2f, 95%% %.2f" % tuple(np.percentile(left, [50, 95])))

big, small = level(V), level(use); print("   places of the larger corners", big.min(0).round(1), big.max(0).round(1)); hexes = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
ramp = np.array([hexes(h) for h in ("#8f5ad6", "#6a78e0", "#3f97dc", "#2fb5b5", "#37bf7a", "#8fc93f", "#d9c132", "#f0952e")]); t = np.linspace(0, 1, 2667); col = np.stack([np.interp(t, np.linspace(0, 1, 8), ramp[:, k]) for k in range(3)], 1)
about = (big.min(0) + big.max(0)) / 2 - 127.5      # the model turns about its own middle; the .obj keeps the colours as places
def part(name, P, a, *rest, **kw): u, q = np.unique(a, return_inverse=True); return model.faces(name, P[u] - about, q.reshape(-1, 4), *rest, **kw)
tinted = part("Order of sending", big[f[:2667]].reshape(-1, 3), np.arange(2667 * 4).reshape(-1, 4), "#ffffff", hidden=True); tinted["tints"] = model._part("points", "", big[:1], None, np.repeat(col, 4, 0), 1, False)["tints"]
last = part("Last five, not sent whole", big, f[2667:], "#ffffff", hidden=True); five = big[f[2667:]].mean(1); print("   middles of the last five", five.round(0).tolist())
model.save(O + "point-surface.model.json", "POINT, the recovered surface", [part("Small faces, as sent", small, I[:2667].reshape(-1, 4), "#5aa9ff"), part("Larger faces", big, f[:2667], "#d9c7a0", hidden=True), tinted, last], labels=[(five[k] - about, str(2668 + k), 3) for k in range(5)], box=False)
with open(O + "point-surface.obj", "w") as h:
    print("# POINT, the 2,672 larger faces, recovered from the colours by the unfavorable-semicircle project. x = red, y = green, z = blue, in levels from 0 to 255.\n# The faces are in the order in which they were sent. Subdivision Surface (Catmull-Clark) at level 2 gives the 42,672 small faces of the videos.\n# The last five faces were never sent whole; they are calculated from the closed surface.", file=h)
    for v in big: print("v %.2f %.2f %.2f" % tuple(v), file=h)
    for n, a in (("sent", f[:2667]), ("never_sent_whole", f[2667:])): print("g", n, file=h); [print("f %d %d %d %d" % tuple(q + 1), file=h) for q in a]
