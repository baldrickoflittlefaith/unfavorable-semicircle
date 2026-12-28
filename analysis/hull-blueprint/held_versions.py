"""held_versions.py OUT.npz : for every window of 512 values the best likeness that files of each version reach. Run: python3 held_versions.py OUT.npz"""
import sys, numpy as np
d = np.load(sys.argv[1]); B = d["best"].astype("f4"); T = d["tag"]; V = d["vers"]; G = [352, 382, 385, 401, 413, 434, 451, 482, 522]; print("files of each version:", {g: int((V == g).sum()) for g in G}); print("seconds " + " ".join("%5d" % g for g in G))
m0 = T[:, 3] == 0; M = []
for g, t in sorted(set(map(tuple, T[m0][:, :2]))):
    m = m0 & (T[:, 0] == g) & (T[:, 1] == t); w = B[:, m].max(1); r = [w[V == v].max() for v in G]; M.append((g, *r)); print("%6.2f  " % t + " ".join("%5.3f" % a for a in r))
M = np.array(M)
for g in (1., 1.8, 2.85): q = M[M[:, 0] == g, 1:]; print("loudness %.2f, mean over windows: " % g + " ".join("%5.3f" % a for a in q.mean(0)), "| windows where it is best:", np.bincount(q.argmax(1), minlength=len(G)).tolist())
