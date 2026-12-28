"""Added after the result: harder damage.   PYTHON -B reach.py > reach.txt"""
import lists; from lists import *
s = depth_shape(); l, q, iv, n0 = s; plain = lists.damage; slow = lambda tok, *a, **k: plain([np.interp(np.arange(0, len(t)-1, 1/1.5), np.arange(len(t)), t) for t in tok], *a, **k)
for name, shape, dam, err in (("10% removed and 10% false", s, plain, .10), ("noise 6 dB stronger", (l+3*q, 4*q, iv, n0), plain, .04), ("words 1.5 times slower", s, slow, .04)):
    lists.damage = dam
    for kind in "ABD":
        o = []
        for seed in range(2000, 2010):
            x, n, want, note, rng, on = make(kind, seed, shape=shape); S = like_late(x, events_with_errors(x, rng, n, err, err)); z, d, lim = found(scores(S, rng, 300)); o.append((z, d, want, z > lim, z > lim and right(d, want)))
        print(f"{name} | {kind}: above the line {sum(a[3] for a in o)} of 10, and right distance {sum(a[4] for a in o)} | score lowest {min(a[0] for a in o):.1f}, middle {np.median([a[0] for a in o]):.1f} | distances", " ".join(f"{a[1]}/{a[2]}" for a in o), flush=True)
