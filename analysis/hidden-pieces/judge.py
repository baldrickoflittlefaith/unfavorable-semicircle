"""judge.py OUTDIR [name part ...] : LINES of the averaged spectra (marks in CHECKS.txt). Prints per side: stretches, likeness M (10, 50, 90%), and for M, R, B the strongest lines outside the coder's own family."""
import sys, pathlib, numpy as np
from scipy.special import gammaincc
H = pathlib.Path(__file__).resolve().parent
def fams(c, sr): return [50.] if c == "opus" else [sr/1024] if c in ("vorbis", "aac") else [sr/1152, sr/576]
def lines(S, hit, K, fam, top=40, hi=1e9):
    """[Hz, mean, stretches, -log10 chance, own family?]"""
    o = np.argsort(-S); R = []; need = max(min(3, K), int(np.ceil(.03*K)))
    for i in o[:3000]:
        f = i/60
        if f < 4 or f > hi: continue
        lp = -np.log10(max(gammaincc(K, K*S[i]), 1e-300))
        if lp < 12: break
        if any(abs(f-r[0]) < .08 for r in R): continue
        h = hit[max(0, i-1):i+2].max(0)
        if h < need: continue
        R.append([f, float(S[i]), int(h), lp, any(abs(f-round(f/b)*b) < .07 for b in fam)])
        if len(R) == top: break
    return R
def load(p, c, sr):
    z = np.load(p); K = int(z["n"]); fam = fams(c, sr); o = {k: lines(z[k], z["h"+k], K, fam) for k in ["M", "R"]+["B%d" % i for i in range(1, 9)]}; return z, K, o
if __name__ == "__main__":
    for l in open(H/"sounds.tsv"):
        n, c, sr, ch, d, f = l.rstrip("\n").split("\t")
        if sys.argv[2:] and not any(s in n for s in sys.argv[2:]): continue
        for p in sorted(pathlib.Path(sys.argv[1]).glob("scan/%s_[01].npz" % n.replace("/", "~"))):
            z, K, o = load(p, c, int(sr)); q = np.median(z["q"], 0); print("%s side %s, %s, %d stretches, M %.2f %.2f %.2f" % (n, p.stem[-1], c, K, *q))
            for k, R in o.items():
                r = [x for x in R if not x[4]]
                if r: print("   %-2s %2d lines (+%d coder): " % (k, len(r), len(R)-len(r))+"  ".join("%.3f(%.0f, %d)" % (x[0], x[1], x[2]) for x in r[:7]))
