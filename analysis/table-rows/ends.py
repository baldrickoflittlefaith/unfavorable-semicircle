"""ends.py OUT.jsonl LIST.tsv: the ends that the first run missed (see CHECKS.txt): in the last block of each soundtrack, everything from 6 s before 142.7 s to the end, windows of up to 6 s."""
import sys, json, torch
from lib import *
torch.cuda.set_per_process_memory_fraction(.08); torch.backends.cuda.cufft_plan_cache.max_size = 40
N, STEP = 1 << 23, (1 << 23)-(1 << 21); short = {k: v for k, v in LEVEL.items() if v[0]*v[1] <= 1 << 18}; o = open(sys.argv[1], "a"); tot = 0; k = 0
for l in sorted(open(sys.argv[2]), key=lambda l: float(l.split("\t")[1])):
    f = l.rstrip("\n").split("\t")[4]; sec = float(l.split("\t")[1]); n = int(sec*SR); s = 0
    while n-s >= N: s += STEP                       # start of the last block
    if s and n-s <= N-STEP: s -= STEP               # it was not opened: the one before was the last
    if n-s <= STEP: continue
    a = (s+STEP)/SR-6; x = decode(f, a, None)
    if x.shape[1] < 4000: print("empty", f.split("/")[-1][:30]); continue
    R, w = search(x, 0, short, last=True)
    for r in R: r["t"] = round(r["t"]+a, 3)
    o.write(json.dumps(dict(f=f, sec=sec, windows=w, back=False, start=a, stage1=len(R), R=R))+"\n"); o.flush(); tot += x.shape[1]/SR-6; k += 1
print(k, "soundtracks, new sound searched: %.0f s" % tot)
