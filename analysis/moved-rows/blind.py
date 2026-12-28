"JALVINSACH without its grid: are the known shifts found when nothing is told?   PY -B analysis/moved-rows/blind.py WORK > .../blind.txt"
import sys, pickle; sys.path.insert(0, "analysis/moved-rows")
from engine import *
T = np.array([18,6,15,-15,-8,10,15,-12,5,9,-6,-9,12,24,17,4,22,-18,22,10,-15,-7,-20,1,11,-5,-8,-9,-12,-8,3,2,-12,-8,-17,-16,6,-19,0,-4,7,7,13]); o = pickle.load(open(sys.argv[1] + "/all.pkl", "rb"))["JALVINSACH, no grid", "rows"]["real"]; E = np.load("analysis/jalvinsach-whole/shifts.npz")["s"]; g = np.random.default_rng(1); r = np.arange(2, 251); low = (r >= 45) & (r % 12 != 7)
def f(u, v, c): return np.mean(abs(u - v - c) <= 4)
for k in ("dots middle", "dots coarse"):
    for i, d in enumerate(o[k]["d"]):
        a = d[1:44]; c = np.median(a - T); q = max(f(a, p, np.median(a - p)) for p in (g.permutation(T) for _ in range(1000))); u, v = d[1:][low], E[low]; e = np.median(u - v); print(f"{k}, quarter {i + 1} left out: rows 2 to 44 within 4 pixels of the known shifts {f(a, T, c):.2f} (one common shift {c:+.0f}); 1,000 orders at most {q:.2f}; rows 45 to 250 within 4 pixels of the older estimate {f(u, v, e):.2f}, orders at most {max(f(u, p, np.median(u - p)) for p in (g.permutation(v) for _ in range(1000))):.2f}")
