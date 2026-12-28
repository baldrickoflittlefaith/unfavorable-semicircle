"""cortana.py OUT : second control for the one name of the Windows-10 list. Scores only."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; OUT = sys.argv[1]; F = sorted(glob.glob(OUT+"/fit_*.npz")); rng = np.random.default_rng(5); u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8"); pre = u("Microsoft-Windows-")
W = []; T = []
for f in F:
    v = np.nan_to_num(np.load(f)["v"], nan=300.); L = np.lib.stride_tricks.sliding_window_view(v, 36+14); d = np.sqrt(((L[:, :36]-pre)**2).mean(1))
    for k in np.flatnonzero(d < 4):
        if d[k] <= d[max(0, k-3):k+4].min(): W.append(L[k]); T.append(int(f[-9:-4]))
W = np.array(W); T = np.array(T); t = u("Cortana"); e = np.sqrt(((W[:, 36:]-t)**2).mean(1)); hit = e < 2; print("places %d; Cortana under 2 at %d, in %d runs; under 3 at %d; best %.2f" % (len(W), hit.sum(), len(set(T[hit])), (e < 3).sum(), e.min()))
o = []; n = 0
while len(o) < 300:
    p = u("".join(rng.permutation(list("Cortana"))))
    if np.sqrt(((p-t)**2).mean()) > 8: q = np.sqrt(((W[:, 36:]-p)**2).mean(1)); o.append((q.min(), (q < 3).sum()))
o = np.array(o); print("300 orders over 8 away: best %.2f, most places under 3: %d" % (o[:, 0].min(), o[:, 1].max()))
o = []
for _ in range(300): p = u(chr(rng.integers(65, 91))+"".join(chr(a) for a in rng.integers(97, 123, 6))); q = np.sqrt(((W[:, 36:]-p)**2).mean(1)); o.append((q.min(), (q < 3).sum()))
o = np.array(o); print("300 made-up words: best %.2f, most places under 3: %d" % (o[:, 0].min(), o[:, 1].max()))
a = np.sqrt(((W[:, 36:]-u("AppRead"))**2).mean(1)) < 2; s = np.sqrt(((W[:, 36:]-u("Setting"))**2).mean(1)) < 2; print("sign after 'Microsoft' and after 'Windows' (hyphen 45, dot 46):")
for nm, h in (("AppReadiness", a), ("SettingSync", s), ("Cortana", hit)): print("   %-13s %4d places: %.2f +- %.2f, %.2f +- %.2f; letters around them, read less true, mean %.2f" % (nm, h.sum(), np.median(W[h, 18]), W[h, 18].std()/h.sum()**.5, np.median(W[h, 34]), W[h, 34].std()/h.sum()**.5, np.median(W[h][:, [16, 20, 32]]-pre[[16, 20, 32]])))
def exact(p, h): return W[h][:, 36:].mean(0)[::2]-p[::2]+1.
r = exact(t, hit); print("letters averaged over the places, less the letter, plus 1.0:", r.round(2), "| spreads:", (W[hit][:, 36::2].std(0)/hit.sum()**.5).round(2), "| all within 1.0:", bool((abs(r) < 1).all()))
m = 0; k = 0
for _ in range(1000):
    p = u(chr(rng.integers(65, 91))+"".join(chr(a) for a in rng.integers(97, 123, 6))); h = np.sqrt(((W[:, 36:]-p)**2).mean(1)) < 2
    if h.sum() >= 3: m += 1; k += (abs(exact(p, h)) < 1).all()
print("1,000 made-up words: with three places or more under 2: %d; of these all seven letters within 1.0: %d" % (m, k))
