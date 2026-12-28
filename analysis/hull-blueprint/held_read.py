"""held_read.py OUT.npz : best files, their versions, and the control read backwards. File names are hashes. Run: python3 held_read.py OUT.npz"""
import sys, numpy as np, collections
d = np.load(sys.argv[1]); B = d["best"].astype("f4"); T = d["tag"]; V = d["vers"]; N = d["names"]; P = d["pos"]
print("files", len(N))
for g in (1., 1.8, 2.85):
    for c in (0, 1):
        m = (T[:, 0] == g) & (T[:, 3] == c); t = T[m]; b = B[:, m]; u = np.unique(t[:, 1]); 
        w = np.stack([b[:, t[:, 1] == s].max(1) for s in u], 1); top = w.max(0); arg = w.argmax(0)
        print("loudness %.2f %-9s windows %d: best likeness of each, median %.2f, highest %.2f; windows over 0.7: %d, over 0.9: %d" % (g, "backwards" if c else "forwards", len(u), np.median(top), top.max(), (top > .7).sum(), (top > .9).sum()))
        if not c:
            print("   versions of the best file of each window:", collections.Counter(V[arg].tolist()).most_common(8)); s = w.mean(1); k = np.argsort(-s)[:12]
            print("   best files over all windows:", [(str(N[i])[:8], int(V[i]), round(float(s[i]), 3)) for i in k])
            for j in range(len(u)): print("     %6.2f s  %.2f  %s  version %d" % (u[j], top[j], str(N[arg[j]])[:8], V[arg[j]]))
