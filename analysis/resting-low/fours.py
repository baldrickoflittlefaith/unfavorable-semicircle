"""fours.py OUTDIR : are values alike at distances that divide by 4 (and 2, 3, 5, 6, 7)? Run: PYTHON -B fours.py OUTDIR"""
import sys; from read_hull import *
def like(v):
    w = np.minimum(v, 255)-np.convolve(v, np.ones(65)/65, "same"); f = np.abs(np.fft.rfft(w, 2*len(w)))**2; a = np.fft.irfft(f)[:70]; return a/a[0]
rng = np.random.default_rng(5); L = np.arange(9, 65)
def excess(a, m):
    k = L % m == 0; q = a[L]-np.convolve(np.pad(a[L], 4, "edge"), np.ones(9)/9, "valid"); s = q[k].mean()-q[~k].mean(); r = [q[p][k].mean()-q[p][~k].mean() for p in (rng.permutation(len(L)) for _ in range(1000))]; return s, (np.array(r) < s).sum()
for n, R, places in (("HULL", 1829.764, [(.1, 11.8), (16., 4.)]), ("BROAD", 4419.195, [(95, 12), (697, 12), (1298, 12), (1584, 12), (1782, 12), (1900, 12), (2501, 12), (3103, 12)])):
    for t, d in places:
        x = read(n, t, d+.5)*128+128
        for q in (1, 1.015, .985, 1.03, .97):
            P = np.arange(0, 1, .1); 
            v, e = values(x, .05, int((d-.2)*R*q), R*q, P[np.argmin(np.median([[fit(x, .05+j*180/R/q, R*q, p, 60)[0] for p in P] for j in range(25)], 0))]); a = like(v); print("%-6s %6.0f s rate x %.3f: " % (n, t, q)+"  ".join("by %d: %+.3f (%d of 1000)" % (m, *excess(a, m)) for m in (2, 3, 4, 5, 6, 7, 8)), flush=True)
