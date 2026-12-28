"""Check F: how the sounds are used. python3 -I use.py LONG_CLIPS.npz LONG_SND.npz"""
import sys, numpy as np
from PIL import Image
z, s = np.load(sys.argv[1]), np.load(sys.argv[2]); rng = np.random.default_rng(7); K = 1000
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).reshape(-1,4,4)
num = np.flatnonzero(t[..., 3].min(1) > 0)[:len(z["start"])]
ok = s["label"] >= 0; lab = s["label"][ok]; num = num[ok]; c = z["colour"][ok].astype(int); S = lab.max() + 1; n = len(lab)
k = np.bincount(lab); x = ((k - n/S)**2 / (n/S)).sum(); print("sounds", S, "clips", n, "| uses: fewest", k.min(), "most", k.max(), "| (1) chi-square", round(x, 1), "for", S-1, "| random gives", np.round(np.percentile([((np.bincount(rng.integers(0, S, n), minlength=S) - n/S)**2 / (n/S)).sum() for _ in range(5000)], [2.5, 50, 97.5, 99.9]), 1))
def chi(l, g, G):
    o = np.bincount(l * G + g, minlength=S * G).reshape(S, G); e = np.outer(k, np.bincount(g, minlength=G)) / n
    return ((o - e)**2 / np.where(e > 0, e, 1)).sum()
def test(name, g):
    g = np.unique(g, return_inverse=True)[1]; G = g.max() + 1; r = chi(lab, g, G); q = np.array([chi(rng.permutation(lab), g, G) for _ in range(K)])
    print(f"{name}: {r:.0f}, shuffled {q.mean():.0f} +/- {q.std():.0f}, highest {q.max():.0f}, p = {(1 + (q >= r).sum()) / (K + 1):.3f}  ({G} classes)")
def pairs(l): return ((l[1:] == l[:-1]).sum(), (np.bincount(l[:-1] * S + l[1:], minlength=S*S)**2).sum())
r = pairs(lab); q = np.array([pairs(rng.permutation(lab)) for _ in range(K)])
print("(2) same sound twice running:", r[0], "shuffled %.0f +/- %.0f" % (q[:, 0].mean(), q[:, 0].std()), "p =", round((1 + (q[:, 0] >= r[0]).sum()) / (K+1), 3), "low side p =", round((1 + (q[:, 0] <= r[0]).sum()) / (K+1), 3), "| pair measure", r[1], "shuffled %.0f +/- %.0f" % (q[:, 1].mean(), q[:, 1].std()), "p =", round((1 + (q[:, 1] >= r[1]).sum()) / (K+1), 3))
lit = c.max(2) > 40
test("(3) black/other pattern of the four pixels", lit @ [8, 4, 2, 1]); test("(3) number of lit pixels", lit.sum(1))
test("(3) any coloured (not black, grey or white) pixel", ((c.max(2) - c.min(2)) > 40).any(1))
test("(4) column, 7 blocks", (num % 175) // 25); test("(4) row, blocks of 10", num // 175 // 10)
M = range(2, 201); R = np.array([chi(lab, num % m, m) for m in M]); Q = np.array([[chi(l, num % m, m) for m in M] for l in (rng.permutation(lab) for _ in range(K))])
mu, sd = Q.mean(0), Q.std(0); zr = (R - mu) / sd; zq = ((Q - mu) / sd).max(1); print("(5) best modulo %d, z %.2f; shuffled best: middle %.2f, 99%% %.2f; p = %.3f" % (M[zr.argmax()], zr.max(), np.median(zq), np.percentile(zq, 99), (1 + (zq >= zr.max()).sum()) / (K + 1)))
full = np.full(num.max() + 1, -1); full[num] = lab
def rep(f): return np.array([((f[d:] == f[:-d]) & (f[d:] >= 0)).sum() / ((f[d:] >= 0) & (f[:-d] >= 0)).sum() for d in range(1, 3001)])
def zz(v): w = np.array([((full[d:] >= 0) & (full[:-d] >= 0)).sum() for d in range(1, 3001)]); p = v.mean(); return (v - p) / np.sqrt(p * (1 - p) / w)
v = zz(rep(full)); h = []
for _ in range(200): f = full.copy(); f[num] = rng.permutation(lab); h.append(zz(rep(f)).max())
print("(5) repeats at a distance: best %d clips, z %.2f; shuffled best: middle %.2f, highest of 200 %.2f" % (v.argmax() + 1, v.max(), np.median(h), max(h)))
