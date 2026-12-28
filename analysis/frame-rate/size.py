"""size.py DIR: part 4 of CHECKS.txt. Row length and count of the pictures, with the repeated frames and without them -> results/size.txt
The score of a length is the correlation of the colours that far apart, less the mean at 2 and 3 more and fewer. All lengths from 12 to 2,000 (or a third of the list) are tried.
Run: nice python -B analysis/frame-rate/size.py DIR"""
import csv, os, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from rules import *
D = sys.argv[1] + "/"; out = open("analysis/frame-rate/results/size.txt", "w")
def best(lists):
    top = min(2000, min(map(len, lists)) // 3); a = np.zeros(top + 4); n = np.zeros(top + 4); mu = np.concatenate(lists).mean(0); var = np.concatenate(lists).var(0).sum()
    for x in lists:
        y = x - mu; M = 1 << (2 * len(y)).bit_length(); a += sum(np.fft.irfft(np.abs(np.fft.rfft(y[:, c], M)) ** 2, M)[:top + 4] for c in range(3)); n += len(y) - np.arange(top + 4)
    a = a / n / var; L = np.arange(12, top); s = a[L] - (a[L - 3] + a[L - 2] + a[L + 2] + a[L + 3]) / 4; o = np.argsort(-s)
    return int(L[o[0]]), float(s[o[0]]), float(a[L[o[0]]]), int(L[o[1]]), float(s[o[1]])
S = {}
for r in csv.DictReader(open("analysis/frame-rate/list.tsv"), delimiter="\t"):
    n = r["name"].replace("one-offs/", "").replace("other/", ""); key = n.split()[0] if n[:3] in ("FMI", "SEC", "STR") else n
    if key in ("port", "run", "node", "coef", "cfo", "gen", "revi", "FMI", "SECOND", "STRAND"): S.setdefault(key, []).append(np.load(f"{D}{r['name'].replace('/', '_').replace(' ', '_')}.{r['codec']}.npy"))
for n, ms in S.items():
    full = [m[:, :3].astype(float) for m in ms]; cut = []
    for m in ms: w, _ = phase(m); p = int(np.bincount(w).argmax()) if len(w) else 4; cut.append(m[np.arange(len(m)) % 6 != p, :3].astype(float))
    for t, x in (("with the repeats", full), ("without", cut)):
        w, s, a, w2, s2 = best(x); N = sum(map(len, x)); l = f"{n:7s} {t:17s} {N:7d} colours | best length {w} (score {s:.3f}, correlation {a:.3f}), next {w2} ({s2:.3f}) | {N} = {N // w} rows of {w} and {N % w} over"; print(l); print(l, file=out)
