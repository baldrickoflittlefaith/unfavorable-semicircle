"""middle.py HULL.npy HEADS WORK : 12.15 to 15.9 s as the sum of both pieces. For each window of 128 values the five best public passages of each piece (c_A2.npz, c_B2.npz) are added in all 25 pairs, cut off at the floor, and laid on the wave at four heights a value.
Controls: the same pairs with the passages of piece B taken from another window; one piece alone; one piece 1.8 times louder (all files, compose.npz). Run: PYTHON -B middle.py HULL.npy HEADS WORK"""
from common import *
x = np.load(sys.argv[1]); H, W = sys.argv[2:4]; a, b = (np.load(W+"/c_%s.npz" % p) for p in ("A2", "B2")); one = np.load(W+"/compose.npz"); n = 128; per = 4; C = {}; rng = np.random.default_rng(2)
def by(d, w, r, m=40, off=0):
    f = str(d["names"][d["which"][w, r]]); C.setdefault(f, np.fromfile(H+"/"+f, "u1")); p = int(d["pos"][w, r])+off; i = np.arange(p-m, p+n+m); v = C[f]; return torch.tensor(np.where((i >= 0) & (i < len(v)), v[i.clip(0, len(v)-1)], 0).astype("f4"), device=dev)
pos = torch.arange(0, n, 1/per, device=dev); k = torch.arange(-40, n+40, device=dev, dtype=torch.float32); KA = kern(pos[:, None]-k[None], .955, 40); KB = kern(pos[:, None]+.40-k[None], .955, 40)   # the second clock stands 0.40 of a value earlier
F = lambda c, K, g: ((K@c-128)*g+128).clamp(0, 255)-128
def lik(m, z): return float(np.corrcoef(m.cpu(), z.cpu())[0, 1])
o = []; L = len(a["start"])
for w in range(L):
    s = a["start"][w]; z = cuts(x, [.8+(s+.22)/R], R, n, per)[0].clamp(0, 255); PA = [F(by(a, w, r), KA, 1.) for r in range(5)]; PB = [F(by(b, w, r), KB, 2.85) for r in range(5)]; q = (w+int(rng.integers(20, L-20))) % L; PC = [F(by(b, q, r), KB, 2.85) for r in range(5)]
    add = lambda P, Q: max(lik((u+v+128).clamp(0, 255), z) for u in P for v in Q); u = int(np.argmin(abs(one["start"]-s))); lone = max(lik(((KA@by(one, u, r, off=int(s-one["start"][u]))-128)*1.8+128).clamp(0, 255), z) for r in range(5))
    o.append((add(PA, PB), add(PA, PC), max(lik((u-0).clamp(0), z) for u in PA), max(lik(v.clamp(0), z) for v in PB), lone))
o = np.nan_to_num(np.array(o)); print("windows", L)
for j, t in enumerate(("both pieces added", "piece B from another window", "piece A alone", "piece B alone", "one piece, 1.8 times louder")): print("%-30s middle likeness %.3f, best tenth %.3f, windows over 0.9: %d, best of the five: %d" % (t, np.median(o[:, j]), np.quantile(o[:, j], .9), (o[:, j] > .9).sum(), (o.argmax(1) == j).sum()))
