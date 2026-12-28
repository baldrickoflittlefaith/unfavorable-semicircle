"""Frame of every change in WINGSET's blinking square and RETIO's 5x5 colour grid.
Usage: python -I pictures.py WORK OUT   (WORK holds WINGSET.rgb and RETIO.rgb, 16x16 rgb24 frames, and RETIO.yuv, the same in yuv420p)
Frames count from 0; a change frame is the first frame of the new state."""
import numpy as np, sys, os, re
W, OUT = sys.argv[1:3]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TH = ROOT + '/sources/web-finds/reddit/threads/'
os.path.exists(TH + '4g5bpp.md') or sys.exit("The Reddit thread 4g5bpp is missing. To fetch it: python3 tools/get_threads.py 4g5bpp")
load = lambda v: np.fromfile(f'{W}/{v}.rgb', np.uint8).reshape(-1, 16, 16, 3).astype(float)
a = load('WINGSET').mean(3)
s = a[:, 9:12, 3:6].mean((1, 2)); on = s > (s.min() + s.max()) / 2
ch = np.flatnonzero(on[1:] != on[:-1]) + 1
runs = np.diff(np.r_[0, ch, len(s)])
sym = [int(x) for x in re.search(r'\[(46, 90[^\]]*)\]', open(TH + '4g5bpp.md').read()).group(1).split(',')]
print('WINGSET frames', len(s), 'stretches', len(runs), 'sum', runs.sum(), '| identical to symstym:', list(runs) == sym)
print('  darkest/brightest margin: off max %.0f, on min %.0f' % (s[~on].max(), s[on].min()))
with open(OUT + '/wingset-changes.tsv', 'w') as f:
    f.write('stretch\tstate\tfirst_frame\tframes\tstart_seconds\n')
    for i, (st, n) in enumerate(zip(np.r_[0, ch], runs), 1):
        f.write(f'{i}\t{"bright" if on[st] else "dim"}\t{st}\t{n}\t{st/30:.3f}\n')
b = load('RETIO')
R = [(0, 2), (4, 6), (8, 10), (12, 14), (15, 16)]; C = [(0, 2), (4, 6), (8, 10), (11, 13), (14, 16)]
g = np.stack([np.stack([b[:, r0:r1, c0:c1].mean((1, 2)) for c0, c1 in C], 1) for r0, r1 in R], 1)
grid = 'G R - - B / GB B R G B / RGB - GB R GB / B G RB - RG / - - G B RG'.split(' / ')
jump = np.abs(np.diff(b, axis=0)).mean((1, 2, 3)); rc = np.flatnonzero(jump > 28) + 1   # nothing lies between 19 and 36
small = jump[(jump <= 28) & (jump > 3)]
print('RETIO frames', len(b), '| real changes: average jump %.0f to %.0f levels; %d compressor refreshes: up to %.0f' % (jump[rc-1].min(), jump[rc-1].max(), len(small), small.max()))
edges = np.r_[0, rc, len(b)]
seg = np.stack([np.median(g[x:y], 0) for x, y in zip(edges[:-1], edges[1:])])        # one colour per cell per state
# Colour is stored at half size, so neighbours bleed. Fit every cell together: picture = sum of the lit channels.
yuv = np.fromfile(f'{W}/RETIO.yuv', np.uint8).reshape(len(b), -1).astype(float)
pic = np.stack([np.median(yuv[x:y], 0) for x, y in zip(edges[:-1], edges[1:])])
names = [(r, k, 'RGB'.index(c)) for r in range(5) for k, cell in enumerate(grid[r].split()) for c in cell if c != '-']
X = np.stack([seg[:, r, k, q] > 128 for r, k, q in names], 1).astype(float)
for it in range(50):
    A = np.linalg.lstsq(np.c_[X, np.ones(len(X))], pic, rcond=None)[0]
    new = X.copy()
    for m in range(len(X)):                     # flip single channels while the fit improves
        while True:
            e = pic[m] - A[-1] - new[m] @ A[:-1]; d = np.where(new[m] > 0, -1, 1)[:, None] * A[:-1]
            gain = (e ** 2).sum() - ((e - d) ** 2).sum(1)
            if gain.max() <= 0: break
            new[m, gain.argmax()] = 1 - new[m, gain.argmax()]
    if (new == X).all(): break
    X = new
res = pic - A[-1] - X @ A[:-1]; mar = []
for m in range(len(X)):
    d = np.where(X[m] > 0, -1, 1)[:, None] * A[:-1]
    mar += [(float(((res[m] - d) ** 2).sum() / (res[m] ** 2).sum()), m + 1, r + 1, k + 1, 'RGB'[q]) for (r, k, q), d in zip(names, d)]
print('  fit settled after', it, 'rounds; left over %.1f levels rms of %.1f; error if one cell is flipped, times the best fit: lowest' % (res.std(), pic.std(0).mean()), [(round(a, 1), *z) for a, *z in sorted(mar)[:5]])
bits = np.zeros((len(b), 5, 5, 3), bool)
for m, (x, y) in enumerate(zip(edges[:-1], edges[1:])):
    for (r, k, q), v in zip(names, X[m]): bits[x:y, r, k, q] = v > 0
# Where a cell's own brightness splits cleanly (gap of 60 or more), that is used; the joint fit settles the rest.
S = np.stack([seg[:, r, k, q] for r, k, q in names], 1); used = []
for n, (r, k, q) in enumerate(names):
    v = np.sort(S[:, n]); i = np.diff(v).argmax(); own = S[:, n] > (v[i] + v[i + 1]) / 2
    if v[i + 1] - v[i] >= 60:
        diff = np.flatnonzero(own != (X[:, n] > 0)) + 1
        if len(diff): print('  row', r + 1, 'column', k + 1, 'RGB'[q], ': own brightness (gap %.0f) overrules the fit in states' % (v[i + 1] - v[i]), diff.tolist())
        for m, (x, y) in enumerate(zip(edges[:-1], edges[1:])): bits[x:y, r, k, q] = own[m]
    else: used.append((r + 1, k + 1, 'RGB'[q], round(float(v[i + 1] - v[i])), 'closest call x%.1f' % min(a for a, m, rr, kk, c in mar if (rr, kk, c) == (r + 1, k + 1, 'RGB'[q]))))
print('  settled by the joint fit:', used)
flat = bits.reshape(len(b), -1)
u = np.unique(flat[edges[:-1]], axis=0); print('  states', len(rc) + 1, 'different pictures', len(u))
keys = [flat[e].tobytes() for e in edges[:-1]]
print('  pictures that come back (state numbers):', [v for v in ([i + 1 for i, z in enumerate(keys) if z == y] for y in dict.fromkeys(keys)) if len(v) > 1])
txt = open(TH + '4gcizc.md').read().split('Offset Duration')[1].split('So what does')[0]
tom = [tuple(map(int, l.split())) for l in txt.strip().splitlines()]
toff = [t[0] for t in tom]
print('  changes', len(rc), '| tomasfra offsets after 0:', len(toff) - 1)
print('  in ours not his', sorted(set(rc.tolist()) - set(toff)), '| his not ours', sorted(set(toff[1:]) - set(rc.tolist())))
col = {(0,0,0):'black',(1,0,0):'red',(0,1,0):'green',(0,0,1):'blue',(1,1,0):'yellow',(1,0,1):'magenta',(0,1,1):'cyan',(1,1,1):'white'}
L = {'black':'K','red':'R','green':'G','blue':'B','yellow':'Y','magenta':'M','cyan':'C','white':'W'}
with open(OUT + '/retio-changes.tsv', 'w') as f:
    f.write('state\tfirst_frame\tframes\tstart_seconds\tgrid (rows top to bottom)\tcells changed (row,column old>new)\n')
    st = np.r_[0, rc]
    for i, x in enumerate(st):
        n = (st[i + 1] if i + 1 < len(st) else len(b)) - x
        now = [[col[tuple(map(int, bits[x, r, k]))] for k in range(5)] for r in range(5)]
        d = '' if i == 0 else '; '.join(f'{r+1},{k+1} {col[tuple(map(int, bits[x-1, r, k]))]}>{now[r][k]}' for r in range(5) for k in range(5) if (bits[x, r, k] != bits[x-1, r, k]).any())
        f.write(f'{i+1}\t{x}\t{n}\t{x/30:.3f}\t{" ".join("".join(L[c] for c in row) for row in now)}\t{d}\n')
nch = (flat[rc] != flat[rc - 1]).sum(1); assert (flat[rc] != flat[rc - 1]).any(1).all()
print('  channels switched per change:', np.bincount(nch).tolist())
cells = (bits[rc] != bits[rc - 1]).any(3).sum((1, 2)); print('  cells changed per change:', np.bincount(cells).tolist())
np.save(W + '/retio_bits.npy', bits)
