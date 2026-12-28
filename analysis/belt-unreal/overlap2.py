"""overlap2.py PIECES_DIR : as overlap.py, but free of the loudness: likeness of name number, size and position (low bytes, less the mean of each place) between two pieces at every shift of 15 rows or more. Control: one piece upwards. MARK: likeness over 0.7 and over every control."""
import sys, glob, os, numpy as np
c = [39, 40, 47, 51, 52]; R = {}
for f in sorted(glob.glob(sys.argv[1]+"/*.npz")): r = np.load(f); R[os.path.basename(f)[:-4]] = r["D"][:, c]; 
K = list(R); L = []; U = []
def cmp(a, b, m=15):
    o = (0, 0, 0)
    for s in range(-len(b)+m, len(a)-m+1):
        i, j = max(0, s), min(len(a), s+len(b)); x = a[i:j]-a[i:j].mean(0); y = b[i-s:j-s]-b[i-s:j-s].mean(0); v = (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-9); o = max(o, (v, s, j-i))
    return o
for i, a in enumerate(K):
    for b in K[i+1:]: L.append((*cmp(R[a], R[b]), a, b)); U.append(cmp(R[a], R[b][::-1])[0])
print("pieces", len(K), "pairs", len(L), "| highest control %.2f" % max(U)); L.sort(reverse=True); g = {k: k for k in K}
def root(k):
    while g[k] != k: k = g[k]
    return k
for v, s, n, a, b in L:
    if v > max(.7, max(U)): print("%.2f  %s and %s: shift %d, %d rows" % (v, a, b, s, n)); g[root(a)] = root(b)
G = {}
for k in K: G.setdefault(root(k), []).append(k)
for x in sorted(G.values(), key=len, reverse=True): print(len(x), x)
