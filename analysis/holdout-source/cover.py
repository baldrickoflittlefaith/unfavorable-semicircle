"""cover.py POINTS.npz CORPUS.bin CORPUS.tsv HITS.tsv OUT.tsv : every row of 120 points of the sound (one each 60) on every byte of each package that holds the common stretch; which package explains most rows? Luck: the rows backwards."""
import sys, numpy as np
from scipy import fft as sf
P = np.load(sys.argv[1])["P"][:10850]; L = 120; R = []; at = []
for i in range(0, len(P)-L, 60):
    q = P[i:i+L]
    if np.isfinite(q).all() and q.std() > 8: q = np.clip(q, -60, 160); q = q-q.mean(); R.append(q/np.linalg.norm(q)); at.append(i)
R = np.array(R); at = np.array(at); M = np.memmap(sys.argv[2], "i1", "r"); want = {l.split("\t")[3] for l in open(sys.argv[4]) if "backwards" not in l and float(l.split("\t")[0]) > .85}; out = open(sys.argv[5], "w"); FF = {}
def rows(b):
    n = 1 << int(np.ceil(np.log2(len(b)+L)))
    if n not in FF: FF.clear(); FF[n] = [sf.rfft(X, n, axis=1).conj().astype("c8") for X in (R, R[::4, ::-1])]
    m = len(b)-L+1; c1 = np.r_[0, np.cumsum(b)]; c2 = np.r_[0, np.cumsum(b*b)]; s = c1[L:]-c1[:-L]; e = np.sqrt(np.maximum(c2[L:]-c2[:-L]-s*s/L, L*9.)); B = sf.rfft(b.astype("f4"), n); o = []
    for F in FF[n]:
        v = np.zeros(len(F)); p = np.zeros(len(F), int)
        for k in range(0, len(F), 16): c = sf.irfft(F[k:k+16]*B, n, axis=1)[:, :m]/e; j = c.argmax(1); p[k:k+16] = j; v[k:k+16] = c[np.arange(len(j)), j]
        o += [v, p]
    return o
if __name__ == "__main__":
    print(len(R), "rows;", len(want), "packages")
    for l in open(sys.argv[3]):
        r = l.rstrip("\n").split("\t")
        if r[4] not in want: continue
        z = min(int(r[1]), 4000000); b = np.array(M[int(r[0]):int(r[0])+z], float); v, p, vb, _ = rows(b); out.write("%s\t%d\t%d\t%d\t%.2f\t%s\n" % (r[4], z, (v > .9).sum(), (v > .85).sum(), vb.max(), " ".join("%d:%.2f@%d" % (a, x, y) for a, x, y in zip(at, v, p) if x > .85))); out.flush()
