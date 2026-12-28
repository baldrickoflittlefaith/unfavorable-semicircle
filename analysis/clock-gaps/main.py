"""Test 2 of CHECKS.txt: each season with gaps from the times alone, against 3 x 1,000 copies.   main.py > main.txt, one line for each case in main.tsv"""
from lib import *; COP = 1000; T_ = open('analysis/clock-gaps/main.tsv', 'w'); T_.write('season\trule\tgaps\tshare\tS\twidth\tS_as_posted\twidth_as_posted\tslid_mean\tslid_sd\tslid_max\tslid_as_high\tswapped_mean\tswapped_max\tswapped_as_high\tshuffled_max\tshuffled_as_high\tS_near_100\tresult\n')
for s in SEASONS:
    x, t = clock(s); y = flat(x); n = len(y); s0, w0 = score(y, np.zeros(n, int)); print(f'season {s}: {n} videos; as posted S {s0:.3f} at {w0}', flush=True)
    for q, r in enumerate(RULES):
        k = rule(t, r); g = np.random.default_rng([int(s.strip("b")), q]); v = peak(like(y, k)); S, w = score(y, k); a = np.array([score(y, slid(k, g))[0] for _ in range(COP)]); b = np.array([score(y, swapped(k, g))[0] for _ in range(COP)]); c = np.array([score(y[near(n, g)], k)[0] for _ in range(COP)])
        h = [int((u >= S).sum()) for u in (a, b, c)]; res = 'PASS' if max(h) <= 1 and S > s0 else 'lead' if max(h[:2]) <= 10 or max(h) <= 1 else 'no'
        T_.write('\t'.join(map(str, (s, r, k.sum(), round(k.sum() / (n + k.sum()), 3), round(S, 4), w, round(s0, 4), w0, round(a.mean(), 4), round(a.std(), 4), round(a.max(), 4), h[0], round(b.mean(), 4), round(b.max(), 4), h[1], round(c.max(), 4), h[2], round(v[58:63].max(), 4), res))) + '\n'); T_.flush()
        print(f'   {r}: {k.sum()} gaps ({k.sum() / (n + k.sum()):.0%}); S {S:.3f} at {w}; as high: slid {h[0]}, exchanged {h[1]}, shuffled {h[2]} of {COP}; slid copies {a.mean():.3f}, highest {a.max():.3f}; exchanged {b.mean():.3f}, highest {b.max():.3f}; best at 98 to 102: {v[58:63].max():.3f} -> {res}', flush=True)
