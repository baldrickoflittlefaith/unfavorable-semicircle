"""blocks_rule3.py > blocks_rule3.txt : how far the 23 borders fix the places of the silent characters. Plan: CHECKS-blocks.txt. Run from the project folder. Needs numpy."""
import contextlib, io, sys
import numpy as np
src = open("analysis/holdout-page/blocks_rule2.py").read().split('print("fixed rule')[0]
exec(src)
R = np.random.default_rng(3); L = np.array(ends); n = 100000
a = np.array([fit(np.r_[L, R.integers(0, N + 1, 11)]) for _ in range(n)])
print("(a) line ends kept, 11 marks at random places, %d times: with 23: %d; best %d, middle %d" % (n, (a == 23).sum(), a.max(), np.median(a)))
print("(b) line ends kept, 11 further characters at the end of the turn:", fit(np.r_[L, [N] * 11]))
b = np.array([fit(np.r_[L, R.choice(L, 11)]) for _ in range(n)]); print("    11 blank lines after line ends chosen at random, %d times: with 23: %d; best %d" % (n, (b == 23).sum(), b.max()))
print("(c) each silent character alone: how many heard characters it can move back and on with all 23 kept")
for i, s in enumerate(silent):
    def reach(d):
        k = 0
        while 0 <= s + d * (k + 1) <= N:
            p = silent.copy(); p[i] = s + d * (k + 1)
            if fit(p) < 23: break
            k += 1
        return k
    print("   %-8s after %-14r -%d +%d" % ("mark" if i < len(marks) else "line end", "".join(heard[max(0, s - 12):s]), reach(-1), reach(1)))
