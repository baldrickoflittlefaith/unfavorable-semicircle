"""Which stretches hold something of their own once the sides are taken from each other. Marks: CHECKS.txt, "CHANGED".
python -I -B leads.py OUTDIR > leads.txt   (OUTDIR from scan.py; also writes leads.tsv, one row per soundtrack)"""
import sys, glob, pathlib, numpy as np
O = sys.argv[1]; BN = ["60", "150", "300", "600", "1200", "2400", "4800", "9600"]; REF = ("HULL", "UPRIGHT", "DELOCK-NtbG", "DUAL 0", "DUAL 5", "DUAL 9")
Z = {}
for f in sorted(glob.glob(O + "/*.npz")): d = np.load(f); Z[pathlib.Path(f).stem] = {k: d[k] for k in d.files}
def name(d): return str(d["path"]).split("/")[-1]
def around(p):
    """loudest side at each step, in the band and its neighbours, over 3 steps"""
    q = np.pad(np.maximum(p[1], p[2]).astype(float), ((1, 1), (1, 1)), mode="edge"); return np.max([q[1+a:q.shape[0]-1+a, 1+b:q.shape[1]-1+b] for a in (-1, 0, 1) for b in (-1, 0, 1)], 0)
over = {}
for k, d in Z.items():
    r = [x for x in REF if x in name(d)]
    if r and len(d["t"]): g = np.where(d["env"][0] > -100, d["env"][0].astype(float) - around(d["env"]), -99); g = np.min([g[:, :-2], g[:, 1:-1], g[:, 2:]], 0); over.setdefault(r[0], []).append(g)
def dust(skip=None): return np.quantile(np.concatenate([q for n, v in over.items() if n != skip for q in v], 1), .999, axis=1)
D = dust()
print("dust level, dB against the louder side, per band from", BN, "Hz:", D.round(1)); print("from each name alone:", {n: np.quantile(np.concatenate(v, 1), .999, axis=1).round(0).tolist() for n, v in over.items()})
def events(d, D):
    """per stretch and band: list of (stretch, band, start, end, X, rise of S, of L, of R, of L+R)"""
    n = d["envn"]; e = np.concatenate([[0], np.cumsum(n)]); out = []
    for i, (a, b) in enumerate(zip(e, e[1:])):
        p = d["env"][:, :, a:b].astype(float); T = b - a; ar = around(p); fl = ar + D[:, None]; s = np.maximum(p[0], np.maximum(fl, -100)); q = np.maximum(p, -120)
        for j in range(8):
            if d["K"][i, 1, j] > -3: continue
            up = np.max([q[c][j] - np.median(q[c][j]) for c in (1, 2, 3)] + [np.zeros(T)], 0); r = s[j] - np.median(s[j]) - up
            on = (r >= 6) & (p[0, j] > np.maximum(fl[j], -100)); c = np.flatnonzero(np.diff(np.concatenate([[0], on, [0]])))
            for u, v in zip(c[::2], c[1::2]):
                if v - u >= 3: out.append((i, j, d["t"][i] + u*5*1024/44100, d["t"][i] + v*5*1024/44100, r[u:v].mean(), *(q[c][j, u:v].mean() - np.median(q[c][j]) for c in range(4)), p[0, j, u:v].mean()))
    return out
def lines(d, D):
    """per stretch: a steady line of S's own, if above dust"""
    o = []
    for i in range(len(d["t"])):
        l = d["line"][i, 1]; j = int(np.clip(np.searchsorted([150, 300, 600, 1200, 2400, 4800, 9600], l[1], "right"), 0, 7))
        if l[0] >= 10 and l[2] > max(l[3] + D[j], -100) and d["K"][i, 1, j] <= -3: o.append((i, j, d["t"][i], *l))
    return o
if __name__ == "__main__":
    Q0 = [l[3] for d in Z.values() for r in REF if r in name(d) and len(d["t"]) for l in lines(d, dust(r))]; q0 = max(Q0 + [10]); print("largest steady line in the same-recording files, dB:", q0, "of", len(Q0))
    tab = open(pathlib.Path(__file__).parent/"leads.tsv", "w"); tab.write("id\tname\tseconds\tstretches\tsilent\tcancelled per band, dB (median)\tevents\tstretches with events\tseconds of events\tuncovered by, dB\tbands\tlines\tfirst places\n")
    for k, d in sorted(Z.items(), key=lambda z: name(z[1])):
        nm = name(d); r = next((x for x in REF if x in nm), None); Dk = dust(r) if r else D
        if not len(d["t"]): tab.write(f"{k}\t{nm}\t{d['secs']:.0f}\t0\t{d['silent']}\tsilent\n"); print(f"{nm[:42]:42} silent"); continue
        ev = events(d, Dk); ln = [l for l in lines(d, Dk) if l[3] > q0 or r]; K = np.median(d["K"][:, 1], 0); st = sorted({e[0] for e in ev})
        un = np.median([e[4] for e in ev]) if ev else np.nan; bd = "/".join(f"{BN[j]}:{sum(e[1] == j for e in ev)}" for j in sorted({e[1] for e in ev})); big = sorted(ev, key=lambda e: -e[4])[:5]
        pl = " ".join(f"{e[2]:.1f}s" for e in big); L = " ".join(sorted({f"{l[4]:.0f}Hz(+{l[3]:.0f})" for l in ln}))[:80]; K = np.maximum(K, -99)
        tab.write("\t".join(map(str, [k, nm, f"{d['secs']:.0f}", len(d["t"]), d["silent"], " ".join(f"{x:.0f}" for x in K), len(ev), len(st), f"{sum(e[3]-e[2] for e in ev):.0f}", f"{un:.0f}", bd, L, pl])) + "\n")
        print(f"{nm[:42]:42} {len(d['t']):4} st, K {' '.join(f'{x:4.0f}' for x in K)} | ev {len(ev):4} in {len(st):4} st, uncov {un:5.1f} | {bd} | {pl} | lines {L}")
