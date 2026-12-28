"""For the events that hold (refit.tsv): how much of the remainder is just the plain sound at another balance (CHECKS.txt, last addition).  python -I -B moved.py > moved.txt"""
import sys, csv, pathlib, collections, numpy as np; H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from picture import load
from scan import spec, mixes, B, R, HOP
BN = ["60", "150", "300", "600", "1200", "2400", "4800", "9600"]; path = {}
for l in open(H/"list.tsv"): c = l.rstrip("\n").split("\t"); path.setdefault(c[4].split("/")[-1], c[4])
G = collections.OrderedDict()
for r in csv.DictReader(open(H/"refit.tsv"), delimiter="\t"):
    if r["holds"] == "1": G.setdefault(r["name"], []).append(r)
print("name | events that hold | hard to hear | median share that is the plain sound, moved | the same for the hard ones | hard ones under half (start s, from Hz, share)")
for n, ev in G.items():
    sh = []
    for r in ev:
        u, v = float(r["start, s"]), float(r["end, s"]); a = max(0, u-2.5); x = load(path[n], a, v-u+5); X = spec(x); s = mixes(X)[0]; i = slice(int((u-a)*R/HOP), int((v-a)*R/HOP)); b = B[BN.index(r["from Hz"])]
        p = X[int((np.abs(X[1][i][:, b])**2).sum() > (np.abs(X[0][i][:, b])**2).sum())][i][:, b]; q = s[i][:, b]; res = tot = 0
        for g in np.array_split(np.arange(len(b)), max(1, len(b)//5)):
            c = np.abs((q[:, g]*p[:, g].conj()).sum())**2/((np.abs(p[:, g])**2).sum() + 1e-20); t = (np.abs(q[:, g])**2).sum(); k = max(2, q.shape[0]/3.5*len(g)/1.5); tot += t; res += min(t, (t-c)*k/(k-1))
        sh.append(1 - res/max(tot, 1e-20))
    h = [s for s, r in zip(sh, ev) if r["hard to hear"] == "1"]; lo = [f"{float(r['start, s']):.1f} {r['from Hz']} {s:.2f}" for s, r in zip(sh, ev) if r["hard to hear"] == "1" and s < .5]
    print(f"{n[:42]} | {len(ev)} | {len(h)} | {np.median(sh):.2f} | {np.median(h) if h else float('nan'):.2f} | {len(lo)}: " + ", ".join(lo[:12]), flush=True)
