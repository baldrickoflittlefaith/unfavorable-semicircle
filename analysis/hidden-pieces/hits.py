"""hits.py OUTDIR [part ...] : the rates of every scanned side. OUTDIR/own with OWN."""
import sys, pathlib, numpy as np; from comb import rates; from judge import fams
H = pathlib.Path(__file__).resolve().parent; O = pathlib.Path(sys.argv[1]); own = sys.argv[2:3] == ["OWN"]; want = sys.argv[3 if own else 2:]
for l in open(H/("own.tsv" if own else "sounds.tsv")):
    n, c, sr = l.split("\t")[:3]
    if want and not any(w in n for w in want): continue
    for p in sorted((O/("own" if own else "scan")).glob("%s_[01].npz" % n.replace("/", "~"))):
        z = np.load(p); q = np.median(z["q"], 0); print("%-26s %s %-6s %3d  M %.2f %.2f %.2f" % (n[:44], p.stem[-1], c, z["n"], *q))
        for k in "MRB":
            r = rates(z, k, fams(c, int(sr)))
            if r: print("      %s  " % k+"  ".join("%.3f (z %.0f, %.0f, %d%%, %d)" % (a, b, d, 100*e, g) for a, b, d, e, g in r))
