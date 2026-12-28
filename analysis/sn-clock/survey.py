"""survey.py BE|BR|RATE : detect.py over every single sound of 0.05 s or more (cut by analysis/sn-samples/sounds.py; RATE: windows of 0.25 s). At most two of each group of repeats; ⊕BELT 6 left out (= 18). Writes survey-XX.tsv."""
import sys
from detect import *
s = sys.argv[1]; seen = {}; job = []
if s == "RATE":
    n = len(load("RATE"))/SR; job = [("RATE", c, a, .25, "window") for c in "LR" for a in np.arange(0, n-.3, .5)]
else:
    for l in open(f"{P}/analysis/sn-samples/sounds-{s}.tsv"):
        k, c, a, d, g, _ = l.rstrip("\n").split("\t"); a, d = float(a), float(d); q = g if g != "short" else (k, c, a)
        if k == "BE6" or d < .05: continue
        seen[q] = seen.get(q, 0)+1
        if seen[q] <= 2: job.append((k, c, a, min(d, .6), g))
print(len(job), "sounds", flush=True); o = open(f"{H}/survey-{s}.tsv", "w"); o.write("track\tside\tstart\tlength\tgroup\trate\tsemitones\tswing\tratio\trest_swing\trest_ratio\tclock\n")
for i, (k, c, a, d, g) in enumerate(job):
    x = np.array(load(k)[int((a+.004)*SR):int((a+d-.004)*SR), "LR".index(c)], float)
    if len(x) < 1500 or x.std() < .003: continue
    r, sw, q, u, v, ok = judge2(x)
    o.write(f"{k}\t{c}\t{a:.3f}\t{d:.3f}\t{g}\t{r:.2f}\t{12*np.log2(SR/r) if r else 0:.3f}\t{sw:.4f}\t{q:.2f}\t{u:.4f}\t{v:.2f}\t{int(ok)}\n")
    if i % 2000 == 0: print(i, flush=True); o.flush()
