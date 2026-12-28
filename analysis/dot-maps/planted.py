# Added after the result (see CHECKS.txt, later notes): the eight drawings of the gate laid into the counts of the REAL videos, to see whether they would have
# been found there too. Of the real dots a share is removed at random, and the same share is put on the drawing, in proportion to how well each place shows dots.
# These maps are made by us. Use: python3 -B planted.py WORK [SERIES: only the added-up map of this series]
import json, os, sys
import numpy as np
from drawings import drawing
from gate import F, thin, values, hit
from measure import even, views
from real import names
S = sys.argv[1]; L = json.load(open('limits.json')); D = 'word-may star word-see-you house word-lost spiral number-27 face'.split(); r = np.random.default_rng(9)
ser = lambda n: 'six-digit numbers' if n.split()[0].isdigit() else ('N_ BRILL' if n.startswith('N_') else n.split()[0]); G = {}
for n in names(): G.setdefault(ser(n), []).append(n)
load = lambda n, x: np.load('%s/real/%s-%s.npz' % (S, n, x))['H']
one = {(s, x): thin(np.concatenate([thin(load(n, x)) for n in v])) for s, v in G.items() for x in F}; W = {k: even(h.astype(float).sum((0, 1))) for k, h in one.items()}
if len(sys.argv) < 3: print('Drawings laid into real counts by us: how many of 8 meet the whole rule for a hit, and lowest whole value in MP4 and WebM')
T = {}; only = sys.argv[2:]
for s, v in G.items():
    if only and s not in only: continue
    n = v[0]; H = {x: thin(load(n, x)) if not only and min(len(load(n, y)) for y in F) >= 80 else one[s, x] for x in F}; B = {x: np.mean([W[t, x] for t in G if t != s], 0) for x in F}
    if s == 'JALVINSACH': continue
    o = []
    for q in (.05, .03, .02):
        k, one_w, w = 0, 0, {x: 9 for x in F}
        for d in D:
            on = drawing(d); V = {}
            for x in F:
                h = H[x].astype(np.int64); a = r.binomial(h, 1 - q) + r.poisson(h * on * q * 2500 / on.sum()); V[x] = values([even(m) for m in views(a)], B[x]); w[x] = min(w[x], V[x][0])
            k += hit(V, L); one_w += V["webm"][0] > L["webm"][0] and min(V["webm"][1:]) > L["webm"][1]
        o.append('%.0f%%: %d of 8, WebM alone %d (%.2f, %.2f)' % (100 * q, k, one_w, w['mp4'], w['webm'])); T[q] = T.get(q, 0) + k
    print((n if H['mp4'] is not one[s, 'mp4'] else 'all of ' + s) + '\t' + '\t'.join(o), flush=True)
if not only: print('Together: ' + ', '.join('%.0f%% of the dots: %d of %d' % (100 * q, k, 8 * (len(G) - 1)) for q, k in T.items()))
