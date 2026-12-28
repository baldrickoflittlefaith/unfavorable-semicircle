"""The edges that stood above their limit, read as in candidates.py.   PY -B analysis/verdana-search/edges_read.py > analysis/verdana-search/edges_read.txt"""
import sys; sys.path.insert(0, "analysis/verdana-search")
from candidates import *
for l in open(HERE + "edges.txt"):
    if "\tCANDIDATE\t" not in l: continue
    n = l.split("\t")[0]; a = np.load(f"{WORK}/pics/{n}.npy"); e = np.concatenate([a[:16], np.full((6, a.shape[1], 3), np.nan, np.float32), a[-16:]]); w = l.split("position ")[1].split(", "); r, s, st = int(w[0]), int(w[1].split()[0]), w[1].split()[1]
    q = search(e, turns=(r,), sizes=(s,), styles=(st,), top=30)[0]; o, B, sh, tx, lk = test(e, q); num = letters(o["text"]); nu = [letters(t) for t in tx]; print(f"{n}: {o['text']!r}\n    sum {o['S']:.0f}, shuffled at most {B.max():.0f} | letters in words {num}, shuffled at most {max(nu)} | likeness {o['like']:.2f}, shuffled at most {max(lk):.2f} | {'PASSES a and b2' if o['S'] > B.max() and num > max(nu) else 'not read'}", flush=True)
