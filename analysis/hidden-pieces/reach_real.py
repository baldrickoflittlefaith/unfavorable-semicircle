"""reach_real.py OUT.tsv : the reach for every sound by itself. OUR OWN changed copies, for measuring only, never kept: up to 90 s of each soundtrack (louder side, the middle of what sounds) is (a) slowed 1.5 times (repeats, 4,807 samples), (b) lowered to half its pitch (omissions, 1,853), saved in the same coder, and scanned with the same marks: M at the true rate (z 8), R or B (z 8), fold at the true length (z 5.5 and first)."""
import sys, pathlib, tempfile, numpy as np; from sounds import *; import scan, own; from comb import rates; from judge import fams; from constants import side, zed, PS
from own_show import truth
done = {l.split("\t")[0] for l in open(sys.argv[1])} if pathlib.Path(sys.argv[1]).exists() else set(); o = open(sys.argv[1], "a"); W = pathlib.Path(tempfile.mkdtemp(dir="SCRATCH/hidden-pieces")); fold = lambda A: zed(np.sort(np.array([zed(q) for q in A]), 0)[-3:].mean(0))
for n, c, sr, ch, d, f in table():
    if n in done: continue
    Z = sorted((pathlib.Path("SCRATCH/hidden-pieces/scan")).glob("%s_[01].npz" % n.replace("/", "~")))
    if not Z: continue
    at = [np.load(p)["at"] for p in Z]; s = int(Z[int(np.argmax([len(a) for a in at]))].stem[-1]); a = max(at, key=len); a0 = float(a[len(a)//2]) if len(a) > 3 else 0.; x = read(P/f, a0, 100, min(2, int(ch)), 44100)[s if int(ch) > 1 else 0]
    if len(x) < 44100*60 and len(a) > 3: x = read(P/f, float(a[max(0, len(a)//2-3)]), 100, min(2, int(ch)), 44100)[s if int(ch) > 1 else 0]
    x = x/np.abs(x).max()*.7; r = []; cc = {"vorbis": "vorbis", "opus": "opus"}.get(c, "aac")
    for t, y in (("slowed 1.50", own.st(x[:44100*64], 1.5)), ("pitch down 0.50", own.st(own.rs(x[:44100*98], .5), .5))):
        y = y[:44100*90]; g = own.code(y, cc, str(W/"y")); q = 48000 if cc == "opus" else 44100; F = 44100/(4807 if t[0] == "s" else 1853); scan.run("reach~"+t[0], pathlib.Path(g), 1, q, len(y)/44100, W); p = W/("reach~%s_0.npz" % t[0])
        if not p.exists(): r += ["-"]*4; continue
        z = np.load(p); v = [rates(z, k, fams(cc, q), near=F)[1] for k in "MRB"]; w, _ = side(read(pathlib.Path(g), 0, 200, 1, q)[0].astype(float), q); k = fold(w); i = int(np.argmin(np.abs(PS-44100/F))); r += ["%.1f" % a for a in v]+["%.1f%s" % (k[i], "*" if k[:len(PS)].argmax() == i and k[i] > 5.5 else "")]; p.unlink()
    print(n, "%.0f" % (len(x)/44100), *r, sep="\t", file=o, flush=True)
