"""table_scan.py DIR_OF_NPY [LIST.tsv]: function-table test of CHECKS.txt on values read by bytes5k.py."""
import sys, pathlib, numpy as np
nm = {l.split("\t")[0]: l.rstrip("\n").split("\t")[4].split("/")[-1] for l in open(sys.argv[2])}; rng = np.random.default_rng(0)
def cc(a, b): a = a-a.mean(0); b = b-b.mean(0); return (a*b).sum(0)/np.sqrt((a*a).sum(0)*(b*b).sum(0)+1e-30)
def hits(y, w, shuffle=False):
    H = []
    for s in range(0, len(y)-1012*w, 1000*w):
        r = y[s:s+1012*w].reshape(-1, w)
        if shuffle: r = r[rng.permutation(len(r))]
        a = r[:1000]; n = lambda d: cc(a, np.roll(np.concatenate([r, r[:1]]), -4, 1)[d:d+1000] if 0 else r[d:d+1000][:, [(i-4) % w for i in range(w)]])   # place i with place i-4 of a later row
        c = n(1); other = np.max([np.abs(n(d)) for d in [0]+list(range(2, 11))], 0); c = np.where(np.arange(w) >= 4, c, 0); ok = (c >= .5) & (c >= 2*other)
        if ok.any(): p = int(np.argmax(np.where(ok, c, 0))); H.append((s//w//1000, p, round(float(c[p]), 2)))
    return H, len(range(0, len(y)-1012*w, 1000*w))
for f in sorted(pathlib.Path(sys.argv[1]).glob("*_0.npy")):
    y = np.load(f).astype(float); i = f.name[:8]; h, n = hits(y, 12); hs = hits(y, 12, True)[0]; h11 = hits(y, 11)[0]; h13 = hits(y, 13)[0]
    print(f"{nm.get(i, i)[:32]:32s} windows {n}, table in {len(h)} | shuffled {len(hs)}, rows of 11 {len(h11)}, rows of 13 {len(h13)} | (window, place, likeness)", h[:6], "...", h[-3:] if len(h) > 6 else "")
