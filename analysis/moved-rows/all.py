"""Marks 1 to 3 on every picture, rows and columns.   PY -B analysis/moved-rows/all.py WORK   -> WORK/all.pkl (every shift) and lines on the screen
Continues where it stopped: a picture already in WORK/all.pkl is passed over."""
import sys, os, pickle, time; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
W = sys.argv[1] + "/all.pkl"; D = pickle.load(open(W, "rb")) if os.path.exists(W) else {}
def middle(a):
    "the 400 rows with most going on, stepping by 100"
    if len(a) <= 400: return a
    v = [(a[i:i + 400] >= 50).any(2).mean() * (a[i:i + 400].std() + 1) for i in range(0, len(a) - 399, 100)]; i = int(np.argmax(v)) * 100; return a[i:i + 400]
for n, a in load().items():
    for side in ("rows", "columns"):
        if (n, side) in D: continue
        t = time.time(); b = a if side == "rows" else a.transpose(1, 0, 2); g = np.random.default_rng(7); r = {"real": test(b)}; c = middle(b); r["noise"] = test(c[g.permutation(len(c))], folds=(0, 1), orders=40)
        for M in (5, 10, 25, 60):
            d = g.integers(-min(M, b.shape[1] // 4), min(M, b.shape[1] // 4) + 1, len(c)); o = test(move(c, d), folds=(0, 1), orders=40); r[M] = o; q = o[best(o)]; e = q["d"][0] - d; r[M, "right"] = float(np.mean(abs(e - slow(e)) <= (4 if "coarse" in best(o) else 2)))
        D[n, side] = r; pickle.dump(D, open(W + ".new", "wb")); os.replace(W + ".new", W); print(f"{n}, {side}  {a.shape[1]} x {a.shape[0]}  %.0f s" % (time.time() - t))
        print("    ", line(r["real"])); print("     rows shuffled:", r["noise"][best(r["noise"])]["cls"], "| planted:", ", ".join(f"{M}: {r[M][best(r[M])]['cls']} ({r[M, 'right']:.2f} right)" for M in (5, 10, 25, 60)), flush=True)
