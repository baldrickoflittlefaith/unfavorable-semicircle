"""brill_gaps.py: pixels and sounds of BRILL that were never on the first channel, but are in NIL and N* BRILL. Run from the project folder. See CHECKS.txt, test C2."""
import csv, numpy as np
from PIL import Image
V = {int(r["number"]): int(r["time_utc_epoch"]) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill"}
miss = [n for n in range(1, 29274) if n not in V]; rec = [int(r["number"]) for r in csv.DictReader(open("transcripts/brill-recovered.csv")) if r["source"].startswith("N_")]
gap = lambda n: V[n+1]-V[n-1] if n+1 in V and n-1 in V else None
one = np.array([V[n+1]-V[n] for n in range(1, 5000) if n in V and n+1 in V]); two = np.array([V[n+2]-V[n] for n in range(1, 5000) if n in V and n+1 in V and n+2 in V]); g = [gap(n) for n in rec if gap(n) is not None]
print("BRILL numbers missing up to 29273: %d ; under 5,000: %d ; with sound in N* BRILL: %d" % (len(miss), sum(n < 5000 for n in miss), len(rec)))
print("   seconds from the video before to the video after a missing one:", sorted(g), "middle", np.median(g), "| one ordinary step", np.median(one), "| two ordinary steps", np.median(two))
nil = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145521_nil_composite.png").convert("RGBA")).astype(int); print("NIL picture", nil.shape); N = nil[..., :3].reshape(-1, 3); ok = nil[..., 3].reshape(-1) > 0
b = np.fromfile("viewer/composites/one-offs/brill-49999-long.rgb", np.uint8).reshape(-1, 3).astype(int); best = []
for rate in np.arange(37.9, 38.1, .005):
    for ph in np.arange(-1.5, 1.5, .1):
        k = np.floor(np.arange(len(b))*rate/30+ph).astype(int); u = (k >= 0) & (k < 29000); m = ok[k[u]]; best.append((np.corrcoef(b[u][m].sum(1), N[k[u]][m].sum(1))[0, 1], rate, ph))
c, rate, ph = max(best); k = np.floor(np.arange(len(b))*rate/30+ph).astype(int); kept = np.zeros(60000, bool); kept[k[(k >= 0) & (k < 60000)]] = True
print("BRILL 49999: %d frames, pixels a second %.3f, start %.1f, likeness to NIL %.4f, keeps %.1f%% of the pixels" % (len(b), rate, ph, c, 100*kept[:29000].mean()))
end = min(len(N), 29273); P = [n for n in miss if 5000 < n < end and not kept[n] and ok[n]]; print("places over 5,000 missing from BRILL and dropped by BRILL 49999: %d" % len(P))
def err(S): return np.array([abs(np.median([N[n+d] for d in (-1, 1, -1000, 1000) if 0 <= n+d < len(N) and ok[n+d]], 0)-N[n]).max() for n in S])
rng = np.random.default_rng(1); Q = np.array([n for n in range(5001, end) if n in V and ok[n]]); e = err(P); C = np.array([np.r_[np.median(x), x.mean()] for x in (err(rng.choice(Q, len(P), replace=False)) for _ in range(1000))])
print("   error of the neighbours' middle value, levels of 255: median %.1f, mean %.1f | other places, 1,000 draws: median %.1f (%.1f to %.1f), mean %.1f (%.1f to %.1f)" % (np.median(e), e.mean(), np.median(C[:, 0]), *np.percentile(C[:, 0], [2.5, 97.5]), np.median(C[:, 1]), *np.percentile(C[:, 1], [2.5, 97.5])))
