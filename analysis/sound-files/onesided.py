"""onesided.py PSD_DIR ITEMS OUT.tsv: is the wave wholly on one side of zero? Plain text (every byte below 128) opened as unsigned 8-bit must be
all negative, as signed 8-bit or 16-bit all positive, at any rate, and lossy compression keeps that.
Pass mark, fixed before the first run: a loud window (sd > 0.005) counts if max < 0.05 or min > -0.05, and |mean| > 0.1; a side passes if
at least half of its loud windows count. Ordinary sound, centred on zero, cannot pass. Uses psd.py's per-window mean, sd, min, max."""
import sys, pathlib, numpy as np
D = pathlib.Path(sys.argv[1]); out = open(sys.argv[3], "w"); n = hit = 0
print("id\tside\tname\tloud_windows\tone_sided\tany_offset_windows\tmedian_mean\tlowest\thighest\tpasses", file=out)
for l in open(sys.argv[2], encoding="utf-8"):
    i, *_, name, path = l.rstrip("\n").split("\t")
    p = D / (i + ".npz")
    if not p.exists(): print(i, "", name, "not measured", sep="\t", file=out); continue
    S = np.load(p)["stat"]
    for c in range(S.shape[1]):
        mu, sd, lo, hi = S[:, c].T; loud = sd > .005; one = loud & ((hi < .05) | (lo > -.05)) & (np.abs(mu) > .1); off = loud & (np.abs(mu) > .1); n += 1
        ok = loud.any() and one.sum() >= .5 * loud.sum(); hit += ok
        print(i, "LR"[c], name, loud.sum(), one.sum(), off.sum(), "%.3f" % np.median(mu[loud]) if loud.any() else "", "%.2f" % lo[loud].min() if loud.any() else "", "%.2f" % hi[loud].max() if loud.any() else "", "yes" if ok else "no", sep="\t", file=out)
print("sides tested", n, "passed", hit)
