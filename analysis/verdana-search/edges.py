"""The first and last 16 rows of every picture by themselves, against copies of these rows.   PY -B analysis/verdana-search/edges.py > analysis/verdana-search/edges.txt"""
import sys; sys.path.insert(0, "analysis/verdana-search")
from scan import *
L = [l.split("\t") for l in open(HERE + "pictures.tsv").read().split("\n")[1:] if l]; TU = (0, 2, 4, 6); g = torch.Generator(dev); g.manual_seed(31); tot = c = 0
def find(e): return search(e, turns=TU, sizes=range(3, 10), top=30)
for n, grp, w, h, _ in L:
    n = n.replace("/", "-"); a = np.load(f"{WORK}/pics/{n}.npy")
    if a.shape[0] < 40: continue
    gap = np.full((6, a.shape[1], 3), np.nan, np.float32); top, bot = a[:16], a[-16:]; R = find(np.concatenate([top, gap, bot])); v = []
    for k in range(5):
        f = lambda e: (tiles if k % 2 == 0 else scramble)(torch.as_tensor(e.copy(), device=dev), g).cpu().numpy(); Q = find(np.concatenate([f(top), gap, f(bot)])); v += [max([q["S"] for q in Q if q["turn"] == r] or [0]) for r in TU]
    lim = max(max(v), gumbel(v, 4)); q = R[0]; tot += 1; c += q["S"] > lim; print(f"{n}\t{q['S']:.1f}\t{lim:.1f}\t{'CANDIDATE' if q['S'] > lim else '-'}\t{'first' if q['box'][0] < 18 else 'last'} rows, position {q['turn']}, {q['size']} {q['style']}, {q['view']}, {'dark' if q['dark'] else 'light'}, row {q['box'][0] if q['box'][0] < 18 else q['box'][0] - 22 - 16 + a.shape[0]}, columns {q['box'][1]}-{q['box'][3]}", flush=True)
print(tot, "pictures,", c, "above their limit; by chance about", round(tot / 20, 1))
