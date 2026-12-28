"""Shared parts of the test. See CHECKS.txt."""
import sys, re, numpy as np
from scipy import ndimage as N
import prep as pr
S = pr.OUT; M, H, W = pr.M, pr.H, pr.W
B = np.load(S + "/base.npz"); cut = lambda a: a[..., M:M + H, M:M + W]
u = B["r"] >= .75; names = B["names"][u]; raw = B["raw"][u]; land = B["land"]; core = cut(B["core"]); mos = B["mos"][0]
day = np.array([re.search(r"_(\d{8})", n).group(1) for n in names]); t = np.array([np.datetime64("%s-%s-%s" % (d[:4], d[4:6], d[6:])) for d in day]).astype(int)
yr = np.array([int(d[:4]) for d in day]); mo = np.array([int(d[4:6]) for d in day])
grp = (yr - 1999) // 3; sea = np.clip((mo - 5) // 2, 0, 2); sat = np.array([n[:3] for n in names]); GN = ["1999-2001", "2002-04", "2005-07", "2008-10", "2011-13", "2014-16"]; SN = ["May-June", "July-August", "September-October"]
def dog(z, m, lo, hi): return pr.dog(z, m, lo, hi)
def details(lo, hi, raws=raw):
    "fine detail of the scenes on the whole field, NaN where empty"
    r = []
    for z in raws: m = land & (z > 0); s = dog(z, m, lo, hi); r.append(np.where(m, s, np.nan).astype(np.float32))
    return np.array(r)
class Field:
    "scenes at one setting, on the pixels msk (panel grid), shifted by dy, dx"
    def __init__(s, D, msk): s.D = D; s.m = msk
    def at(s, dy=0, dx=0):
        d = s.D[:, M + dy:M + dy + H, M + dx:M + dx + W][:, s.m]; mu = np.nanmean(d, 1, keepdims=True); sd = np.nanstd(d, 1, keepdims=True); return (d - mu) / sd
def residual(Z, use):
    "COMMON from the scenes in use; what is left of every scene; the bin of each pixel"
    C = np.nanmean(Z[use], 0); C = np.where(np.isfinite(C), C, 0); ok = np.isfinite(Z); z = np.where(ok, Z, 0)
    n = ok.sum(1, keepdims=True); mc = (ok * C).sum(1, keepdims=True) / n; b = (z * (C - mc)).sum(1, keepdims=True) / (ok * (C - mc) ** 2).sum(1, keepdims=True); R = np.where(ok, z - b * (C - mc), 0)
    return R, ok, np.argsort(np.argsort(C)) * 20 // len(C)
def clean(p, bins): c = np.bincount(bins, minlength=20); return p - (np.bincount(bins, p, 20) / c)[bins]
def like(p, Z, use):
    R, ok, bins = residual(Z, use); q = clean(p, bins); s = ok * q; n = ok.sum(1); a = R - ok * (R.sum(1) / n)[:, None]; b = s - ok * (s.sum(1) / n)[:, None]
    return (a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1))
def score(r, use, rule, g=None):
    "score of each year group and each season"
    g = grp if g is None else g; o = np.zeros(6), np.zeros(3); i = np.where(use)[0]
    if rule == "A":
        ss = np.unique(sat); X = np.concatenate([np.ones((len(i), 1)), g[i, None] == np.arange(6), sea[i, None] == np.arange(3), sat[i, None] == ss], 1).astype(float)
        L = np.eye(X.shape[1]); L[0, 0] = 1e-6; w = np.linalg.solve(X.T @ X + L, X.T @ r[i]); return w[1:7], w[7:10]
    for k, (lab, n) in enumerate(((g, 6), (sea, 3))):
        for j in range(n): v = np.sort(r[i][lab[i] == j])[::-1][:3]; o[k][j] = v.mean() if len(v) else -1
    return o
def shade(z, m): a = cut(dog(z, m, .7, 40.)); return (a - a[core].mean()) / a[core].std()
def damage(a, par, share, g):
    "a: shade() of a raw picture. par = (noise strength, share of patches, size of patches). Returns the map of black pixels."
    n1 = g.standard_normal((H, W)); n2 = N.gaussian_filter(g.standard_normal((H, W)), par[2]); n2 /= n2.std()
    v = a + par[0] * (np.sqrt(1 - par[1]) * n1 + np.sqrt(par[1]) * n2); return (v > np.quantile(v[core], 1 - share)).astype(np.float32)   # bright ground becomes black
def seen(black, msk, lo, hi): z = dog(black, msk, lo, hi)[msk]; return (z - z.mean()) / z.std()
def fill(z):
    "stripes without data in a planted scene are filled from the nearest pixel, so that they leave no mark in its map"
    if (z > 0).all(): return z
    i = N.distance_transform_edt(z <= 0, return_distances=False, return_indices=True); return z[i[0], i[1]]
def lags(b, msk): return [np.corrcoef(b[:, :-d][msk[:, :-d] & msk[:, d:]], b[:, d:][msk[:, :-d] & msk[:, d:]])[0, 1] for d in (1, 2, 4, 8)]
def gate_cases():
    g = np.random.default_rng(1); pool = [list(g.permutation(np.where(grp == j)[0])) for j in range(6)]; out = []
    while len(out) < 40:
        for q in pool:
            if len(q) and len(out) < 40: out.append(int(q.pop()))
    return out
