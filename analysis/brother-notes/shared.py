"""Test 1: the six main samples of RATE laid on BROTHER 16 and 13.   WORK=FOLDER DICT=dict.npz(of rate-parts/sort.py) python -B shared.py 16|13   -> shared-V.tsv"""
from reader import *; import scipy.signal as ss
v = int(sys.argv[1]); z = np.load(os.environ["DICT"]); use = [0, 1, 3, 4, 7, 18]; L = int(.40 * SR); OFF = .147; Y = ready(v); FS = list(range(-24, 25)); rg = np.random.default_rng(6)
refs = [ss.resample_poly(z["r%02d" % i], 3, 4).astype("f4") for i in use]; S = Sound(Y); D_ = [atoms(r, FS, L, off=2 + OFF) for r in refs]; thr = [bound(S, r, FS, L, 2 + OFF) for r in refs]; nt = read(S, D_, thr, FS)
with open(D / ("shared-%d.tsv" % v), "w") as f:  # semitone = pitch in RATE's count (A00 at 3:40.5 of RATE = 0) at the same tempo; the factor 1.132 is 2.147 semitones
    print("side", "sample", "semitone", "seconds", "likeness", "times_backwards", sep="\t", file=f); [print("LR"[c], "A%02d" % use[i], s, "%.4f" % (k / SR), "%.3f" % l, "%.2f" % q, sep="\t", file=f) for c, i, s, k, l, q, j, u in sorted(nt, key=lambda x: x[3])]
for g in (1., .5):
    Z = torch.tensor(Y, device=G); pl = []
    while len(pl) < 100:
        c, k, i, s = int(rg.integers(2)), int(rg.integers(S.n - L)), int(rg.integers(6)), int(rg.integers(-12, 13)); a = D_[i][3 * (s + 24) + 1]
        if any(c == b[0] and abs(k - b[3]) < L for b in pl): continue
        Z[c, k:k + len(a)] += a * float(g * torch.tensor(Y[c, k:k + len(a)]).norm()); pl.append((c, i, s, k))
    n2 = read(Sound(Z.cpu().numpy()), D_, thr, FS); print("planted, level", g, ":", sum(any(x[0] == c and x[1] == i and x[2] == s and abs(x[3] - k) < 300 for x in n2) for c, i, s, k in pl), "of 100 right")
print(v, "notes", {("A%02d" % use[i]): dict(collections.Counter(x[2] for x in nt if x[1] == i).most_common()) for i in range(6)})
