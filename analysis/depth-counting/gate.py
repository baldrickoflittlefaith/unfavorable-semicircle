"""The gate of CHECKS.txt: 20 new lists of each kind.   PYTHON -B gate.py PART PARTS > WORK/gate-PART.tsv     (then gate_sum.py)"""
import time; from lists import *
s = depth_shape(); part, parts = int(sys.argv[1]), int(sys.argv[2]); jobs = [(k, 1000+i) for i in range(20) for k in "ABCDRO"]
for kind, seed in jobs[part::parts]:
    x, n, want, note, rng, on = make(kind, seed, shape=s); st = (loud_events(x, n)+45)/100-.25; miss = np.mean([np.abs(st-a).min() > .45 for a in on]); ev = events_with_errors(x, rng, n); S = like_late(x, ev); r = scores(S, rng, 500); z, d, lim = found(r); a, b, w = others(x, ev, S, d, rng, 300); two = at(r, 2*d)[0] if 2*d <= 70 else np.nan
    print(kind, seed, note, n, want or 0, round(miss, 3), round(z, 2), d, round(lim, 2), *[round(q, 2) for q in (*a, *b, two, *w)], sep="\t", flush=True)
