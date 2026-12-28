"""crimp_levels.py : each pulse of CRIMP's right side as three values held for 20 ms. Run: PYTHON -B crimp_levels.py"""
from lib import *
x = read("CRIMP-R")*128+128; m = lambda a, b: np.median(x[int(a):int(b)]); R = []
e = np.flatnonzero(np.diff((x > 45).astype(int)) > 0); e = e[(x[np.minimum(e+400, len(x)-1)] > 60) & (x[np.minimum(e+400, len(x)-1)] < 100) & (x[np.minimum(e+1500, len(x)-1)] < 45)]
for i in e:
    if m(i+60, i+800) < 60 or not 60 < x[i+800] < 100: continue
    R.append((i/FS, m(i+100, i+782), m(i+982, i+1664), m(i+1864, i+2500), np.std(x[i+100:i+782])))
R = np.array(R); h = R[:, 1]; print("%d pulses; first low half %.2f (spread %.2f), second %.2f (spread %.2f)" % (len(R), np.median(R[:, 2]), np.percentile(np.abs(R[:, 2]-np.median(R[:, 2])), 68), np.median(R[:, 3]), np.percentile(np.abs(R[:, 3]-np.median(R[:, 3])), 68)))
c, b = np.histogram(h, bins=np.arange(65, 95.01, .5)); print("heights by half byte from 65:", c.tolist())
G = np.array([72.8, 75.8, 82.6, 83.8]); 
for _ in range(5): g = np.abs(h[:, None]-G).argmin(1); G = np.array([np.median(h[g == k]) for k in range(4)])
print("groups:", ["%.2f (%d pulses, 68%% within %.2f)" % (G[k], (g == k).sum(), np.percentile(np.abs(h[g == k]-G[k]), 68)) for k in range(4)], "| further than 1 from any:", int((np.abs(h[:, None]-G).min(1) > 1).sum())); print("distances:", np.round(np.diff(G), 2).tolist())
s = 0; print("runs (start s, length in pulses, group):")
for k in range(1, len(g)+1):
    if k == len(g) or g[k] != g[s] or R[k, 0]-R[k-1, 0] > .09: print("  %7.3f %4d  %.1f" % (R[s, 0], k-s, np.median(h[s:k])), end="" if (k-s) else "\n"); print(); s = k
