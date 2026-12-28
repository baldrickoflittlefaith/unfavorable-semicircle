"""P8.   nice PYTHON -B analysis/blender-steps/point_plane.py WORK > analysis/blender-steps/point_plane.txt"""
import sys; sys.argv = [sys.argv[0], sys.argv[1]]; import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): src = open("analysis/blender-steps/point_miss.py").read().split("def place")[0]; exec(src)
def plane(nm, q, k0=None):
    fitc = lambda q: np.linalg.lstsq(np.c_[2 * q, np.ones(len(q))], (q ** 2).sum(1), rcond=None)[0][:3]; mid = fitc(q); F, gap = surface(q, mid); d = cKDTree(q).query(F)[0]; y = d < 1.2; o = []
    for n in Ro.random(4000, random_state=1).as_matrix()[:, :, 0]:
        h = (F - mid) @ n; i = np.argsort(h); c = np.cumsum(~y[i]) - np.cumsum(y[i]); j = int(np.argmax(c)); o.append((c[j], n, h[i[j]]))
    v, n, h = max(o, key=lambda x: x[0]); a = (F - mid) @ n > h; b = [(k, round(float(y[((F - mid) @ n >= h + k) & ((F - mid) @ n < h + k + 4)].mean()), 2)) for k in range(-12, 28, 4) if (((F - mid) @ n >= h + k) & ((F - mid) @ n < h + k + 4)).sum() > 20]
    print(f"{nm}: sent side in cube axes {n.round(2)}, plane {h:.1f} boxes from the ball's middle, {h + (mid - 32) @ n:.1f} from the cube's; faces on the right side sent {y[a].mean():.3f}, on the other {y[~a].mean():.3f}; by height over the plane {b}", flush=True); return n, F, y, mid, a
q = put(G["R6"], G["c6"], L, 6); n, F, y, mid, a = plane("POINT", q); print("   direction in red green blue", (G["R6"] @ n).round(2))
Z = np.load(S + "/ball.npz"); b = Z["q"]; k = (b - 32) @ n > 0; plane("control, ours, half removed", b[k] + r.normal(0, 3 / np.sqrt(3) / bx, (k.sum(), 3)))
w = np.flatnonzero(np.isin(np.arange(len(q)), np.arange(len(q)))); u = (F - mid)[a & ~y]; print("   missing faces on the sent side", len(u), "of", a.sum(), "; share of them whose nearest other missing face is within 2 boxes", (cKDTree(u).query(u, 2)[0][:, 1] < 2).mean().round(2), "; random choice of as many:", np.mean([(lambda z: (cKDTree(z).query(z, 2)[0][:, 1] < 2).mean())((F - mid)[r.choice(np.flatnonzero(a), len(u), False)]) for _ in range(10)]).round(2))
np.savez(S + "/plane.npz", F=F, y=y, a=a, mid=mid, n=n, q=q)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p; f, ax = p.subplots(1, 3, figsize=(20, 7)); e = np.linalg.svd(n[None])[2][1:]
for A, z in zip(ax, (F[y] - mid, F[~y] - mid, q - mid)): A.scatter(z @ e[0], z @ n, s=1); A.set_aspect("equal")
p.savefig(S + "/plane.png", dpi=50)
