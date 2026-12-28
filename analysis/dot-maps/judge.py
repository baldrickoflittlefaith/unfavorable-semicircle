# Judges the real maps by the rule of CHECKS.txt; runs only if gate.txt says PASSED. Use: python3 -B judge.py WORK LOCK.mkv
import json, os, sys
import numpy as np
from count import count
from gate import F, thin, values, hit, show
from measure import R, C, even, views, clear, value, top
from real import names
if 'GATE PASSED' not in open('gate.txt').read(): sys.exit('The gate did not pass: no real map is judged.')
S = sys.argv[1]; L = json.load(open('limits.json')); six = lambda n: n.split()[0].isdigit()
ser = lambda n: 'six-digit numbers' if six(n) else ('N_ BRILL' if n.startswith('N_') else n.split()[0]); G = {}
for n in names(): G.setdefault(ser(n), []).append(n)
def load(n, x):
    z = np.load('%s/real/%s-%s.npz' % (S, n, x)); H, m = z['H'], z['med']; return H, np.array([np.median(m[i * 500:i * 500 + 500]) for i in range(len(H))])
item = {}
for s, v in G.items():
    v = [n for n in v if all(os.path.exists('%s/real/%s-%s.npz' % (S, n, x)) for x in F)]
    D = {x: [load(n, x) for n in v] for x in F}
    for i, n in enumerate(v):
        if min(len(D[x][i][0]) for x in F) >= 80 or len(v) == 1: item[n] = (s, {x: tuple(thin(a) for a in D[x][i]) for x in F}, 1)
    if len(v) > 1: item['all of ' + s] = (s, {x: tuple(thin(np.concatenate(a)) for a in zip(*D[x])) for x in F}, len(v))
E = {(n, x): [even(m) for m in views(d[x][0])] for n, (s, d, k) in item.items() for x in F}
one = {s: ('all of ' + s if 'all of ' + s in item else G[s][0]) for s in G}; r = np.random.default_rng(5)
B = {(s, x): np.mean([E[one[t], x][0] for t in one if t != s], 0) for s in one for x in F}
print('Limits, whole and half: MP4 %.3f %.3f, WebM %.3f %.3f' % (*L['mp4'], *L['webm']))
print('video\tvideos\tframes\tformat\twhole\tlowest half\todd, even frames; odd, even stretches; first, second half\tformat\twhole\tlowest half\tthe six halves\tresult\tdots moved: whole MP4, WebM')
hits, rows = [], []
for n, (s, d, k) in item.items():
    v = {x: values(E[n, x], B[s, x]) for x in F}; h = hit(v, L); mv = {}
    for x in F:
        H = d[x][0].reshape(-1, 2, 50, 50); W = np.array([np.roll(q, r.integers(0, 50, 2), (1, 2)) for q in H]).reshape(-1, 2, 2500); mv[x] = values([even(m) for m in views(W)], B[s, x])
    print(show('%s\t%d\t%d' % (n, k, 500 * len(d['mp4'][0])), v) + '\t' + ('HIT' if h else 'no') + '\t%.2f %.2f%s' % (mv['mp4'][0], mv['webm'][0], ' HIT' if hit(mv, L) else ''))
    rows.append((min(v[x][0] / L[x][0] for x in F), n)); hits += [n] * h
print('Strongest: ' + '; '.join('%s %.2f' % (n, a) for a, n in sorted(rows)[::-1][:6]) + ' (weaker format, as a share of its limit)')
print('Above the whole limit: MP4 %d, WebM %d of %d' % (*(sum(value(clear(E[n, x][0], B[item[n][0], x])) > L[x][0] for n in item) for x in F), len(item)))
Z = {(n, x): clear(E[n, x][0], B[item[n][0], x]) for n in item for x in F}; edge = np.isin(R, (15, 16, 31, 32, 47, 48)) | np.isin(C, (15, 16, 31, 32, 47, 48)); edge = edge.reshape(50, 50)[1:49, 1:49]
for n in hits:
    s = item[n][0]
    for x in F:
        c = sorted(((np.corrcoef(Z[n, x].ravel(), Z[one[t], x].ravel())[0, 1], t) for t in one if t != s), reverse=True)[0]; H, m = item[n][1][x]; b = m > np.median(m)
        br, da = (value(clear(even(H[q].sum((0, 1)).astype(float)), B[s, x])) for q in (b, ~b))
        print('HIT %s %s: likest other series %s %.2f; on block edges %.2f of its places, expected %.2f; brighter half %.2f, darker half %.2f' % (n, x, c[1], c[0], edge[top(Z[n, x])].mean(), edge.mean(), br, da))
print('Same map in both formats, correlation of the cleared maps: ' + '; '.join('%s %.2f' % (n, np.corrcoef(Z[n, 'mp4'].ravel(), Z[n, 'webm'].ravel())[0, 1]) for n in item))
H, c, k, m = count(sys.argv[2]); x = 'mp4'; b = np.mean([E[one[t], x][0] for t in one], 0)
print('Control LOCK: %d frames, %d dots, whole %.2f' % (len(c), c.sum(), value(clear(even(H.sum((0, 1)).astype(float)), b))))
np.savez_compressed(S + '/cleared.npz', **{'%s|%s' % k: v for k, v in Z.items()})
