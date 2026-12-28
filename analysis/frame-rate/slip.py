"""slip.py DIR: for every video with a repeat every six frames: is the repeat held at its place throughout, and where does the place move? -> results/slip.txt
A group fails if the frame at the place is not held (step of 0.25 or more). "Moved" = 5 or more groups in a row that fail while another single place is held in all of them.
Run: nice python -B analysis/frame-rate/slip.py DIR"""
import csv, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from rules import *
D = sys.argv[1] + "/"; out = open("analysis/frame-rate/results/slip.txt", "w")
for r in csv.DictReader(open("analysis/frame-rate/list.tsv"), delimiter="\t"):
    n = r["name"].split("/")[1].split()[0]
    if n not in ("port", "run", "node", "coef", "cfo", "gen", "diff", "revi", "FMI", "SECOND", "STRAND", "cullet", "stem") and not n.startswith(("azo", "♐AZO")): continue
    m = np.load(f"{D}{r['name'].replace('/', '_').replace(' ', '_')}.{r['codec']}.npy"); s = np.r_[9, steps(m)]; w, _ = phase(m); p = int(np.bincount(w).argmax()); g = s[:len(s) // 6 * 6].reshape(-1, 6); h = g < .25; bad = ~h[:, p]
    share = h.mean(0); moved = []; i = 0
    while i < len(bad):
        j = i
        while j < len(bad) and bad[j]: j += 1
        if j - i >= 5:
            o = [q for q in range(6) if q != p and h[i:j, q].all()]
            if len(o) == 1: moved.append((i * 6, j * 6, o[0]))
        i = max(j, i + 1)
    big = np.median(g[bad, p]) if bad.any() else 0
    t = f"{r['name'].split('/')[1]:24s} place {p}: held in {share[p]:.4f} of {len(g)} groups, other places {np.delete(share, p).mean():.3f} | {bad.sum()} groups fail, their median step {big:.2f} (median step of all other places {np.median(np.delete(g, p, 1)):.2f}), over 3 levels: {(g[:, p] > 3).sum()} | moved: {moved or 'nowhere'}"; print(t); print(t, file=out)
