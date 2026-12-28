"""values.py PIECES SURVEY.tsv OUT.tsv [ID ...]: C, HEIGHTS for every side with an edge of 20 dB or more, at rates 0.93 to 1.08 of twice the edge over 0.95. Three stretches of 620 steps (or what there is), against three shuffled-phase copies each."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from measure import *; from heights import *
D = pathlib.Path(sys.argv[1]); g = np.random.default_rng(3); o = open(sys.argv[3], "a"); done = {tuple(l.split("\t")[:2]) for l in open(sys.argv[3])}
def shuf(x): F = sf.rfft(x-x.mean()); return sf.irfft(np.abs(F)*np.exp(2j*np.pi*g.random(len(F))), len(x))
for l in open(sys.argv[2]):
    c = l.rstrip("\n").split("\t")
    if c[3] != "edge" or float(c[5]) < 20 or tuple(c[:2]) in done or (sys.argv[4:] and c[0] not in sys.argv[4:]): continue
    i, s, codec, at = c[0], c[1], c[2], float(c[4]); X = dict(sides(np.load(D/(i+".npy"))))[s].astype("f8"); r = 2*at/.95; n = len(X); res = []
    for w in range(3):
        if n > 1: x = X[int((w+.5)*n/3)]; e = np.flatnonzero(np.abs(x) > 1e-3); L = int(FS*640/r)+FS//4
        else: x = X[0]; e = np.flatnonzero(np.abs(x) > 1e-3); x = x[:e[-1]+1]; L = max(int(FS*640/r), FS//2)
        if not len(e): continue
        full = undo_opus(x) if codec == "opus" else None                    # undone from the start of the piece, before cutting
        a = min(max(e[0], int((e[0]+e[-1])*(.5 if n > 1 else (w+.5)/3)-L/2)), max(len(x)-L, 0)); y = x[a:a+L]
        for op in ((0, 1) if codec == "opus" else (0,)):
            z = hold_tops(full[a:a+L]) if op else y; b = scan(z, r*.93, r*1.08); k = max(scan(shuf(z), r*.93, r*1.08)[0] for _ in range(3)); res.append((b[0], k, b[1], b[3], "undone" if op else "plain", w))
    good = [q for q in res if q[0] >= .2 and q[0] >= 2*q[1]]; ws = len({q[5] for q in good}); rates = [q[2] for q in good]; rs = sorted((q[2], q[5]) for q in good); same = any(b[0]/a[0] < 1.002 and a[1] != b[1] for a in rs for b in rs if b[0] >= a[0])
    o.write("\t".join([i, s, "%.1f" % float(c[5]), "%.1f" % at, str(ws), "same" if same and ws > 1 else "", " | ".join("%.2f/%.2f at %.2f%s" % (q[0], q[1], q[2], "u" if q[4] == "undone" else "") for q in res), c[-1]])+"\n"); o.flush()
