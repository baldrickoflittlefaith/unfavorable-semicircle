"""coordinator_check.py SCRATCH : written apart from the method, on the layouts it saved.
A. Known pictures and BRILL stretches: of the videos whose true upper neighbour (100 places earlier) is present, how many have it within one column of the place above them? New method, present new and old program.
B. Seasons: a fifth of the videos had their colours hidden while a layout was made. Is a hidden video's colour nearer to the visible video that then stands above it than to the others within 15 columns of that one? Share of others that are farther away: 50% = no knowledge. True order (all five fifths), and copies with runs of 20 to 60 videos in random order (one fifth), same measure."""
import sys, glob, os, numpy as np; S = sys.argv[1]; ls = lambda d: sorted(os.path.basename(f)[:-4] for f in glob.glob(f"{S}/{d}/*.npz"))
sys.path.insert(0, "analysis/straighten2"); from baseline import jobs
def right(p, t):
    at = {int(v): i for i, v in enumerate(t)}; r = [abs(int(p[i])-int(p[at[int(v)-100]])-100) <= 1 for i, v in enumerate(t) if int(v)-100 in at]; return np.mean(r)
R = {}
for k, x, t in jobs():
    if not os.path.exists(f"{S}/new/{k}.npz"): continue
    a = np.load(f"{S}/new/{k}.npz")["pos"]; b = np.load(f"{S}/base/{k}.npz"); kind = "".join(c for c in k.split("-")[0])+" "+k.split("-")[-1]; R.setdefault(kind, []).append([right(a, t), right(b["new"], t), right(b["old"], t)])
print("A. right pairs: new method | present new | present old | cases where the new is best")
for k, v in R.items(): v = np.array(v); print("  %-12s %.3f | %.3f | %.3f | %d of %d" % (k, *v.mean(0), (v[:, 0] > v[:, 1:].max(1)).sum(), len(v)))
def rank(x, p, hid, W):
    p = p.astype(int); at = np.full(p.max()+20, -1); at[p[~hid]] = np.flatnonzero(~hid); o = []
    for i in np.flatnonzero(hid):
        q = p[i]-W
        if q < 0 or at[q] < 0: continue
        w = [at[c] for c in range(max(0, q-15), min(q+16, p[i])) if c != q and at[c] >= 0]
        if len(w) < 8: continue
        d = np.abs(x[i]-x[at[q]]).sum(); e = np.abs(x[i]-x[w]).sum(1); o.append((e > d).mean()+.5*(e == d).mean())
    return np.mean(o), len(o)
print("B. share of the colours nearby that fit a hidden video worse than the one above it")
for s, W in (("17", 100), ("16", 100), ("4", 92)):
    z = np.load(f"{S}/out/{s}-{W}.npz"); n = np.arange(len(z["x"])); a = [rank(z["x"].astype(float), q, n % 5 == k, W) for k, q in enumerate(z["folds"])]
    def cp(nm): return " ".join("%.0f%%" % (100*rank(c["x"].astype(float), c["pos"], n % 5 == 2, W)[0]) for c in (np.load(f"{S}/out/{s}-{W}-{nm}-{j}.npz") for j in range(1, 6)))
    print("  season %s: %s (%d videos); runs in random order: %s; all in random order: %s" % (s, " ".join("%.0f%%" % (100*v) for v, _ in a), sum(m for _, m in a), cp("pieces"), cp("shuffled")))
