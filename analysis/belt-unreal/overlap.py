"""overlap.py PIECES_DIR OUT.txt : which pieces show the same rows? The low bytes of size and of name number, row by row, at every shift; then all pieces that hang together are joined and each field is taken as the median.
MARK: 8 rows or more with 80% of both bytes within 8 units (chance 0.07 a byte); control: one piece upwards."""
import sys, glob, os, numpy as np
from lib import w8
R = {}
for f in sorted(glob.glob(sys.argv[1]+"/*.npz")):
    r = np.load(f); D = r["D"]
    if r["within"][0] < .85 or np.median(D[:, 23]) > -10 or r["spread"] < 45: continue
    R[os.path.basename(f)[:-4]] = np.c_[r["O"][:, 0], D[:, 39], D[:, 40], D[:, 31], D[:, 23], D[:, 35], D[:, 43], r["O"][:, 1:]]
print("pieces used", len(R)); K = list(R); links = []
def cmp(a, b, m=8):
    best = (0, 0, 0)
    for s in range(-len(b)+m, len(a)-m+1):
        i, j = max(0, s), min(len(a), s+len(b)); d = np.abs(w8(a[i:j, :2]-b[i-s:j-s, :2])) <= 8; n = j-i; v = d.mean()
        if v >= .5 and (v-.3)*n > best[0]: best = ((v-.3)*n, s, n, v)
    return best
for i, a in enumerate(K):
    for b in K[i+1:]:
        c = cmp(R[a], R[b]); u = cmp(R[a], R[b][::-1])
        if c[0] and c[3] >= .8: links.append((a, b, c[1], c[2], c[3])); print(f"{a} and {b}: shift {c[1]}, {c[2]} rows, {c[3]:.2f} within 8 | upwards {u[3] if u[0] else 0:.2f}")
        elif u[0] and u[3] >= .8: print("CONTROL PASSES", a, b, u)
pos = {}; grp = []
for k in K:
    if k in pos: continue
    g = {k: 0}; todo = [k]
    while todo:
        x = todo.pop()
        for a, b, s, n, v in links:
            if a == x and b not in g: g[b] = g[x]+s; todo.append(b)
            if b == x and a not in g: g[a] = g[x]-s; todo.append(a)
    pos.update(g); grp.append(g)
np.set_printoptions(linewidth=200, suppress=True)
for g in sorted(grp, key=len, reverse=True):
    o = min(g.values()); N = max(g[k]-o+len(R[k]) for k in g); M = np.full((len(g), N, 12), np.nan)
    for i, k in enumerate(g): M[i, g[k]-o:g[k]-o+len(R[k])] = R[k]
    print(f"GROUP of {len(g)} pieces, {N} rows:", {k: g[k]-o for k in g})
    if len(g) > 1:
        ref = np.nanmedian(M[:, :, 0], 0); D = w8(M[:, :, 0]-np.array([np.nan if np.isnan(c).all() else c[~np.isnan(c)][0] for c in M[:, :, 0].T])); 
        print("  size low byte:", " ".join("%d(%d)" % (np.nanmedian(c) % 256, (~np.isnan(c)).sum()) for c in M[:, :, 0].T))
