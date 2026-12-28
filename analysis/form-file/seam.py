"""Where is the left edge of the 46 pictures? Likeness of blocks 3 apart by column, in groups of pictures. python3 -B seam.py FORM2.npy   A true edge: one narrow drop at the same column in every group."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r")[0]; np.set_printoptions(linewidth=250, precision=0, suppress=True); E0 = 27759405
for w, e in ((128, E0), (64, E0 - 46 * 131072)):
    Q = np.asarray(x[e - 46 * w * w * 8:e + 64], float); tot = []
    for g in (range(4, 10), range(10, 18), range(18, 27), range(27, 36), range(36, 46)):
        A = []
        for i in g:
            for y in range(27 * w // 128, 98 * w // 128): a = (i * w + y) * w * 8; A.append(Q[a:a + (w + 3) * 8].reshape(-1, 8).mean(1))
        A = np.array(A); c = np.array([np.corrcoef(A[:, k], A[:, k + 3])[0, 1] for k in range(w)]); d = np.array([c[[k % w, (k + 1) % w, (k + 2) % w]].mean() - (c[[(k - 3) % w, (k - 2) % w, (k - 1) % w, (k + 3) % w, (k + 4) % w, (k + 5) % w]]).mean() for k in range(w)])      # dip 3 wide against its neighbours
        tot.append(d); k = np.argsort(d)[:3]; print("%3d blocks, pictures %d-%d: deepest narrow drops start at columns" % (w, g[0] + 1, g[-1] + 1), k, "depth", np.round(d[k], 2), "| at the assumed edge (%d): %.2f" % (w - 3, d[w - 3]))
    t = np.mean(tot, 0); k = np.argsort(t)[:3]; print("   all groups:", k, np.round(t[k], 3), "spread of the others %.3f" % t.std())
