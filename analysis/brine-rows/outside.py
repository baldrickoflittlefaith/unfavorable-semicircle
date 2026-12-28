"""outside.py BYTES FILE ...: step 8. The parts of BRINE that are not libcef.dll against each FILE, pieces of 256 every 1,024."""
import sys, os, collections, numpy as np, torch; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lay import flat; import whole
P = [(12, 0, 535000), (10, 370000, 900000), (9, 0, 560000), (9, 570000, 900000), (4, 0, 265000), (4, 272000, 850000), (15, 0, 200000), (0, 770000, 900000)]; D = sys.argv[1]
whole.W = 256; q = []; k = []
for i, (n, a, b) in enumerate(P):
    u = flat(np.clip(np.load(f"{D}/{n}.npy")[:900000], -20, 275)); A = np.arange(a, b-256, 1024); q += [u[x:x+256] for x in A]; k += [i]*len(A)
q = torch.tensor(np.stack(q), device="cuda"); k = np.array(k)
for f in sys.argv[2:]:
    x = torch.tensor(flat(np.fromfile(f, np.uint8)), device="cuda"); v, _ = whole.search(q, x); w, _ = whole.search(q, x.flip(0).clone()); print("/".join(f.split("/")[-3:]), "| share at 0.8 or more (reversed file):", " ".join(f"{P[i][0]}@{P[i][1]//1000}k {np.mean(v[k == i] >= .8)*100:.1f}({np.mean(w[k == i] >= .8)*100:.1f})" for i in range(len(P))), flush=True)
