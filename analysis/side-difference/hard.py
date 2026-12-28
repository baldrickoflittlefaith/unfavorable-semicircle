"""Of the events in leads.py, those that are hard to hear in the plain sound (left, right and left + right each rise by under 3 dB).  python -I -B hard.py OUTDIR > hard.txt"""
import sys, pathlib, io, contextlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()): import leads as l
print("name | events | hard to hear | seconds of those | median X | remainder against the louder side there, dB | loudest places (s, band, X, rise in S / L / R / L+R)")
for k, d in sorted(l.Z.items(), key=lambda z: l.name(z[1])):
    if not len(d["t"]): continue
    ev = l.events(d, l.D); h = [e for e in ev if max(e[6:9]) < 3]
    if not h: continue
    u = np.concatenate([np.arange(round(e[2]*10), round(e[3]*10)) for e in h]); st = 5*1024/44100; ar = l.around(d["env"]); lv = []
    off = np.concatenate([[0], np.cumsum(d["envn"])])
    for e in h: a = off[e[0]] + int(round((e[2]-d["t"][e[0]])/st)); b = a + int(round((e[3]-e[2])/st)); lv.append((d["env"][0, e[1], a:b].astype(float) - ar[e[1], a:b]).mean())
    print(f"{l.name(d)[:40]:40} | {len(ev)} | {len(h)} | {len(np.unique(u))/10:.1f} | {np.median([e[4] for e in h]):.0f} | {np.median(lv):.0f} | " + "; ".join(f"{e[2]:.1f} {l.BN[e[1]]}Hz X{e[4]:.0f} {e[5]:.0f}/{e[6]:.0f}/{e[7]:.0f}/{e[8]:.0f}" for e in sorted(h, key=lambda e: -e[4])[:5]))
