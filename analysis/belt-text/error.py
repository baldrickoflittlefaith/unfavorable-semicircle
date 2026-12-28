"""error.py WORK SCALE : step 2. Error of a value in steps: single playings from pairs (join.txt), averages from two halves of the playings of a strand."""
import sys, pickle, warnings, numpy as np
warnings.simplefilter("ignore"); W, S = sys.argv[1], float(sys.argv[2]); rng = np.random.default_rng(2)
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    M = s["M"]
    if len(M) < 4: continue
    p = int(np.nanstd(np.nanmedian(M, 0)[1::2]) > np.nanstd(np.nanmedian(M, 0)[::2])); M = M[:, p::2]; r = []; one = []
    for _ in range(20):
        i = rng.permutation(len(M)); a, b = M[i[:len(M)//2]], M[i[len(M)//2:]]; k = (np.isfinite(a).sum(0) >= 2) & (np.isfinite(b).sum(0) >= 2)
        if k.sum() < 100: continue
        x, y = np.nanmedian(a[:, k], 0), np.nanmedian(b[:, k], 0); g = (x@x)/(x@y); d = x-g*y; r.append((1.4826*np.median(np.abs(d-np.median(d)))/2, d.std()/2, k.sum()))
    k = np.isfinite(M).sum(0) >= 3; m = np.nanmedian(M[:, k], 0); d = (M[:, k]-m); one = 1.4826*np.nanmedian(np.abs(d))
    if r: q = np.median(r, 0); print(f"strand {n}: {len(M)} playings; one reading against the middle {one*S:.1f} steps; average of all, from halves: middle error {q[0]*S:.1f}, spread {q[1]*S:.1f} steps ({int(q[2])} values)")
