"""depth_1499.py LONG_CLIPS.npz LONG_SND.npz : is the match of halves at distance 1,499 more than its choice explains?"""
import sys, io, contextlib, numpy as np
from PIL import Image
z, s = np.load(sys.argv[1]), np.load(sys.argv[2]); rng = np.random.default_rng(5); t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).reshape(-1, 4, 4); num = np.flatnonzero(t[..., 3].min(1) > 0)[:len(z["start"])]; ok = s["label"] >= 0; num, lab = num[ok], s["label"][ok].astype(int); S = 100; D = np.arange(1, 3281)
def full(l): f = np.full(num.max()+1, -1); f[num] = l; return f
F = full(lab); G = [np.flatnonzero((F[:-d] >= 0) & (F[d:] >= 0)) for d in D]
tab = lambda f, g, d: np.bincount(f[g]*S+f[g+d], minlength=S*S)
def cross(f, d): g = G[d-1]; k = len(g)//2; return (tab(f, g[:k], d)*tab(f, g[k:], d)).sum()
K = 300; R = [full(rng.permutation(lab)) for _ in range(K)]; P = np.array([[(tab(f, g, d)**2).sum() for g, d in zip(G, D)] for f in R], "f4"); m, sd = P.mean(0), P.std(0); best = ((P-m)/sd).argmax(1); out = []
for f, b in zip(R, best): d = int(D[b]); q = np.array([cross(R[j], d) for j in rng.choice(K, 60, False)]); out.append((cross(f, d)-q.mean())/q.std())
out = np.array(out); print("halves against each other at the BEST distance of %d shuffled rows: z middle %.1f, highest %.1f; share at 3.7 or more: %.3f" % (K, np.median(out), out.max(), (out >= 3.7).mean()))
for d in (1499, 2998, 4497): g = np.flatnonzero((F[:-d] >= 0) & (F[d:] >= 0)); v = (tab(F, g, d)**2).sum(); q = np.array([(tab(f, g, d)**2).sum() for f in R]); print("distance %d: z %.1f; commonest pair %d times, in the shuffles %.1f, highest %d" % (d, (v-q.mean())/q.std(), tab(F, g, d).max(), np.mean([tab(f, g, d).max() for f in R]), max(tab(f, g, d).max() for f in R)))
