"""Addition 3 of CHECKS.txt: do tests 1 and 2b still work with errors as large as HARVEST's? PYTHON -B analysis/harvest-list/noisy.py WORK"""
import sys; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, core as C, rect as T, inside as I
rng = np.random.default_rng(11); Z = [np.load(C.W + "/planted%d.npz" % k) for k in (0, 1)]
for i in (0, 1, 2, 3, 4, 5, 6, 7, 20, 21):
    z = Z[i % 2]; info = [v for v in z["info"] if v[0] == str(i)][0]; n = int(info[2]); x = z["x%d" % i].astype(np.float32); s = 1.8
    while True:
        y = x.copy(); y[..., :2] += np.repeat(rng.normal(0, s, (70, 50, 2)), 14, 1); y = np.round(y).clip(0, 255).astype(np.float32); g = C.cube(C.squares(y)[0][:45])[0]; B = C.boxes(C.squares(y)[0][:45], g); m = np.mean([C.place(C.FULL, b, 36.)[1] for b in B])
        if m >= 19.76: break
        s += .15
    w = I.seams(y, g); print("%s %d, true n %d, errors %.2f levels, miss %.2f | 2b: best n %d, seams %d, elsewhere %d, mark %s, %s" % (info[1], i, n, s, m, w["n"], w["hits"], w["far"], "met" if w["ok"] else "missed", "right" if abs(w["n"] - n) <= 1 else "wrong"), flush=True)
    if i < 4: print("   " + T.line("rectangle:", T.fit(y, list(range(0, 45, 2)), list(range(1, 45, 2)), 0, T.LOW)), flush=True)
