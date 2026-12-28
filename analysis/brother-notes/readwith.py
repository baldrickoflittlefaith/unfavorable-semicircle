"""Reads one soundtrack with the samples learned from another.   python -B readwith.py DICTVIDEO LENGTH TARGET OFFSET [t0 t1]   -> FOLDER/with-DICT-TARGET.tsv; OFFSET in semitones (target = dictionary's own pitch + whole semitones + OFFSET)"""
from reader import *
a, l, b, off = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]); z = np.load(W / ("dict-%s-%s.npz" % (a, l))); refs = [z[k] for k in sorted(z.files)]; Y = ready(b if b == "RATE" else int(b)); t0 = 0.
if len(sys.argv) > 5: t0 = float(sys.argv[5]); Y = Y[:, int(t0 * SR):int(float(sys.argv[6]) * SR)]
L = int(float(l) * SR * 2 ** (-min(off, 0) / 12)); FS = list(range(-24, 25)); S = Sound(Y); D_ = [atoms(r, FS, L, off=off) for r in refs]; thr = [bound(S, r, FS, L, off) for r in refs]; nt = read(S, D_, thr, FS); live = np.stack([level(y, .1) > .2 for y in Y]); cov = np.zeros_like(live)
for c, i, s, k, q, u, j, w in nt: cov[c, k:k + len(D_[i][3 * j])] = True
with open(W / ("with-%s-%s.tsv" % (a, b)), "w") as f:
    print("side", "sample", "semitone", "seconds", "likeness", "times_backwards", sep="\t", file=f); [print("LR"[c], "S%02d" % i, s, "%.4f" % (t0 + k / SR), "%.3f" % q, "%.2f" % u, sep="\t", file=f) for c, i, s, k, q, u, j, w in sorted(nt, key=lambda x: x[3])]
print("samples of", a, "in", b, ": notes", len(nt), "time covered %.2f" % ((cov & live).sum() / live.sum()), "notes per sample", np.bincount([x[1] for x in nt], minlength=len(refs)).tolist(), flush=True)
