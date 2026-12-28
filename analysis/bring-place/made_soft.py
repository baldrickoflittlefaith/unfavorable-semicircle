"""python made_soft.py > made-soft.txt : as made.py limits (sum), but the terrain is blurred, or fills only the right-hand half, or is cut to black and white, before it goes under BRING's noise. Thresholds from made-limits.txt."""
from made import *
mp = light_map()
for s, th in ((16., .236), (64., .216)):
    T = [(place(i, s), cut("s2cloudless_3857", *place(i, s))) for i in range(10)]
    for nm, f in (("sharp", lambda t: t), ("blurred by 2 pixels", lambda t: N.gaussian_filter(t, 2)), ("blurred by 4 pixels", lambda t: N.gaussian_filter(t, 4)), ("right half only", lambda t: np.where(np.arange(147) < 73, t.mean(), t)), ("black and white", lambda t: (t > np.median(t)) * 1.)):
        print("%.0f m, %s: found of 10 at v = 0.05 0.1 0.15 0.2 0.35:" % (s, nm), *[sum(asked(Picture(mix(f(t), moved(i), v, "sum"), MASK, 1.5, 6), mp, p, i) > th for i, (p, t) in enumerate(T)) for v in (.05, .1, .15, .2, .35)], flush=True)
