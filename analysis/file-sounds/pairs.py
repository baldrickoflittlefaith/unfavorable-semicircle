"""pairs.py WORK : the five pairs that met the first mark of compare.py, piece by piece: do neighbouring pieces land on one line?"""
import sys, numpy as np; from scipy.signal import fftconvolve; from measure import blocks
W = sys.argv[1]; SR = 44100; path = {l.split("\t")[0]: l.rstrip("\n").split("\t")[4] for l in open("../depth-elsewhere/list.tsv")}
def get(k):
    if k == "crimp": return [np.load(W+"/crimp.npy")[1].astype(float)]
    x = np.concatenate([a for t, sr, a in blocks(path[k], 1)], 1)[:, 1600:].astype(float); e = np.flatnonzero(np.abs(x).max(0) > .02)[-1]+1; return [y[:e] for y in x][:1 if len(x) == 1 or np.abs(x[0]-x[1]).max() < 1e-3 else 2]
n, h = SR//10, SR//20
def run(x, y, back):
    c = np.r_[0, np.cumsum(y*y)]; m = np.r_[0, np.cumsum(y)]; e = np.maximum(c[n:]-c[:-n]-(m[n:]-m[:-n])**2/n, n*2.5e-5); o = []
    for a in range(0, len(x)-n, h):
        p = x[a:a+n]-x[a:a+n].mean()
        if p.std() < 5e-3: o.append((0, -10**9)); continue
        r = fftconvolve(y, p if back else p[::-1], "valid")/np.sqrt(e*(p@p)); j = int(r.argmax()); o.append((r[j], j))
    v = np.array(o); ok = v[:, 0] >= .5; line = ok[1:] & ok[:-1] & (np.abs(np.diff(v[:, 1])-(-h if back else h)) <= 2); b = k = 0
    for q in line: k = k+1 if q else 0; b = max(b, k+1 if k else 0)
    return int(ok.sum()), len(v), b, v[:, 0].max()
for a, b in (("crimp", "f47ccf3f"), ("d23dbbbe", "8f9439bb"), ("5e1085c4", "f47ccf3f"), ("8f9439bb", "6c5ca3fd"), ("58d1586a", "8f9439bb"), ("58d1586a", "58d1586a")):
    A = [x[:SR*20] for x in get(a)]; B = get(b)
    for back in (0, 1): r = [run(x, y, back) for x in A for y in B]; q = max(r, key=lambda r: r[2]); print(a, "in", b, "reversed" if back else "forwards", ": pieces at 0.5 or more %d of %d, longest run on one line %d, best %.2f"%q, flush=True)
