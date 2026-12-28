"""judge.py DIR: the rules of CHECKS.txt on every output of run_frames.sh -> results/all.tsv (rhythm of every video) and results/six.tsv (all with a repeat every six frames).
Run: nice python -B analysis/frame-rate/judge.py DIR"""
import csv, os, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from rules import *
D = sys.argv[1] + "/"; H = "analysis/frame-rate/results/"
al = open(H + "all.tsv", "w"); six = open(H + "six.tsv", "w")
print("video\tcodec\tsaved a second\tframes\theld\trhythm: repeats or changes a frame\tpower\tequal frames\tframes with strong dots\tdots: overlap where the frame is held\tpairs\toverlap elsewhere", file=al)
print("video\tcodec\tframes\tplace of the repeat\tblocks at that place\tblocks\tmeasured by\tother places, blocks\tQ\tQ at the other five starts\tequal frames at the place\tequal elsewhere\thighest elsewhere\tdots overlap at the place\tpairs\toverlap elsewhere\tnew dots at the place", file=six)
for r in csv.DictReader(open("analysis/frame-rate/list.tsv"), delimiter="\t"):
    p = f"{D}{r['name'].replace('/', '_').replace(' ', '_')}.{r['codec']}.npy"
    if not os.path.exists(p): print("missing", r["name"]); continue
    m = np.load(p); s = steps(m); fr, pw, held = rhythm(m); h = s < .25; a, b = dots(m, h), dots(m, ~h)
    print(r["name"], r["codec"], r["fps"], len(m), f"{held:.3f}", f"{fr:.5f}", f"{pw:.0f}", f"{m[1:, 3].mean():.4f}", f"{(m[:, 4] > 0).mean():.3f}", f"{a[1]:.2f}", a[0], f"{b[1]:.2f}", sep="\t", file=al, flush=True)
    win, how = phase(m)
    if len(win) < 3: continue
    c = np.bincount(win, minlength=6); q = int(c.argmax())
    if c[q] / len(win) < .6: continue
    k = np.arange(1, len(m)) % 6; e = [m[1:, 3][k == i].mean() for i in range(6)]; x, y = dots(m, k == q), dots(m, k != q)
    new = m[1:][k == q]; new = np.mean(new[:, 4] - new[:, 5])
    print(r["name"], r["codec"], len(m), q, c[q], len(win), how, " ".join(f"{i}:{c[i]}" for i in range(6) if i != q and c[i]) or "none", f"{back_to_first(m, q):.3f}", " ".join(f"{back_to_first(m, (q + i) % 6):.2f}" for i in range(1, 6)), f"{e[q]:.4f}", f"{np.mean([v for i, v in enumerate(e) if i != q]):.4f}", f"{max(v for i, v in enumerate(e) if i != q):.4f}", f"{x[1]:.2f}", x[0], f"{y[1]:.2f}", f"{new:.2f}", sep="\t", file=six, flush=True)
