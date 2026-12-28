"""Test 3b.   python -B rows.py A,A,.. B,B,..   (RATE1 = RATE's part 1, read with the samples of 16)"""
import sys, os, collections, numpy as np; from pathlib import Path; import voices; from alike import *
W = Path(os.environ["WORK"]); rg = np.random.default_rng(8); F = factors()
def rows(v): f = W / ("with-16-RATE.tsv" if v == "RATE1" else "notes-%s-0.40.tsv" % v); V, _ = voices.voices(f); o = [(k, V[k]) for k in sorted(V, key=lambda k: -len(V[k])) if len(V[k]) >= 12 and len({s for _, s in V[k]}) >= 3]; return o[:6]
def test(T, t, p, n): z = np.zeros(len(t), int); v = T.best(t, z, p, True); m = [T.best(t, z, rg.permutation(p)) for _ in range(n)]; return v, np.array(m)
for lab in ("forwards", "B reversed"):
    num = 0; first = []
    for a in sys.argv[1].split(","):
        for b in sys.argv[2].split(","):
            if a == b: continue
            for kb, rb in rows(b):
                e = max(t for t, _ in rb); q = rb if lab == "forwards" else sorted((e - t, s) for t, s in rb); T = Target([t for t, _ in q], np.zeros(len(q), int), [s for _, s in q], F)
                for ka, ra in rows(a):
                    for s in range(0, 180, 40):
                        w = [(t - s, x) for t, x in ra if s <= t < s + 40]
                        if len(w) < 10 or len({x for _, x in w}) < 3: continue
                        t, p = np.array([x[0] for x in w]), np.array([x[1] for x in w]); num += 1; v, m = test(T, t, p, 50)
                        if v[0] > m.max(): first.append((a, ka, s, b, kb, len(w), v, T, t, p))
    print("%s %s with %s: windows %d; above all 50 orders %d (chance %.1f)" % (lab, sys.argv[1], sys.argv[2], num, len(first), num / 51), flush=True)
    for a, ka, s, b, kb, n, v, T, t, p in first:
        _, m = test(T, t, p, 1000); sh = (m >= v[0]).mean()
        if sh == 0: _, m = test(T, t, p, 5000); sh = (m >= v[0]).mean()
        if sh <= .002: print("   %s %s %d s in %s %s: %d of %d notes, time x%.3f, step %+d, from %.1f s; as good %.4f (%d orders)%s" % (a, ka, s, b, kb, v[0], n, v[1], v[2], v[3], sh, len(m), "  LEAD" if sh <= .05 / num or (sh == 0) else ""), flush=True)
