"""Steady-line leads (Q in CHECKS.txt) fitted again on each 10 s alone: does the line stay?  python -I -B steady.py OUTDIR > steady.txt
Holds = 10 dB or more out of its surroundings, and 10 dB more than in L and R, above dust, in at least two of the three. Share = how much of the line's power is the louder side's own line (one gain)."""
import sys, pathlib, io, contextlib, collections, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()): import leads as l
from picture import load
from scan import spec, mixes, stands, F, N, R, NORM
print("name | stretches with a line | hold | the ones that hold: from s, Hz, how far out, share that is the plain sound")
for k, d in sorted(l.Z.items(), key=lambda z: l.name(z[1])):
    if not len(d["t"]): continue
    q = l.lines(d, l.D); ok = []
    for i, j, t, out, hz, *_ in q[:60]:
        x = load(str(d["path"]), t, 30); b = int(round(hz*N/R)); n = 0; o = []; sh = []
        for y in np.array_split(x, max(1, min(3, x.shape[1]//(5*R))), 1):
            X = spec(y); s = mixes(X)[0]; pl = [(np.abs(v)**2).mean(0) for v in (s, *X)]; st = [stands(p) for p in pl]; r = slice(max(1, b-2), b+3); c = b-2+int(np.argmax(st[0][r])); g = min(st[0][c], st[0][c] - max(st[1][r].max(), st[2][r].max()))
            near = max(p[max(0, c-15):c+16].sum() for p in pl[1:]); up = 10*np.log10(pl[0][c]*NORM + 1e-16) > max(10*np.log10(near*NORM + 1e-16) + l.D[j], -100); w = X[int(pl[2][c] > pl[1][c])][:, c]; o.append(g); n += g >= 10 and up
            sh.append(np.abs((s[:, c]*w.conj()).sum())**2/((np.abs(s[:, c])**2).sum()*(np.abs(w)**2).sum() + 1e-30))
        if n >= min(2, len(o)): ok.append((t, hz, np.median(o), np.median(sh)))
    if q: print(f"{l.name(d)[:42]} | {len(q)}{' (60 tried)' if len(q) > 60 else ''} | {len(ok)} | " + ", ".join(f"{t:.0f}s {h:.0f}Hz +{g:.0f} {s:.2f}" for t, h, g, s in sorted(ok, key=lambda o: -o[2])[:8]), flush=True)
