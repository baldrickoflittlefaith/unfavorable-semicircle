"""own_show.py OUTDIR : are our own changed sounds found at their true rate? z at the true rate, in M, R, B, and whether a line is there"""
import sys, pathlib, numpy as np; from comb import rates; from judge import fams
O = pathlib.Path(sys.argv[1])
def truth(t):
    q = t.split(); s = float(q[-1]) if len(q) > 1 else 1
    if t == "none": return None, None
    T = {"slowed": 1/s, "faster": s, "pitch up": 1/s, "pitch down": 1/s}[" ".join(q[:-1])]; W = 44100*int(np.clip(125-50*(T-.5), 50, 125)+.5)//1000; P = W-352; return 44100/P*(s if q[0] == "pitch" and s > 1 else 1), T
last = ""; C = {}
if __name__ == "__main__":
    for l in open(pathlib.Path(__file__).resolve().parent/"own.tsv"):
        n, c, sr, _, d, t = l.rstrip("\n").split("\t"); z = np.load(O/"own"/(n+"_0.npz")); r, T = truth(t); fam = fams(c, int(sr)); o = []
        if t != last: print("== %s: rate %s, reader's way %s of a piece" % (t, "%.3f" % r if r else "-", "%.2f" % T if T else "-")); last = t
        for k in "MRB":
            if r: q = rates(z, k, fam, near=r); o.append("%s z %5.0f, %2.0f, %3.0f%%" % (k, q[1], q[2], 100*q[3])); C.setdefault((t, k), []).append(q[1] >= 8)
            else: o.append(k+" "+" ".join("%.2f(%.0f)" % (a[0], a[1]) for a in rates(z, k, fam)[:3]))
        print("   %-14s %-7s" % (n.split("~")[2], c)+" | ".join(o))
    for t in dict.fromkeys(a for a, _ in C): print("%-16s found of 6:" % t, *["%s %d" % (k, sum(C[t, k])) for k in "MRB"])
