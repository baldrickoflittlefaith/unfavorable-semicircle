"""RATE's part 1 read without a grid with the main sample A00, against the same sample in BROTHER 16.   WORK=.. DICT=.. python -B rate1.py > rate1.txt"""
from reader import *; import scipy.signal as ss
z = np.load(os.environ["DICT"]); L = int(.453 * SR); r = ss.resample_poly(z["r00"], 3, 4).astype("f4"); Y = ready("RATE", 545)[:, :210 * SR]; S = Sound(Y); FS = list(range(-24, 25)); D_ = [atoms(r, FS, L)]; thr = [bound(S, r, FS, L)]; n = sorted({(round(x[3] / SR, 2), x[2]) for x in read(S, D_, thr, FS)})
R = []; [R.append(x) for x in n if not any(abs(x[0] - y[0]) < .06 and x[1] == y[1] for y in R)]
B = []; [B.append((float(q["seconds"]), int(q["semitone"]))) for q in csv.DictReader(open(D / "shared-16.tsv"), delimiter="\t") if q["sample"] == "A00" and not any(abs(float(q["seconds"]) - y[0]) < .06 and int(q["semitone"]) == y[1] for y in B)]
print("RATE part 1:", " ".join("%d@%.2f" % (s, t) for t, s in R)); print("BROTHER 16 times 1.132:", " ".join("%d@%.2f" % (s, t * 1.132) for t, s in B))
best = max((sum(any(abs(t * f + d - u) < .06 and s == q for u, q in R) for t, s in B), -abs(d), f, d) for f in np.arange(1.130, 1.1341, .0002) for d in np.arange(-1, 1.01, .02)); print("BROTHER 16's notes found in RATE's part 1:", best[0], "of", len(B), "at factor %.4f, shift %.2f s; notes in RATE's part 1: %d" % (best[2], best[3], len(R)))
