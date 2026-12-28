"""rates.py DIR: which speed explains the repeats of each video, and are the dots on the repeated frames old or new? -> results/rates.tsv
The rule is in CHECKS.txt, under CHANGES. The first 60,000 frames are used. Run: nice python -B analysis/frame-rate/rates.py DIR"""
import csv, os, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from rules import *
D = sys.argv[1] + "/"; out = open("analysis/frame-rate/results/rates.tsv", "w")
SITES = {}
print("video\tcodec\tsaved\tbest speed\tlift\theld among its repeats\theld among the rest\trepeats a second start\tdots overlap at its repeats\tpairs\toverlap elsewhere\tequal frames at its repeats\thas a speed", file=out)
def sites(n, F, f, ph): k = np.arange(n); return np.diff(np.floor(k * F / f + ph + 1e-9).astype(int)) == 0
for r in csv.DictReader(open("analysis/frame-rate/list.tsv"), delimiter="\t"):
    p = f"{D}{r['name'].replace('/', '_').replace(' ', '_')}.{r['codec']}.npy"
    if not os.path.exists(p): continue
    m = np.load(p, mmap_mode="r")[:60000]; h = steps(m) < .25; f = {"14.9998": 15., "18435/614": 30.}.get(r["fps"], float(round(float(r["fps"])))); res = []
    if h.mean() in (0, 1): continue
    key = (len(m), f)
    if key not in SITES:
        SITES.clear(); FS = sorted({*np.arange(1, f, .5), *[x for x in (14.88, 23.976, 24.975) if x < f]}); SITES[key] = (FS, np.array([[sites(len(m), F, f, ph) for ph in np.arange(0, 1, 1 / 60)] for F in FS]))
    FS, S = SITES[key]; hit = np.array([(S[i] & h).sum(1) for i in range(len(FS))]); n = S.sum(2); A = hit / np.maximum(n, 1); B = (h.sum() - hit) / (len(h) - n); L = np.where(B < 1, (A - B) / (1 - B + 1e-12), 0); j = L.argmax(1)
    res = [(F, L[i, j[i]], A[i, j[i]], B[i, j[i]], j[i] / 60) for i, F in enumerate(FS)]
    if h.mean() > .9: continue
    F, l, a, b, ph = next((x for x in res if x[1] >= .85), max(res, key=lambda x: x[1])); s = sites(len(m), F, f, ph); x, y = dots(m, s), dots(m, ~s)
    print(r["name"], r["codec"], f"{f:g}", f"{F:g}", f"{l:.3f}", f"{a:.3f}", f"{b:.3f}", f"{ph:.2f}", f"{x[1]:.2f}", x[0], f"{y[1]:.2f}", f"{x[2]:.3f}", "yes" if l >= .85 else "no", sep="\t", file=out, flush=True)
