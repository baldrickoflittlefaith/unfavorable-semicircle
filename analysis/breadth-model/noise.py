"""E0: every edge measured twice, from the even and the odd faces.   nice PYTHON -B analysis/breadth-model/noise.py WORK > analysis/breadth-model/noise.txt   Leaves WORK/E.npy (15,565 x 2 x 3, levels from the middle)."""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); from spin import frames, model, STEP
W = sys.argv[1]; CEN = np.array([111.2, 107., 109.]); ST = 1.006; out = []; H = []
for v, start, cut in ((0, 0, 48849), (1, 9, 0)):
    P, g, c = frames(v); m = g >= cut; P, g, c = P[m], g[m] - cut, c[m]; full = model(P, g, c, start, CEN, ST)[0]; k = g - start; ok = k >= 0; n = int(k.max() // 16 + 1); two = []
    for h in (0, 1):
        # n bands in both halves, a dummy last row keeps the shape
        s = ok & (k % 16 % 2 == h); A = np.full((n, 2, 3), np.nan); a = model(P[s], g[s], c[s], start, CEN, ST)[0]; A[:len(a)] = a; two.append(A)
    out.append(full); H.append(np.array(two))
E = np.concatenate([out[0][:-1], out[1]]); D = np.concatenate([H[0][:, :-1], H[1]], 1); d = (D[0] - D[1]) / 2; np.save(W + "/E.npy", E); np.save(W + "/halves.npy", D)
r = np.linalg.norm(E, axis=-1); print("edges", len(E), "missing halves", int(np.isnan(d).any((1, 2)).sum()))
for a, b in ((0, 7), (7, 14), (14, 30), (30, 68), (68, 120)):
    q = d[(r >= a) & (r < b)]; q = q[~np.isnan(q).any(1)]; print(f"ends {a}-{b} levels out: spread of one coordinate of the full average x, y, z:", (np.sqrt((q ** 2).mean(0))).round(3).tolist(), "middle", np.median(np.abs(q), 0).round(3).tolist(), "bias of z", q[:, 2].mean().round(3))
