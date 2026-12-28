"""Gaps in an otherwise unbroken band of marks, as over HARVEST's four letters (change 8).   PY -B analysis/verdana-search/cuts.py > analysis/verdana-search/cuts.txt"""
import sys; sys.path.insert(0, "analysis/verdana-search")
from boxes import *
def gaps(l, side=40):
    "l: rows x columns, lit or not -> list of (score, length, row, height, first column, share lit)"
    H, W = l.shape; I = np.pad(l.cumsum(0, dtype=np.int32), ((1, 0), (0, 0))); out = []
    if W < 2 * side + 4: return out
    for h in (7, 9, 12, 16):
        if h > H: continue
        N = I[h:] - I[:-h]; e = N == 0; ok = np.flatnonzero(N.mean(1) > .05 * h)
        for y in ok:
            d = np.diff(np.concatenate([[0], e[y].view(np.int8), [0]])); a, b = np.flatnonzero(d == 1), np.flatnonzero(d == -1); n = b - a
            for k in np.flatnonzero((n >= 4) & (n <= 60) & (a >= side) & (b <= W - side)):
                s, t = a[k] - side, b[k] + side; o = np.minimum(b, t) - np.maximum(a, s); o[k] = 0; m = max(1, o.max()); q = n[k] / m
                if q >= 2:
                    c = N[y]; p1, p2 = c[s:a[k]].mean() / h, c[b[k]:t].mean() / h
                    if min(p1, p2) >= .15: out.append((float(q), int(n[k]), int(y), h, int(a[k]), float(min(p1, p2))))
    return out
def both_ways(L): L = L.cpu().numpy(); return [(*g, "level") for g in gaps(L)] + [(*g, "upright") for g in gaps(L.T)]
g = torch.Generator(dev); g.manual_seed(51); f = tested = 0
for l in open(HERE + "pictures.tsv").read().split("\n")[1:]:
    if not l: continue
    n = l.split("\t")[0].replace("/", "-"); t = torch.as_tensor(np.load(f"{WORK}/pics/{n}.npy"), device=dev); L, M, s = lit(t)
    if L is None or min(t.shape[:2]) < 7 or max(t.shape[:2]) < 124: continue
    tested += 1; c = 0
    for k in range(5): q = lit((tiles if k % 2 == 0 else scramble)(t, g))[0]; c = max([c] + [x[0] for x in both_ways(q)]) if q is not None else c
    b = sorted(both_ways(L), reverse=True); top = []
    for q in b:
        if not any(q[6] == u[6] and abs(q[2] - u[2]) < 16 and abs(q[4] - u[4]) < 20 for u in top): top.append(q)
    hit = [q for q in top if q[0] >= 4 and q[0] > c]; f += bool(hit); print(f"{n}\tcopies at most {c:.1f}\t{'ABOVE' if hit else '-'}\t" + "; ".join(f"{q[0]:.1f} times ({q[1]} long, {'rows' if q[6] == 'level' else 'columns'} {q[2]}-{q[2] + q[3] - 1}, {'columns' if q[6] == 'level' else 'rows'} {q[4]}-{q[4] + q[1] - 1}, lit {q[5]:.2f})" for q in (hit or top)[:4]), flush=True)
print(tested, "pictures with a common ground colour and room for the test,", f, "with a gap above the mark")
