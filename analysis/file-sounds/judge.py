"""Shared scoring of what measure.py saved. score(npz, side, L) -> one dict per test and rate."""
import numpy as np
from scipy.stats import poisson
RATES = (44100, 48000, 22050, 11025, 8000); WR = np.concatenate([1+np.linspace(.003, .03, 100), 1-np.linspace(.003, .03, 100)])
def once(v, gap):
    """sorted values; a new group starts when a value is more than gap(first of the group) away. -> middle values, sizes"""
    v = np.sort(v); m = []; n = []; i = 0
    while i < len(v):
        j = np.searchsorted(v, v[i]+gap(v[i]), "right"); m.append(np.median(v[i:j])); n.append(j-i); i = j
    return np.array(m), np.array(n)
def tone_fit(f, R):
    q = R/f; N = np.round(q); use = (N >= 2) & (q <= 100.5); return use, np.abs(q/np.maximum(N, 1)-1) <= 2e-4, .0004*N
def row_fit(w, R):
    q = w*R; N = np.round(q); use = N >= 2; return use, np.abs(q-N) <= .03*R/44100, np.full(len(w), .06*R/44100)
def one(v, fit):
    o = []
    for R in RATES:
        if not len(v): o.append(dict(rate=R, n=0, hits=0, share=0., p=1., wrong=0, exp=0., which=np.array([]))); continue
        u, h, p = fit(v, R); k = int((u & h).sum()); e = p[u].sum(); wr = max(int((lambda a: (a[0] & a[1]).sum())(fit(v, R*d))) for d in WR)
        o.append(dict(rate=R, n=int(u.sum()), hits=k, share=k/max(u.sum(), 1), p=min(1, 5*poisson.sf(k-1, e)) if k else 1., wrong=wr, exp=e, which=v[u & h]))
    return o
def tests(D, s, L):
    t = D["tones_"+s]; yield "tones", one(once(t[:, 1], lambda a: a*5e-4)[0], tone_fit)
    for k in ("rows1", "rowsq"): r = D[k+"_"+s]; r = r[(r[:, 2] >= L) & (r[:, 1] > 0)]; yield k, one(once(r[:, 1], lambda a: .3/44100)[0], row_fit)
def passes(q, share, hits=4, p=1e-6): return q["hits"] >= hits and q["share"] >= share and q["p"] < p and q["hits"] > q["wrong"]
def sides(D): return [k[6:] for k in D.files if k.startswith("tones_")]
def steady(D, s, L, tol, R=44100, least=2):
    """the ONE WIDTH mark: (width, how many quarter-seconds, of how many) or None"""
    r = D["rowsq_"+s]; r = r[(r[:, 2] >= L) & (r[:, 1] > 0)]
    if len(r) < least: return None
    q = r[:, 1]*R; m = np.median(q); n = (np.abs(q-m) <= .15)
    if n.sum() < max(least, len(q)/2): return None
    m = np.median(q[n]); N = round(m); return (N, m-N, int(n.sum()), len(q)) if abs(m-N) <= tol else None
