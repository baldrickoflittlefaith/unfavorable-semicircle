"""A second, separate check of the clips that repeat every 160 samples: between the first and last sound, how often does a clip move on
to a new block instead of repeating the last?  A GSM player given random bytes moves on 1 time in 16.
Run in this folder: python3 -I gsm_check.py > gsm_check.txt      c9b009c9 (steady noise) is there for comparison."""
import pickle, numpy as np
d = pickle.load(open("../inputs/noise.pkl", "rb")); z = lambda m: (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-9)
for k in ("f47ccf3f", "5e1085c4", "6c5ca3fd", "c9b009c9"):
    x = np.asarray(next(v for q, v in d.items() if q.startswith(k))["a"]); x = (x if x.ndim == 1 else x[:, 0]).astype(float); best = None
    for o in range(160):                                     # the block grid is the offset where blocks repeat best
        n = (len(x) - o) // 160; f = x[o:o + n * 160].reshape(n, 160); on = np.flatnonzero(f.std(1) > .01); f = f[on[0] + 1:on[-1]]
        c = (z(f[:-1]) * z(f[1:])).mean(1); s = np.median(np.minimum(c, 1)) + (c > .8).mean()
        if best is None or s > best[0]: best = (s, o, c)
    c = best[2]; low = c < .8; e = np.diff(np.r_[0, low.astype(int), 0]); runs = np.flatnonzero(e == -1) - np.flatnonzero(e == 1); long = runs[runs >= 5].sum()
    # runs of 5 or more are mostly near-silent stretches, where blocks can't be told apart; count again without them
    print(k, "blocks with sound", len(c) + 1, "| grid offset", best[1], "| moved on 1 time in", round(len(c) / max(1, low.sum()), 1), "| without long runs, 1 in", round((len(c) - long) / max(1, runs[runs < 5].sum()), 1))
