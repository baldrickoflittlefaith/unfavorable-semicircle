"""kinds.py COPIES.npz EDGES.npz KINDS.npz : groups pieces that are copies (likeness 0.8 or more at the same place in the piece)."""
import sys, numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
d = np.load(sys.argv[1]); r = d["rows"]; st = d["starts"]; E = np.load(sys.argv[2]); L = float(E["L"]); k = r[:, 0].astype(int); o = np.round((r[:, 1]-st[k])/11025/L).astype(int); j = k+o
off = r[:, 1]-st[np.clip(j, 0, len(st)-1)]; m = (r[:, 2] > .8) & (abs(off) < 60); K = max(k.max(), j.max())+1
n, lab = connected_components(coo_matrix((np.ones(m.sum()), (k[m], j[m])), shape=(K, K)), directed=False)
u, c = np.unique(lab, return_counts=True); first = np.array([np.flatnonzero(lab == a)[0] for a in u]); w = np.argsort(first); new = np.zeros(n, int); new[w] = np.arange(n); lab = new[lab]
print(K, "pieces,", n, "groups"); print("share of all pairs inside a group that match directly: %.4f" % (m.sum()/np.sum(c.astype(float)**2)))
for g in range(n):
    q = np.flatnonzero(lab == g); a = (r[:, 2] > .35) & (lab[k] == g) & ~m
    p = E["ph"][q[q < len(E["ph"])]]; print("group %2d: %4d copies, first at piece %4d; steady phase 1250 %.2f 2500 %.2f 5000 %.2f; other matches best %.2f" % (g, len(q), q[0], *np.median(abs(p), 0), r[a, 2].max() if a.any() else 0))
np.savez(sys.argv[3], lab=lab)
S = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
if n <= 62:
    t = "".join(S[g] for g in lab); print("\n".join("%4d %s" % (i, t[i:i+100]) for i in range(0, K, 100)))
