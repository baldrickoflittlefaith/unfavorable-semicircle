"""Step 1: every bar in every series.  Tallest, average, share equal to the bar before it, likeness to the row above at the picture's width (r), and the largest
likeness of the bar in one video to the same bar in another.  Picture = likeness to the row above beyond 5 standard errors.  Also the rule, video by video."""
import numpy as np
from window import P, RULE, misses
for n, w, per in (("rate", 128, 16384), ("belt", 365, 5500), ("brother", 100, 180)):
    a = np.fromfile(P + n + ".col", np.uint8).reshape(50, -1).astype(int); N = a.shape[1]; print(f"\n{n}: {N} readings\nbar levels tallest mean  same-as-previous-bar  r-row-above  r-next-reading  sort"); c = {}
    for k in range(50):
        x = a[k]; r = lambda g: 0 if x.std() == 0 else np.corrcoef(x[g:], x[:-g])[0, 1]
        s = "constant" if x.std() == 0 else "picture" if max(r(w), r(1), r(2)) * N ** .5 > 5 else "noise"; c.setdefault(s, []).append(k + 1)
        if (x == a[k - 1]).all() and k: c.setdefault("copy of bar before", []).append(k + 1)
        print(f"{k + 1:3} {len(np.unique(x)):6} {x.max():6} {x.mean():6.1f} {np.mean(x == a[k - 1]) if k else 0:10.3f} {r(w):14.3f} {r(1):12.3f}   {s}")
    print({s: (len(v), v) for s, v in c.items()}); m = misses(a, RULE).any(0); print("readings that break the rule, by video:", [int(m[i:i + per].sum()) for i in range(0, N, per)])
