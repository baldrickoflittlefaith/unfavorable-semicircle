"""Record sizes, second by second, over the three FORMs, neighbours with the same size joined.  python3 -B sections.py FOLDER_WITH_FORMn.npy
Same rule as analysis/unstretched/rows.py (best row-to-row likeness), with sizes 7.5 to 4,200 and the smallest size within 0.03 of the best, so that 56 isn't reported as 112. Only seconds with likeness 0.6 or more."""
import sys, numpy as np
R = 44100
for q in range(3):
    x = np.load(sys.argv[1] + "/form%d.npy" % q, mmap_mode="r")[0]; out = []
    for s in range(len(x) // R):
        v = np.asarray(x[s * R:(s + 1) * R], float); v = v - v.mean(); F = np.fft.rfft(v, 1 << 17); a = np.fft.irfft(np.abs(F) ** 2)[:4300] / np.arange(R, R - 4300, -1); a /= a[0] + 1e-12
        i = np.arange(8, 4200); pk = i[(a[i] >= a[i - 1]) & (a[i] >= a[i + 1])]; b = a[pk].max() if len(pk) else 0; p = int(pk[a[pk] >= b - .03][0]) if b >= .6 else 0
        if out and out[-1][2] == p: out[-1][1] = s + 1; out[-1][3].append(b)
        else: out.append([s, s + 1, p, [b]])
    print("FORM %d:" % q, "; ".join("%d-%d s: %d (%.2f)" % (a, b, p, np.mean(r)) for a, b, p, r in out if p and (b - a > 1 or np.mean(r) > .8)))
