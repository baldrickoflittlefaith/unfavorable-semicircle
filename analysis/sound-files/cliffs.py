"""cliffs.py PSD_DIR ITEMS OUT.tsv: for every soundtrack and side, the sharpest drop in the spectrum below 15 kHz (from psd.py's band powers).
Sound that was stretched up from a low rate (a file opened as raw audio at that rate) is cut off sharply at about 0.47 of the rate.
Looks at the average over the whole track and at every window of 2^21 samples; a drop counts if it is at least 20 dB."""
import sys, pathlib, numpy as np
D = pathlib.Path(sys.argv[1]); out = open(sys.argv[3], "w")
print("id\tchannel\tname\tdrop_dB\tat_Hz\twindows_with_a_drop\twindows\ttheir_median_Hz", file=out)
def cliff(db, f):
    best = (0, 0)
    for i in range(40, len(f) - 40):
        if f[i] > 15000 or f[i] < 25: continue
        lo = (f > f[i] / 1.12) & (f < f[i] / 1.025); hi = (f > f[i] * 1.025) & (f < f[i] * 1.12); far = (f > f[i] * 1.12) & (f < min(f[i] * 2, 20000))
        d = np.median(db[lo]) - max(np.median(db[hi]), np.median(db[far]) if far.any() else -999)
        if d > best[0]: best = (d, f[i])
    return best
names = {l.split("\t")[0]: l.rstrip("\n").split("\t")[5] for l in open(sys.argv[2], encoding="utf-8")}
for p in sorted(D.glob("*.npz")):
    z = np.load(p); P = z["psd"].astype("f8"); sr = int(z["sr"]); S = z["stat"]
    if not len(P): continue
    f = np.geomspace(5, sr / 2 * .999, 1201); f = np.sqrt(f[1:] * f[:-1])
    for c in range(P.shape[1]):
        loud = S[:, c, 1] > 2e-3
        if not loud.any(): print(p.stem, "LR"[c], names.get(p.stem, "?"), "silent", "", "", len(P), "", sep="\t", file=out); continue
        avg = 10 * np.log10((10 ** (P[loud, c] / 10)).mean(0) + 1e-30); d, at = cliff(avg, f)
        w = [cliff(P[k, c], f) for k in np.nonzero(loud)[0][::max(1, loud.sum() // 40)]]; hit = [a for x, a in w if x >= 20]
        print(p.stem, "LR"[c], names.get(p.stem, "?"), "%.1f" % d, "%.0f" % at, len(hit), len(w), "%.0f" % np.median(hit) if hit else "", sep="\t", file=out)
