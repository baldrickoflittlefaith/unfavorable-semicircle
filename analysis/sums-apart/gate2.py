"""The gate for the second version: the same ten sums.   PY -B gate2.py WORK SUM [SUM ...]     (after sources.py WORK; about 11 minutes a sum)"""
import sys, time
from model2 import *
from gate import SUMS
W = sys.argv[1]
for k in map(int, sys.argv[2:]):
    A, B = SUMS[k - 1].split("+"); t0 = time.time(); al, x, ta, tb, d = planted(W, A, B); rng = np.random.default_rng(200 + k); torch.manual_seed(200 + k); L = wide2(W, rng, A, B); o, base, n = score(choices(x, ta.astype(float), ta, tb)); net, y = solve(W, al, x, L, rng, f"h{k}"); R = choices(x, y, ta, tb); r = score(R)[0]; s = R[:, 2] > 1.386; np.save(f"{W}/h-{k}.npy", y)
    print("%2d\t%s\t%d\t%.3f\t%.3f\t%.3f\t%s\t%.2f\t%.3f\t%.0f s" % (k, SUMS[k - 1], n, o, base, r, "met" if r >= .9 and r >= base + .15 else "not met", s.mean(), (R[s, 0] == R[s, 1]).mean() if s.any() else np.nan, time.time() - t0), flush=True)     # last two: share of choices the network is sure of (0.8 or more), and how many of these are right
