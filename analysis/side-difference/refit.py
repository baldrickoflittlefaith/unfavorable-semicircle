"""Fit again around every event, in three windows, and keep what holds (CHECKS.txt, third change).  python -I -B refit.py OUTDIR > refit.txt ; also writes refit.tsv, one row per event"""
import sys, pathlib, io, contextlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()): import leads as l
from picture import load
from scan import spec, mixes, bands, R
def X(x, a, b, u, v, j):
    """x from file second a; fit on a..b; event u..v in band j -> X, rises, above dust"""
    q = x[:, int(a*R):int(b*R)]
    if q.shape[1] < 3*R: return None
    F = spec(q); S = mixes(F)[0]; p = [bands(np.abs(y)**2) for y in (S, F[0], F[1], (F[0]+F[1])/2**.5)]; n = p[0].shape[1]//5*5
    e = 10*np.log10(np.stack([np.add.reduceat(y[:, :n], np.arange(0, n, 5), axis=1)/5 for y in p]) + 1e-16); fl = l.around(e) + l.D[:, None]; s = np.maximum(e[0], np.maximum(fl, -100))[j]; w = np.maximum(e, -120)[:, j]
    i = np.arange(e.shape[2])*5*1024/R + a; m = (i >= u-.03) & (i < v-.03)
    if not m.any(): return None
    r = [w[c][m].mean() - np.median(w[c]) for c in (1, 2, 3)]; return s[m].mean() - np.median(s) - max(0, *r), *r, (e[0, j][m] > np.maximum(fl[j][m], -100)).mean() > .5
if __name__ == "__main__":
    tab = open(pathlib.Path(__file__).parent/"refit.tsv", "w"); tab.write("name\tstart, s\tend, s\tfrom Hz\tX\tX refitted, 3 windows\trise in L, R, L+R\tholds\thard to hear\n"); print("name | events tried of all | hold | of those hard to hear | seconds | median X | places that hold, strongest first (start-end band X, h = hard to hear)")
    for k, d in sorted(l.Z.items(), key=lambda z: l.name(z[1])):
        if not len(d["t"]): continue
        al = l.events(d, l.D); ev = sorted(al, key=lambda e: -e[4])[:60]; ok = []
        for e in ev:
            u, v = e[2], e[3]; t0 = max(0, u-4.2); x = load(str(d["path"]), t0, v-u+8.6); end = t0 + x.shape[1]/R; rs = []
            for A, B in ((2.5, 2.5), (4, 1), (1, 4)):
                a, b = max(t0, u-A), min(end, v+B); r = X(x, a-t0, b-t0, u-t0, v-t0, e[1]); rs.append(r)
            g = [r for r in rs if r]; h = sum(r[0] >= 6 and bool(r[4]) for r in g) >= 2; rr = np.median([r[1:4] for r in g], 0) if g else [0]*3; hd = max(rr) < 3
            tab.write("\t".join([l.name(d), f"{u:.2f}", f"{v:.2f}", l.BN[e[1]], f"{e[4]:.0f}", " ".join(f"{r[0]:.0f}" if r else "-" for r in rs), " ".join(f"{q:.0f}" for q in rr), str(int(h)), str(int(hd))]) + "\n")
            if h: ok.append((e, hd, np.median([r[0] for r in g])))
        if ev: ok.sort(key=lambda o: -o[2]); sec = {i for e, *_ in ok for i in range(round(e[2]*10), round(e[3]*10))}; print(f"{l.name(d)[:42]} | {len(ev)} of {len(al)} | {len(ok)} | {sum(o[1] for o in ok)} | {len(sec)/10:.1f} | {np.median([o[2] for o in ok]) if ok else 0:.0f} | " + ", ".join(f"{e[2]:.1f}-{e[3]:.1f} {l.BN[e[1]]}Hz {x:.0f}{'h' if h else ''}" for e, h, x in ok[:6]), flush=True)
