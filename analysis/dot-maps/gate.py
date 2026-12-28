# The gate, by the rule of CHECKS.txt, on videos made by us. Writes the limits. Use: python3 -B gate.py WORK
import glob, json, os, sys
import numpy as np
from measure import even, views, clear, value
F = ('mp4', 'webm')
def thin(H, n=200): return H[np.linspace(0, len(H) - 1, min(n, len(H))).round().astype(int)]
def values(E, back): return [value(clear(e, back)) for e in E]
def limits(V): return max(v[0] for v in V), float(np.quantile([x for v in V for x in v[1:]], .95))
def hit(v, L): return all(v[x][0] > L[x][0] and min(v[x][1:]) > L[x][1] for x in F)
def show(n, v): return n + ''.join('\t%s\t%.2f\t%.2f\t' % (x, v[x][0], min(v[x][1:])) + ' '.join('%.2f' % a for a in v[x][1:]) for x in F if x in v)
if __name__ == '__main__':
    S = sys.argv[1]; plan = [l.rstrip('\n').split('\t') for l in open('gate.tsv')]
    E = {(p[0], x): [even(m) for m in views(thin(np.load('%s/%s-%s.npz' % (S, p[0], x))['H']))] for p in plan for x in F}
    N = [p[0] for p in plan if p[0].startswith('gate-n')]; V = {}
    for p in plan:
        V[p[0]] = {x: values(E[p[0], x], np.mean([E[g, x][0] for g in N if g != p[0]], 0)) for x in F}
    L = {x: limits([V[g][x] for g in N]) for x in F}; json.dump(L, open('limits.json', 'w'))
    print('All videos made by us. Limits, whole and half: MP4 %.3f %.3f, WebM %.3f %.3f' % (*L['mp4'], *L['webm'])); print('video\tmade from\tdrawing\tformat\twhole\tlowest half\todd, even frames; odd, even stretches; first, second half\tformat\twhole\tlowest half\tthe six halves\tresult')
    n = {'p': 0, 'n': 0, 'f': 0}
    for p in plan:
        l = {x: limits([V[g][x] for g in N if g != p[0]]) for x in F} if p[0] in N else L
        h = hit(V[p[0]], l); n[p[0][5]] += h; print(show('\t'.join((p[0], p[1], p[4])), V[p[0]]) + '\t' + ('HIT' if h else 'no'))
    ok = n['p'] >= 7 and n['n'] == 0 and n['f'] == 0
    print('Drawings found: %d of 8. Without a drawing, hits: %d of 20 and %d of 10. GATE %s' % (n['p'], n['n'], n['f'], 'PASSED' if ok else 'FAILED'))
